import argparse
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / 'tests' / 'normative-clauses.json'
RULES = {
    'templates/LICENSE.md': {
        'entity-definition': '**Excluded Party**,',
        'model-scope': '**Restricted AI System** means',
        'alias-resolution': 'A provider alias is assessed',
        'grant': 'For the duration of the licensed rights,',
        'patent-grant': 'Subject to this License, each person',
        'patent-termination': 'If a recipient files or asserts',
        'control-suspension': 'If a recipient that validly obtained',
        'control-restoration': 'When the same recipient ceases',
        'tier-combination': 'You may include Licensed Material',
        'entity-exclusion': '1. **Scope of exclusion.**',
        'pass-through': '2. **No knowing pass-through.**',
        'public-availability': '3. **Public availability.**',
        'exceptions': '5. **Statutory exceptions and independent grants.**',
        'system-processing': '6. **Restricted AI Systems.**',
        'breach-termination': 'If you violate a condition',
        'cure': 'If you are eligible for the grant',
    },
    'templates/reciprocity/file.md': {'file-source': '**File reciprocity.**'},
    'templates/reciprocity/component.md': {'component-source': '**Component reciprocity.**',
                                         'component-relinking': 'When you distribute a copy of the component'},
    'templates/reciprocity/program.md': {'program-source': '**Program reciprocity.**'},
    'templates/reciprocity/network.md': {'network-source': '**Network reciprocity.**'},
}
DIRECTION = {
    'entity-exclusion': 'grants no permission for an act by an Excluded Party',
    'pass-through': 'must not knowingly distribute Licensed Material',
    'exceptions': 'imposes no condition on an act that may lawfully be performed without those grants',
    'system-processing': 'must not knowingly use, direct, or authorize a Restricted AI System',
    'network-source': 'applies only to users eligible to receive a license under Section 2',
}


def extract_clauses(root=ROOT):
    clauses = {}
    for filename, entries in RULES.items():
        lines = (root / filename).read_text(encoding='utf-8').splitlines()
        for key, anchor in entries.items():
            matches = [line for line in lines if line.startswith(anchor)]
            if len(matches) != 1:
                raise ValueError(f'{filename}: expected one normative line for {key}, found {len(matches)}')
            clauses[key] = matches[0]
    return clauses


def check_direction(clauses):
    for name, wording in DIRECTION.items():
        if wording not in clauses[name]:
            raise ValueError(f'Normative direction changed for {name}: expected {wording!r}')


def check_snapshot(clauses, expected):
    changed = sorted(key for key in clauses.keys() | expected.keys() if clauses.get(key) != expected.get(key))
    if changed:
        raise ValueError('Normative snapshot changed and requires human review: ' + ', '.join(changed))


def main():
    parser = argparse.ArgumentParser(description='Check or refresh the reviewed NCAP clause snapshot.')
    parser.add_argument('--refresh', action='store_true', help='Prepare an updated snapshot for human review.')
    args = parser.parse_args()
    try:
        clauses = extract_clauses()
        check_direction(clauses)
        if args.refresh:
            SNAPSHOT.write_text(json.dumps(clauses, ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
        else:
            check_snapshot(clauses, json.loads(SNAPSHOT.read_text(encoding='utf-8')))
    except ValueError as error:
        parser.exit(1, f'{error}\n')


if __name__ == '__main__':
    main()
