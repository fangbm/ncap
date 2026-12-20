import argparse
import json
import re
from pathlib import Path

from release_versions import release_metadata


ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / 'templates'
RECIPROCITY = ('file', 'component', 'program', 'network')
TIERS = ('Permissive', 'File', 'Component', 'Program', 'Network')


def table_cell(value):
    return value.replace('|', r'\|').replace('\n', ' ')


def schedule_rows(schedule):
    rows = []
    for operator in schedule['listed_operators']:
        evidence = ' '.join(
            f"{item['summary']} [Source dated {item['as_of']}]({item['url']})"
            for item in operator['evidence']
        )
        name = table_cell(operator['legal_name'])
        scope = table_cell(operator.get('scope_limits') or 'None')
        rows.append(f'| {name} | {scope} | {table_cell(evidence)} |')
    return '\n'.join(rows) if rows else '| None | None | No entities listed. |'


def render(expected_tag=None):
    schedule = json.loads((ROOT / 'Schedule-A.json').read_text(encoding='utf-8'))
    tag = schedule['release_tag']
    status, version_label = release_metadata(tag)
    if expected_tag is not None and tag != expected_tag:
        raise ValueError(f'Tag {expected_tag} does not match Schedule A release_tag {tag}.')
    if schedule['status'] != status:
        raise ValueError(f'Schedule A status for {tag} must be {status}.')
    if schedule['schedule_id'] != f'ncap-standard-{tag[1:]}':
        raise ValueError('Schedule ID must match the standard edition tag.')
    identifiers = {tier: f'LicenseRef-NCAP-{tier}-{tag[1:]}' for tier in TIERS}
    files = {identifier: f'LICENSE-NCAP-{tier}.md' for tier, identifier in identifiers.items()}
    if schedule['license_files'] != files:
        raise ValueError('Schedule A license identifiers and filenames must match the edition and tiers.')

    example = json.loads((ROOT / 'examples/release-license.json').read_text(encoding='utf-8'))
    if (example['ncap_template_tag'] != tag or example['schedule_id'] != schedule['schedule_id']
            or example['license_identifier'] not in files):
        raise ValueError('The release metadata example is out of sync with Schedule A.')

    template = (TEMPLATES / 'LICENSE.md').read_text(encoding='utf-8')
    rows = schedule_rows(schedule)
    for level, tier in enumerate(TIERS):
        clauses = ('source', *RECIPROCITY[:level]) if level else ('permissive',)
        obligations = '\n\n'.join(
            (TEMPLATES / 'reciprocity' / f'{name}.md').read_text(encoding='utf-8').strip()
            for name in clauses
        )
        values = {
            'tier': tier,
            'version_label': version_label,
            'license_identifier': identifiers[tier],
            'source_obligations': obligations,
            'schedule_id': schedule['schedule_id'],
            'schedule_rows': rows,
        }
        text = re.sub(r'\{\{([a-z_]+)\}\}', lambda match: values[match[1]], template)
        yield ROOT / files[identifiers[tier]], text


def main():
    parser = argparse.ArgumentParser(description='Render or verify the five NCAP license texts.')
    parser.add_argument('--check', action='store_true', help='Verify without modifying files.')
    parser.add_argument('--tag', help='Verify Schedule A matches the tag being built.')
    args = parser.parse_args()
    try:
        rendered = list(render(args.tag))
    except ValueError as error:
        parser.exit(1, f'{error}\n')
    differences = []
    for file, text in rendered:
        if args.check:
            if not file.exists() or file.read_text(encoding='utf-8') != text:
                differences.append(file.name)
        else:
            file.write_text(text, encoding='utf-8', newline='\n')
    if differences:
        parser.exit(1, 'Regenerate the license files with tools/render_licenses.py: ' + ', '.join(differences) + '\n')
    if args.check:
        print('All five license texts match the shared template, tier clauses, and Schedule A.')


if __name__ == '__main__':
    main()
