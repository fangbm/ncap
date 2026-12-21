import json
import unittest

from tools.normative_clauses import SNAPSHOT, check_direction, check_snapshot, extract_clauses


class NormativeClausesTest(unittest.TestCase):
    def setUp(self):
        self.clauses = extract_clauses()
        self.expected = json.loads(SNAPSHOT.read_text(encoding='utf-8'))

    def test_normative_snapshot_and_permission_direction(self):
        check_snapshot(self.clauses, self.expected)
        check_direction(self.clauses)

    def test_reject_prohibition_and_eligibility_reversals(self):
        for clause, original, replacement in (
            ('system-processing', 'must not knowingly use', 'may knowingly use'),
            ('pass-through', 'must not knowingly distribute', 'may knowingly distribute'),
            ('entity-exclusion', 'grants no permission', 'grants permission'),
            ('network-source', 'applies only to users eligible', 'applies even to users ineligible'),
            ('network-unmodified', 'does not trigger this network source requirement', 'triggers this network source requirement'),
            ('notices', 'the copyright notices, the complete text of this License', 'the binary and any optional notices'),
            ('component-relinking', 'You must provide', 'You need not provide'),
            ('tier-combination', 'both have the same exclusion mode', 'the exclusion modes may differ'),
        ):
            with self.subTest(clause=clause):
                self.assertIn(original, self.clauses[clause])
                mutated = {**self.clauses, clause: self.clauses[clause].replace(original, replacement, 1)}
                with self.assertRaisesRegex(ValueError, clause):
                    check_snapshot(mutated, self.expected)
                with self.assertRaisesRegex(ValueError, clause):
                    check_direction(mutated)

    def test_detect_substantive_change_without_a_polarity_change(self):
        original = self.clauses['cure']
        mutated = {**self.clauses, 'cure': original.replace('within 30 days', 'within 15 days', 1)}
        self.assertNotEqual(mutated['cure'], original)
        check_direction(mutated)
        with self.assertRaisesRegex(ValueError, 'cure'):
            check_snapshot(mutated, self.expected)
