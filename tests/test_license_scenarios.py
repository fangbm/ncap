import json
import re
import unittest
from pathlib import Path

from tools.schedule_validation import validate_schema


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / 'schemas' / 'license-scenarios.schema.json'
RESTRICTED_ORIGINS = {'listed-entity', 'legal-successor', 'controlled-affiliate', 'successor-controlled-affiliate'}


class LicenseScenariosTest(unittest.TestCase):
    def test_curated_cases_match_their_stated_assumptions(self):
        seen = set()
        for fixture in sorted((ROOT / 'tests' / 'license-scenarios').glob('*.json')):
            cases = json.loads(fixture.read_text(encoding='utf-8'))
            validate_schema(cases, SCHEMA, fixture.name)
            for case in cases:
                with self.subTest(case=case['id']):
                    self.assertNotIn(case['id'], seen)
                    seen.add(case['id'])
                    facts = case['facts']
                    suffix = case['suffix']
                    level = case['level']
                    license_text = (ROOT / f'LICENSE-NCAP-{level}{suffix}.md').read_text(encoding='utf-8')
                    for reference in case['references']:
                        if reference.startswith('3.'):
                            self.assertRegex(license_text, rf'(?m)^{reference[-1]}\. \*\*')
                        else:
                            self.assertRegex(license_text, rf'(?m)^#{{2,3}} {re.escape(reference)}\.?[ \t]+')
                    self.assertIn('6. **Restricted AI Models.**', license_text)
                    self.assertEqual('7. **Restricted AI Tools.**' in license_text, suffix == 'E')

                    # These checks compare assumptions in the reviewed cases, not legal conclusions for arbitrary facts.
                    in_scope = facts.get('within_schedule_scope', True)
                    model_block = (in_scope and facts['model_origin'] in RESTRICTED_ORIGINS | {'substantial-weights'}
                                   and facts['model_processes_material'] and facts['model_known'])
                    tool_block = (in_scope and suffix == 'E' and facts['tool_origin'] in RESTRICTED_ORIGINS | {'substantial-workflow'}
                                  and facts['tool_processes_material'] and facts['tool_known'])
                    if facts.get('prior_independent_grant'):
                        self.assertFalse(facts['relies_on_ncap'])
                        self.assertIn('3.5', case['references'])
                    permitted = not facts['relies_on_ncap'] or not (facts['entity_exclusion_applies'] or model_block or tool_block)
                    additional = {}
                    if 'combination' in facts:
                        combination = facts['combination']
                        self.assertEqual(combination['to_level'], level)
                        allowed = (combination['from_level'] < combination['to_level']
                                   and combination['same_version'] and combination['same_mode']
                                   and combination['equivalent_schedule_a'] and combination['authority_for_other_parts'])
                        additional['combination_allowed'] = allowed
                        permitted = permitted and allowed
                    if 'control_phase' in facts:
                        state = 'active'
                        if facts.get('prior_termination'):
                            state = 'terminated'
                        elif facts['control_phase'] == 'excluded-control':
                            state = 'suspended'
                        additional.update(license_state=state, prior_lawful_acts_remain_authorized=True)
                        permitted = permitted and state == 'active'
                    if 'patent_assertion' in facts:
                        additional.update(
                            patent_grant_in_force=facts['patent_assertion'] != 'affirmative-claim',
                            copyright_grant_in_force=True,
                        )
                    if 'cure' in facts:
                        cure = facts['cure']
                        within_first_notice = cure['first_notice'] and cure['days_after_notice'] is not None and cure['days_after_notice'] <= 30
                        completed_notice_period = not cure['notice_identifies_violation'] and cure['days_since_cure'] >= 60
                        additional['reinstatement'] = 'permanent' if within_first_notice or completed_notice_period else 'provisional'
                    under_grant = permitted and facts['relies_on_ncap']
                    relinking = under_grant and level >= 2 and facts['distributes_component']
                    component_source = under_grant and level >= 2 and facts.get('distributes_modified_component', False)
                    file_source = under_grant and level >= 1 and facts.get('distributes_covered_files', False)
                    program_source = under_grant and level >= 3 and facts.get('distributes_integrated_program', False)
                    network_offer = (under_grant and level == 4 and facts['network_interaction']
                                     and facts['network_version_modified'])
                    if 'distributes_licensed_copy' in facts:
                        self.assertIn('3.4', case['references'])
                        additional['notices_required'] = (
                            ['copyright', 'license', 'schedule-a'] if under_grant and facts['distributes_licensed_copy'] else []
                        )
                    self.assertEqual(case['expected'], {
                        'permitted': permitted,
                        'source_required': relinking or component_source or file_source or program_source or network_offer,
                        'relinking_required': relinking, **additional,
                    })
        self.assertTrue(seen, 'At least one review fixture must exist.')
