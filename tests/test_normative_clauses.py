import json
import unittest

from tools.normative_clauses import SNAPSHOT, check_direction, check_snapshot, extract_clauses, read_templates


class NormativeClausesTest(unittest.TestCase):
    def setUp(self):
        self.templates = read_templates()
        self.expected = json.loads(SNAPSHOT.read_text(encoding='utf-8'))

    def mutation(self, name, old, new):
        self.assertIn(old, self.templates[name])
        return {**self.templates, name: self.templates[name].replace(old, new, 1)}

    def test_full_template_snapshot_and_permission_direction(self):
        check_snapshot(self.templates, self.expected)
        check_direction(extract_clauses(self.templates))

    def test_reject_permission_and_obligation_reversals(self):
        for name, clause, original, replacement in (
            ('templates/LICENSE.md', 'model-processing', 'must not knowingly use', 'may knowingly use'),
            ('templates/tool-restriction.md', 'tool-processing', 'must not knowingly use', 'may knowingly use'),
            ('templates/tool-definition.md', 'tool-derivatives', 'remains covered', 'is exempt'),
            ('templates/LICENSE.md', 'pass-through', 'must not knowingly distribute', 'may knowingly distribute'),
            ('templates/LICENSE.md', 'entity-exclusion', 'grants no permission', 'grants permission'),
            ('templates/LICENSE.md', 'notices', 'the copyright notices, the complete text of this License', 'optional notices'),
            ('templates/LICENSE.md', 'tier-combination', 'both have the same exclusion mode', 'the exclusion modes may differ'),
            ('templates/LICENSE.md', 'processing-cure', 'stop the affected job or route', 'continue the affected job or route'),
            ('templates/reciprocity/network.md', 'network-source', 'applies only to users eligible', 'applies even to users ineligible'),
            ('templates/reciprocity/network.md', 'network-unmodified', 'does not trigger this network source requirement', 'triggers this network source requirement'),
            ('templates/reciprocity/component.md', 'component-relinking', 'You must provide', 'You need not provide'),
        ):
            with self.subTest(clause=clause):
                mutant = self.mutation(name, original, replacement)
                with self.assertRaisesRegex(ValueError, name):
                    check_snapshot(mutant, self.expected)
                with self.assertRaisesRegex(ValueError, clause):
                    check_direction(extract_clauses(mutant))

    def test_snapshot_detects_non_polarity_legal_changes(self):
        for original, replacement in (
            ('is distributed or operated as a functional whole', 'is distributed as a functional whole'),
            ('within 30 days', 'within 15 days'),
            ('Mandatory law and applicable statutory exceptions prevail.', 'Mandatory law applies only by agreement.'),
        ):
            with self.subTest(original=original):
                mutant = self.mutation('templates/LICENSE.md', original, replacement)
                with self.assertRaisesRegex(ValueError, 'templates/LICENSE.md'):
                    check_snapshot(mutant, self.expected)

    def test_snapshot_rejects_added_or_removed_templates(self):
        for mutant in ({**self.templates, 'templates/new.md': 'new terms'},
                       {name: text for name, text in self.templates.items() if name != 'templates/tool-definition.md'}):
            with self.assertRaisesRegex(ValueError, 'Normative snapshot changed'):
                check_snapshot(mutant, self.expected)
