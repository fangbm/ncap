import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tools.release_versions import release_metadata


ROOT = Path(__file__).resolve().parents[1]
RELEASES = {
    'v0.9-draft': ('discussion-draft', 'Version 0.9 (discussion draft)'),
    'v1.0-rc.1': ('release-candidate', 'Version 1.0 (release candidate 1)'),
    'v1.0': ('release', 'Version 1.0'),
    'v1.0.1': ('release', 'Version 1.0.1'),
}


class ReleaseVersionsTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix='ncap-release-test-')
        self.addCleanup(temporary.cleanup)
        self.repo = Path(temporary.name)
        for folder in ('tools', 'templates', 'examples', 'schemas'):
            shutil.copytree(ROOT / folder, self.repo / folder, ignore=shutil.ignore_patterns('__pycache__'))

    def tool(self, script, *args):
        return subprocess.run(
            [sys.executable, '-B', '-X', 'utf8', f'tools/{script}', *args],
            cwd=self.repo, capture_output=True, text=True, encoding='utf-8', check=False,
        )

    def git(self, *args):
        return subprocess.check_output(['git', *args], cwd=self.repo, text=True, encoding='utf-8').strip()

    def set_edition(self, tag, status):
        schedule = json.loads((ROOT / 'Schedule-A.json').read_text(encoding='utf-8'))
        previous = schedule['release_tag'][1:]
        for relative in ('Schedule-A.json', 'examples/release-license.json'):
            value = (ROOT / relative).read_text(encoding='utf-8')
            value = value.replace(previous, tag[1:])
            if relative == 'Schedule-A.json':
                updated = json.loads(value)
                updated['status'] = status
                value = json.dumps(updated)
            (self.repo / relative).write_text(value, encoding='utf-8')

    def test_render_and_check_each_release_form(self):
        for tag, (status, label) in RELEASES.items():
            with self.subTest(tag=tag):
                self.assertEqual(release_metadata(tag), (status, label))
                self.set_edition(tag, status)
                built = self.tool('render_licenses.py')
                self.assertEqual(built.returncode, 0, built.stderr)
                names = {f'{level}{suffix}' for level in range(5) for suffix in ('', 'E')}
                self.assertEqual({path.name for path in self.repo.glob('LICENSE-NCAP-*.md')},
                                 {f'LICENSE-NCAP-{name}.md' for name in names})
                for name in names:
                    text = (self.repo / f'LICENSE-NCAP-{name}.md').read_text(encoding='utf-8')
                    self.assertTrue(text.startswith(f'# NCAP-{name}\n'))
                    self.assertIn(f'\n{label}\n', text)
                    self.assertIn(f'LicenseRef-NCAP-{name}-{tag[1:]}`', text)
                    self.assertIn('6. **Restricted AI Models.**', text)
                    self.assertEqual('7. **Restricted AI Tools.**' in text, name.endswith('E'))
                    self.assertEqual('**Restricted AI Tool** means' in text, name.endswith('E'))
                    obligations = text.split('## 4. Source Obligations', 1)[1].split('## 5.', 1)[0]
                    for level, clause in enumerate(('File', 'Component', 'Program', 'Network'), start=1):
                        self.assertEqual(f'**{clause} reciprocity.**' in obligations, int(name[0]) >= level)
                    self.assertEqual('When you distribute a copy of the component' in obligations, int(name[0]) >= 2)
                    self.assertEqual('Running an unmodified copy does not trigger' in obligations, int(name[0]) == 4)
                    self.assertIn('with the copyright notices, the complete text of this License, and the applicable Schedule A', text)
                check = self.tool('render_licenses.py', '--check', '--tag', tag)
                self.assertEqual(check.returncode, 0, check.stderr)
        mismatch = self.tool('render_licenses.py', '--check', '--tag', 'v1.0')
        self.assertNotEqual(mismatch.returncode, 0)
        self.assertIn('does not match Schedule A', mismatch.stderr)

    def test_release_lock_checks_drafts_candidates_and_formal_tags(self):
        self.git('init', '--quiet')
        self.git('-c', 'user.name=NCAP Test', '-c', 'user.email=test@example.org', '-c', 'commit.gpgsign=false',
                 'commit', '--quiet', '--allow-empty', '-m', 'Release fixture')
        original = self.git('rev-parse', 'HEAD')
        for tag in RELEASES:
            self.git('-c', 'tag.gpgSign=false', 'tag', tag)
        (self.repo / 'release-tags.json').write_text(
            json.dumps(dict.fromkeys(RELEASES, original)), encoding='utf-8',
        )
        check = self.tool('check_release_tags.py', '--local')
        self.assertEqual(check.returncode, 0, check.stderr)
        self.git('tag', '-d', 'v1.0')
        check = self.tool('check_release_tags.py', '--local')
        self.assertNotEqual(check.returncode, 0)
        self.assertIn('v1.0 is missing', check.stderr)
        self.git('update-ref', 'refs/tags/v1.0', original)
        self.git('-c', 'user.name=NCAP Test', '-c', 'user.email=test@example.org', '-c', 'commit.gpgsign=false',
                 'commit', '--quiet', '--allow-empty', '-m', 'Later revision')
        self.git('update-ref', 'refs/tags/v1.0-rc.1', self.git('rev-parse', 'HEAD'))
        check = self.tool('check_release_tags.py', '--local')
        self.assertNotEqual(check.returncode, 0)
        self.assertIn('v1.0-rc.1 was moved', check.stderr)

    def test_reject_invalid_version_names(self):
        for tag in ('v1', '1.0', 'v1.0-rc', 'v1.0-rc.0', 'v1.0.1.2', 'v01.0'):
            with self.subTest(tag=tag), self.assertRaises(ValueError):
                release_metadata(tag)

    def test_invalid_schedule_a_stops_all_output(self):
        self.set_edition('v0.9-draft', 'discussion-draft')
        path = self.repo / 'Schedule-A.json'
        schedule = json.loads(path.read_text(encoding='utf-8'))
        del schedule['listed_operators'][0]['scope_limits']
        path.write_text(json.dumps(schedule), encoding='utf-8')
        result = self.tool('render_licenses.py')
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('scope_limits', result.stderr)
        self.assertEqual(list(self.repo.glob('LICENSE-NCAP-*.md')), [])

    def test_planned_release_never_excuses_a_missing_historical_tag(self):
        self.git('init', '--quiet')
        git_commit = ('-c', 'user.name=NCAP Test', '-c', 'user.email=test@example.org', '-c', 'commit.gpgsign=false', 'commit', '-qm')
        self.set_edition('v0.6-draft', 'discussion-draft')
        self.git('add', 'Schedule-A.json')
        self.git(*git_commit, 'Previous version')
        previous = self.git('rev-parse', 'HEAD')
        self.git('update-ref', 'refs/tags/v0.6-draft', previous)
        lock = self.repo / 'release-tags.json'
        lock.write_text(json.dumps({'v0.6-draft': previous}), encoding='utf-8')
        self.git('add', 'release-tags.json')
        self.git(*git_commit, 'Previous lock')
        baseline = self.git('rev-parse', 'HEAD')

        self.set_edition('v0.9-draft', 'discussion-draft')
        self.git('add', 'Schedule-A.json')
        self.git(*git_commit, 'Candidate version')
        candidate = self.git('rev-parse', 'HEAD')
        lock.write_text(json.dumps({'v0.6-draft': previous, 'v0.9-draft': candidate}), encoding='utf-8')
        strict = self.tool('check_release_tags.py', '--local', '--baseline', baseline)
        self.assertIn('v0.9-draft is missing', strict.stderr)
        pending = self.tool('check_release_tags.py', '--local', '--baseline', baseline, '--allow-pending-release')
        self.assertEqual(pending.returncode, 0, pending.stderr)
        before = self.git('rev-parse', 'HEAD')
        self.assertEqual(before, candidate)
        self.git('tag', '-d', 'v0.6-draft')
        missing = self.tool('check_release_tags.py', '--local', '--baseline', baseline, '--allow-pending-release')
        self.assertNotEqual(missing.returncode, 0)
        self.assertIn('v0.6-draft is missing', missing.stderr)


if __name__ == '__main__':
    unittest.main()
