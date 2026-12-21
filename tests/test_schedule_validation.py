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

    def schedule(self):
        return json.loads((ROOT / 'Schedule-A.json').read_text(encoding='utf-8'))

    def read(self, data):
        (self.root / 'Schedule-A.json').write_text(json.dumps(data), encoding='utf-8')
        return read_schedule(self.root)

    def test_scope_is_required_and_must_be_explicit(self):
        key = 'listed_operators'
        baseline = self.schedule()
        self.assertIsNone(self.read(baseline)[key][0]['scope_limits'])
        for value in ('', '   ', False, 0, 'None', 'No express limits', '\u200b'):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, 'scope.limit'):
                data = self.schedule()
                data[key][0]['scope_limits'] = value
                self.read(data)
        data = self.schedule()
        del data[key][0]['scope_limits']
        with self.assertRaisesRegex(ValueError, 'scope_limits'):
            self.read(data)
        data[key][0]['scope_limits'] = 'Only acts of model training.'
        self.assertEqual(self.read(data)[key][0]['scope_limits'], 'Only acts of model training.')

    def test_duplicate_legal_entity_and_duplicate_json_field(self):
        data = self.schedule()
        duplicate = dict(data['listed_operators'][0], legal_name='  ANTHROPIC,   PBC  ')
        data['listed_operators'].append(duplicate)
        with self.assertRaisesRegex(ValueError, 'duplicate legal_name'):
            self.read(data)
        duplicate_field = json.dumps(self.schedule()).replace('"scope_limits": null', '"scope_limits": "Training only", "scope_limits": null')
        (self.root / 'Schedule-A.json').write_text(duplicate_field, encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'Duplicate JSON field: scope_limits'):
            read_schedule(self.root)

    def test_calendar_dates_and_evidence_are_checked(self):
        data = self.schedule()
        data['listed_operators'][0]['next_review_by'] = '2027-02-29'
        with self.assertRaisesRegex(ValueError, 'next_review_by'):
            self.read(data)
        data = self.schedule()
        data['listed_operators'][0]['evidence'][0]['as_of'] = '2026-04-31'
        with self.assertRaisesRegex(ValueError, 'as_of'):
            self.read(data)
        data = self.schedule()
        del data['listed_operators'][0]['evidence']
        with self.assertRaisesRegex(ValueError, 'evidence'):
            self.read(data)
        data['listed_operators'][0]['evidence'] = self.schedule()['listed_operators'][0]['evidence'][:1]
        with self.assertRaisesRegex(ValueError, 'evidence'):
            self.read(data)
