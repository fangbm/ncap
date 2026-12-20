import json
import shutil
import tempfile
import unittest
from pathlib import Path

from tools.schedule_validation import read_schedule


ROOT = Path(__file__).resolve().parents[1]


class ScheduleValidationTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix='ncap-schema-test-')
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        shutil.copytree(ROOT / 'schemas', self.root / 'schemas')

    def schedule(self, letter):
        return json.loads((ROOT / f'Schedule-{letter}.json').read_text(encoding='utf-8'))

    def read(self, letter, data):
        (self.root / f'Schedule-{letter}.json').write_text(json.dumps(data), encoding='utf-8')
        return read_schedule(self.root, letter)

    def test_scope_is_required_and_must_be_explicit(self):
        for letter, key in [('A', 'listed_operators'), ('C', 'restricted_systems')]:
            baseline = self.schedule(letter)
            self.assertIsNone(self.read(letter, baseline)[key][0]['scope_limits'])
            for value in ('', '   ', False, 0, 'None', 'No express limits', '\u200b'):
                with self.subTest(letter=letter, value=value), self.assertRaisesRegex(ValueError, 'scope.limit'):
                    data = self.schedule(letter)
                    data[key][0]['scope_limits'] = value
                    self.read(letter, data)
            data = self.schedule(letter)
            del data[key][0]['scope_limits']
            with self.assertRaisesRegex(ValueError, 'scope_limits'):
                self.read(letter, data)
            data[key][0]['scope_limits'] = 'Only acts of model training.'
            self.assertEqual(self.read(letter, data)[key][0]['scope_limits'], 'Only acts of model training.')

    def test_duplicate_legal_entity_and_duplicate_json_field(self):
        data = self.schedule('A')
        duplicate = dict(data['listed_operators'][0], legal_name='  ANTHROPIC,   PBC  ')
        data['listed_operators'].append(duplicate)
        with self.assertRaisesRegex(ValueError, 'duplicate legal_name'):
            self.read('A', data)
        duplicate_field = json.dumps(self.schedule('A')).replace('"scope_limits": null', '"scope_limits": "Training only", "scope_limits": null')
        (self.root / 'Schedule-A.json').write_text(duplicate_field, encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'Duplicate JSON field: scope_limits'):
            read_schedule(self.root, 'A')

    def test_calendar_dates_and_evidence_are_checked(self):
        data = self.schedule('A')
        data['listed_operators'][0]['next_review_by'] = '2027-02-29'
        with self.assertRaisesRegex(ValueError, 'next_review_by'):
            self.read('A', data)
        data = self.schedule('A')
        data['listed_operators'][0]['evidence'][0]['as_of'] = '2026-04-31'
        with self.assertRaisesRegex(ValueError, 'as_of'):
            self.read('A', data)
        data = self.schedule('A')
        del data['listed_operators'][0]['evidence']
        with self.assertRaisesRegex(ValueError, 'evidence'):
            self.read('A', data)
        data['listed_operators'][0]['evidence'] = self.schedule('A')['listed_operators'][0]['evidence'][:1]
        with self.assertRaisesRegex(ValueError, 'evidence'):
            self.read('A', data)
        data = self.schedule('C')
        data['restricted_systems'][0]['evidence'] = []
        with self.assertRaisesRegex(ValueError, 'evidence'):
            self.read('C', data)

    def test_system_ids_and_exact_identifiers(self):
        data = self.schedule('C')
        duplicate = dict(data['restricted_systems'][0])
        data['restricted_systems'].append(duplicate)
        with self.assertRaisesRegex(ValueError, 'duplicate system_id'):
            self.read('C', data)
        duplicate['system_id'] = 'hypothetical-alias'
        with self.assertRaisesRegex(ValueError, 'duplicate identifier'):
            self.read('C', data)
        data = self.schedule('C')
        data['restricted_systems'][0]['identifiers'] = ['bedrock:anthropic.*']
        with self.assertRaisesRegex(ValueError, 'identifiers'):
            self.read('C', data)

    def test_model_family_has_a_valid_fixed_cutoff(self):
        data = self.schedule('C')
        self.assertEqual(self.read('C', data)['restricted_systems'][0]['kind'], 'model-family')
        del data['restricted_systems'][0]['released_through']
        with self.assertRaisesRegex(ValueError, 'released_through'):
            self.read('C', data)
        data['restricted_systems'][0]['released_through'] = '2026-02-30'
        with self.assertRaisesRegex(ValueError, 'released_through'):
            self.read('C', data)

    def test_future_cutoff_is_rejected_against_the_declared_publication(self):
        for index in range(len(self.schedule('C')['restricted_systems'])):
            with self.subTest(index=index):
                data = self.schedule('C')
                data['published_on'] = '2026-12-20'
                data['restricted_systems'][index]['released_through'] = '2099-12-31'
                with self.assertRaisesRegex(ValueError, 'released_through must be on or before published_on'):
                    self.read('C', data)
                data['restricted_systems'][index]['released_through'] = '2026-12-20'
                self.read('C', data)

    def test_system_versions_require_one_explicit_policy(self):
        data = self.schedule('C')
        system = data['restricted_systems'][1]
        del system['version_policy']
        with self.assertRaisesRegex(ValueError, 'version_policy'):
            self.read('C', data)
        system['version_policy'] = 'all-versions'
        with self.assertRaisesRegex(ValueError, 'released_through'):
            self.read('C', data)
        del system['released_through']
        self.read('C', data)
        system['version_policy'] = 'exact'
        with self.assertRaisesRegex(ValueError, 'exact_versions'):
            self.read('C', data)
        system['exact_versions'] = ['1.2.3']
        self.read('C', data)
        system['exact_versions'] = ['1.*']
        with self.assertRaisesRegex(ValueError, 'exact_versions'):
            self.read('C', data)
