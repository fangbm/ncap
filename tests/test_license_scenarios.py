import json
import re
import unittest
from pathlib import Path

from tools.schedule_validation import read_schedule, validate_schema


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / 'schemas' / 'license-scenarios.schema.json'


class LicenseScenariosTest(unittest.TestCase):
    def test_curated_cases_match_their_stated_assumptions(self):
        systems = {entry['system_id'] for entry in read_schedule(ROOT, 'C')['restricted_systems']}
        seen = set()
        for fixture in sorted((ROOT / 'tests' / 'license-scenarios').glob('*.json')):
            cases = json.loads(fixture.read_text(encoding='utf-8'))
            validate_schema(cases, SCHEMA, fixture.name)
            for case in cases:
                with self.subTest(case=case['id']):
                    self.assertNotIn(case['id'], seen)
                    seen.add(case['id'])
                    facts = case['facts']
                    uses_system_mode = case['mode'] == 'entity-and-system'
                    if facts['system_listed']:
                        self.assertIn('3.6', case['references'])
                        identity = facts.get('system_id')
                        hypothetical = facts.get('hypothetical_listing', False)
                        self.assertNotEqual(bool(identity), hypothetical)
                        if identity:
                            self.assertIn(identity, systems)

                    suffix = '-System' if uses_system_mode else ''
                    license_text = (ROOT / f"LICENSE-NCAP-{case['tier']}{suffix}.md").read_text(encoding='utf-8')
                    for reference in case['references']:
                        if reference.startswith('3.'):
                            self.assertRegex(license_text, rf'(?m)^{reference[-1]}\. \*\*')
                        else:
                            self.assertRegex(license_text, rf'(?m)^#{{2,3}} {re.escape(reference)}\.?[ \t]+')
                    self.assertIn('Schedule C. Restricted AI Systems', license_text)
                    self.assertEqual('Not adopted in the Entity-only mode.' in license_text, not uses_system_mode)

                    # These checks compare assumptions in the reviewed cases, not legal conclusions for arbitrary facts.
                    system_block = (uses_system_mode and facts['system_listed']
                                    and facts['system_processes_material'] and facts['system_known'])
                    permitted = not facts['relies_on_ncap'] or not (facts['entity_exclusion_applies'] or system_block)
                    additional = {}
                    if 'combination' in facts:
                        allowed = all(facts['combination'].values())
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
                    relinking = (permitted and facts['relies_on_ncap'] and case['tier'] == 'Component'
                                 and facts['distributes_component'])
                    file_source = (permitted and facts['relies_on_ncap'] and case['tier'] != 'Permissive'
                                   and facts.get('distributes_covered_files', False))
                    program_source = (permitted and facts['relies_on_ncap'] and case['tier'] in {'Program', 'Network'}
                                      and facts.get('distributes_integrated_program', False))
                    network_offer = (permitted and facts['relies_on_ncap'] and case['tier'] == 'Network'
                                     and facts['network_modified_interaction'])
                    self.assertEqual(case['expected'], {
                        'permitted': permitted, 'source_required': relinking or file_source or program_source or network_offer,
                        'relinking_required': relinking, **additional,
                    })
        self.assertTrue(seen, 'At least one review fixture must exist.')
