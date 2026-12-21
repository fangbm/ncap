import json
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from html import unescape
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def decode_cell(cell):
    return unescape(re.sub(r'\\([\\|])', r'\1', cell.strip()))


class GeneratedMetadataTest(unittest.TestCase):
    def assert_rendered_outputs(self, root):
        schedule = json.loads((root / 'Schedule-A.json').read_text(encoding='utf-8'))
        expected_rows = [
            (entry['legal_name'].strip(), 'No express limits' if entry['scope_limits'] is None else entry['scope_limits'].strip())
            for entry in schedule['listed_operators']
        ] or [('None', 'None')]
        extended_clauses = {
            name: (root / 'templates' / name).read_text(encoding='utf-8').strip()
            for name in ('tool-definition.md', 'tool-restriction.md')
        }
        for level in range(5):
            for suffix, expected_mode in (('', 'Standard'), ('E', 'Extended')):
                file = root / f'LICENSE-NCAP-{level}{suffix}.md'
                text = file.read_text(encoding='utf-8')
                mode_lines = re.findall(r'(?m)^Exclusion mode: (.+)\.$', text)
                self.assertEqual(mode_lines, [expected_mode], f'{file.name}: Exclusion mode does not match suffix')
                for name, clause in extended_clauses.items():
                    self.assertTrue(clause, f'{name}: empty template')
                    self.assertEqual(text.count(clause), int(suffix == 'E'), f'{file.name}: {name}')

                start = '\n## Schedule A. Listed Operators\n'
                end = '\n## Schedule B. Licensed Components\n'
                self.assertEqual(text.count(start), 1, f'{file.name}: expected one Schedule A')
                section, separator, _ = text.split(start, 1)[1].partition(end)
                self.assertTrue(separator, f'{file.name}: expected Schedule B after Schedule A')
                self.assertIn(f"Schedule ID: `{schedule['schedule_id']}`.", section)
                table = [line for line in section.splitlines() if line.startswith('|')]
                self.assertGreaterEqual(len(table), 3, f'{file.name}: missing Schedule A rows')
                self.assertEqual(table[0], '| Legal entity | Express scope limits | Public basis for listing |')
                actual_rows = []
                for line in table[2:]:
                    columns = re.split(r'(?<!\\)\|', line, maxsplit=3)
                    self.assertEqual(len(columns), 4, f'{file.name}: malformed Schedule A row')
                    actual_rows.append((decode_cell(columns[1]), decode_cell(columns[2])))
                self.assertEqual(actual_rows, expected_rows, f'{file.name}: Schedule A entities or scope differ from JSON')

    def fixture(self):
        temporary = tempfile.TemporaryDirectory(prefix='ncap-metadata-test-')
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        for folder in ('tools', 'templates', 'examples', 'schemas'):
            shutil.copytree(ROOT / folder, root / folder, ignore=shutil.ignore_patterns('__pycache__'))
        schedule = json.loads((ROOT / 'Schedule-A.json').read_text(encoding='utf-8'))
        evidence = [
            {'criterion': criterion, 'as_of': '2026-12-21', 'url': 'https://example.org/evidence', 'summary': 'Synthetic test evidence.'}
            for criterion in ('access-control', 'internal-external-capability-difference')
        ]
        schedule['listed_operators'] = [
            {'legal_name': name, 'scope_limits': scope, 'record_type': 'test-fixture',
             'next_review_by': '2027-03-20', 'evidence': evidence}
            for name, scope in (
                ('Example & Partners, Ltd.', None),
                ('Example | Research, LLC', 'Only model training.'),
                ('Example <Systems>, Ltd.', r'Only AI evaluations | research at A & B <2027> \ group.'),
            )
        ]
        (root / 'Schedule-A.json').write_text(json.dumps(schedule), encoding='utf-8')
        return root

    def generate(self, root, *args):
        result = subprocess.run(
            [sys.executable, '-B', '-X', 'utf8', 'tools/render_licenses.py', *args],
            cwd=root, capture_output=True, text=True, encoding='utf-8', check=False,
        )
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_checked_in_modes_schedule_a_and_extended_clauses_match(self):
        self.assert_rendered_outputs(ROOT)

    def test_multiple_operators_keep_their_individual_scopes(self):
        root = self.fixture()
        self.generate(root)
        self.assert_rendered_outputs(root)

    def test_independent_metadata_checks_detect_renderer_mutations(self):
        root = self.fixture()
        renderer = root / 'tools' / 'render_licenses.py'
        original = renderer.read_text(encoding='utf-8')
        for old, new, expected_error in (
            ("{'': 'Standard', 'E': 'Extended'}", "{'': 'Extended', 'E': 'Standard'}", 'Exclusion mode'),
            ("'No express limits' if scope is None", "'Only model training.' if scope is None", 'Schedule A entities or scope'),
            ("return 'No express limits' if scope is None else table_cell(scope)", "return 'No express limits'", 'Schedule A entities or scope'),
            ("name = table_cell(operator['legal_name'])", "name = 'Example Substitute, LLC'", 'Schedule A entities or scope'),
        ):
            with self.subTest(mutation=new):
                self.assertIn(old, original)
                renderer.write_text(original.replace(old, new, 1), encoding='utf-8')
                self.generate(root)
                self.generate(root, '--check')
                with self.assertRaisesRegex(AssertionError, expected_error):
                    self.assert_rendered_outputs(root)

    def test_independent_output_checks_detect_missing_or_unintended_extended_text(self):
        root = self.fixture()
        renderer = root / 'tools' / 'render_licenses.py'
        original = renderer.read_text(encoding='utf-8')
        for old, new, expected_error in (
            ("'tool_definition': tool_definition if suffix else ''",
             "'tool_definition': tool_definition.split('\\n\\n', 1)[0] + '\\n\\n' if suffix else ''",
             r'LICENSE-NCAP-0E\.md: tool-definition\.md'),
            ("'tool_restriction': tool_restriction if suffix else ''",
             "'tool_restriction': ''",
             r'LICENSE-NCAP-0E\.md: tool-restriction\.md'),
            ("'tool_restriction': tool_restriction if suffix else ''",
             "'tool_restriction': tool_restriction",
             r'LICENSE-NCAP-0\.md: tool-restriction\.md'),
        ):
            with self.subTest(mutation=new):
                self.assertIn(old, original)
                renderer.write_text(original.replace(old, new, 1), encoding='utf-8')
                self.generate(root)
                self.generate(root, '--check')
                with self.assertRaisesRegex(AssertionError, expected_error):
                    self.assert_rendered_outputs(root)
