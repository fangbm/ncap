import argparse
import json
from hashlib import sha256
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SNAPSHOT = ROOT / 'tests' / 'normative-clauses.json'
RULES = {
    'templates/LICENSE.md': {
        'entity-definition': '**Excluded Party**,',
        'integrated-program': 'An **Integrated Program** is',
        'model-provenance': '**Restricted AI Model** means',
        'model-derivatives': 'Model identity follows',
        'model-control': "An acquired affiliate's existing models",
        'processing-definition': '{{tool_definition}}**Process** means',
        'model-processing': '6. **Restricted AI Models.**',
        'processing-cure': 'For prohibited Processing under Section 3.6',
        'listing-finality': 'The AI Platform Operator criteria govern listing decisions only.',
        'grant': 'For the duration of the licensed rights,',
        'patent-grant': 'Subject to this License, each person',
        'patent-termination': 'If a recipient files or asserts',
        'control-suspension': 'If a recipient that validly obtained',
        'control-restoration': 'When the same recipient ceases',
        'tier-combination': 'You may include Licensed Material',
        'upstream-preservation': 'Preserve each upstream copyright notice',
        'entity-exclusion': '1. **Scope of exclusion.**',
        'pass-through': '2. **No knowing pass-through.**',
        'public-availability': '3. **Public availability.**',
        'notices': '4. **Preservation of notices.**',
        'exceptions': '5. **Statutory exceptions and independent grants.**',
        'breach-termination': 'If you violate a condition',
        'cure': 'If you are eligible for the grant',
        'corrective-steps': 'Corrective steps may include',
    },
    'templates/tool-definition.md': {'tool-provenance': '**Restricted AI Tool** means',
                                     'tool-derivatives': 'A modified, forked, renamed, or repackaged tool'},
    'templates/tool-restriction.md': {'tool-processing': '7. **Restricted AI Tools.**'},
    'templates/reciprocity/permissive.md': {'permissive-distribution': 'You may distribute closed-source versions.'},
    'templates/reciprocity/source.md': {'corresponding-source': '**Corresponding Source** means',
                                       'provide-source': '**Provide Source** means'},
    'templates/reciprocity/file.md': {'file-source': '**File reciprocity.**'},
    'templates/reciprocity/component.md': {'component-source': '**Component reciprocity.**',
                                         'component-relinking': 'When you distribute a copy of the component'},
    'templates/reciprocity/program.md': {'program-source': '**Program reciprocity.**',
                                        'program-trigger': 'Distribution triggers the obligation'},
    'templates/reciprocity/network.md': {'network-source': '**Network reciprocity.**',
                                        'network-unmodified': 'An operator may satisfy this obligation'},
}
DIRECTION = {
    'entity-exclusion': 'grants no permission for an act by an Excluded Party',
    'pass-through': 'must not knowingly distribute Licensed Material',
    'exceptions': 'imposes no condition on an act that may lawfully be performed without those grants',
    'model-processing': 'must not knowingly use, direct, or authorize a Restricted AI Model',
    'tool-processing': 'must not knowingly use, direct, or authorize a Restricted AI Tool',
    'tool-derivatives': "retains substantial portions of the restricted tool's AI workflow implementation remains covered",
    'processing-cure': 'stop the affected job or route and correct its configuration',
    'network-source': 'applies only to users eligible to receive a license under Section 2',
    'network-unmodified': 'Running an unmodified copy does not trigger this network source requirement',
    'notices': 'with the copyright notices, the complete text of this License, and the applicable Schedule A',
    'file-source': 'you must provide the Corresponding Source of the file',
    'component-source': 'you must also provide the Corresponding Source for the modified component',
    'component-relinking': "You must provide the component's Corresponding Source and either use a replaceable linking mechanism",
    'program-source': 'you must also provide its Corresponding Source under this License',
    'tier-combination': 'both have the same exclusion mode',
}


def read_templates(root=ROOT):
    return {path.relative_to(root).as_posix(): path.read_text(encoding='utf-8')
            for path in sorted((root / 'templates').rglob('*.md'))}


def extract_clauses(templates):
    clauses = {}
    for filename, entries in RULES.items():
        lines = templates[filename].splitlines()
        for key, anchor in entries.items():
            matches = [line for line in lines if line.startswith(anchor)]
            if len(matches) != 1:
                raise ValueError(f'{filename}: expected one normative line for {key}, found {len(matches)}')
            clauses[key] = matches[0]
    return clauses


def template_snapshot(templates):
    # read_text normalizes Git working-tree line endings before computing the snapshot.
    return {name: sha256(text.encode('utf-8')).hexdigest() for name, text in templates.items()}


def check_direction(clauses):
    for name, wording in DIRECTION.items():
        if wording not in clauses[name]:
            raise ValueError(f'Normative direction changed for {name}: expected {wording!r}')


def check_snapshot(templates, expected):
    actual = template_snapshot(templates)
    changed = sorted(name for name in actual.keys() | expected.keys() if actual.get(name) != expected.get(name))
    if changed:
        raise ValueError('Normative snapshot changed and requires human review: ' + ', '.join(changed))


def main():
    parser = argparse.ArgumentParser(description='Check or refresh the reviewed NCAP clause snapshot.')
    parser.add_argument('--refresh', action='store_true', help='Prepare an updated snapshot for human review.')
    args = parser.parse_args()
    try:
        templates = read_templates()
        check_direction(extract_clauses(templates))
        if args.refresh:
            SNAPSHOT.write_text(json.dumps(template_snapshot(templates), ensure_ascii=False, indent=2) + '\n', encoding='utf-8', newline='\n')
        else:
            check_snapshot(templates, json.loads(SNAPSHOT.read_text(encoding='utf-8')))
    except ValueError as error:
        parser.exit(1, f'{error}\n')


if __name__ == '__main__':
    main()
