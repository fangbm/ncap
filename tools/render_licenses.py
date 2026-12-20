import argparse
import json
import re
from html import escape
from pathlib import Path

from release_versions import release_metadata
from schedule_validation import read_schedule


ROOT = Path(__file__).resolve().parents[1]
TEMPLATES = ROOT / 'templates'
RECIPROCITY = ('file', 'component', 'program', 'network')
TIERS = ('Permissive', 'File', 'Component', 'Program', 'Network')
MODES = {'': 'Entity-only', '-System': 'Entity + System'}


def table_cell(value):
    return escape(value, quote=False).replace('\\', r'\\').replace('|', r'\|').replace('\n', ' ')


def evidence_links(items):
    return ' '.join(
        f"{table_cell(item['summary'])} [Source dated {item['as_of']}](<{item['url']}>)"
        for item in items
    )


def scope_cell(entry):
    scope = entry['scope_limits']
    return 'No express limits' if scope is None else table_cell(scope)


def schedule_rows(schedule):
    rows = []
    for operator in schedule['listed_operators']:
        name = table_cell(operator['legal_name'])
        rows.append(f"| {name} | {scope_cell(operator)} | {evidence_links(operator['evidence'])} |")
    return '\n'.join(rows) if rows else '| None | None | No entities listed. |'


def system_schedule(schedule):
    lines = ['## Schedule C. Restricted AI Systems', '', f"Schedule ID: `{schedule['schedule_id']}`.", '',
             f"Declared publication date: `{schedule['published_on']}`.", '',
             'Developer or publisher, specific product identifiers, version policy, and express scope limits determine each listing.', '',
             '| Developer and system | Kind | Specific identifiers | Version policy | Express scope limits | Public sources |',
             '| --- | --- | --- | --- | --- | --- |']
    for system in schedule['restricted_systems']:
        name = table_cell(f"{system['developer']} — {system['product']} ({system['system_id']})")
        identifiers = ', '.join(table_cell(identifier) for identifier in system['identifiers'])
        policy = system['version_policy']
        if policy == 'released-through':
            policy = f"Released through {system['released_through']} (inclusive)"
        elif policy == 'exact':
            policy = 'Exact versions: ' + ', '.join(table_cell(version) for version in system['exact_versions'])
        else:
            policy = 'All versions, including future official versions'
        lines.append(f"| {name} | {system['kind']} | {identifiers} | {policy} | {scope_cell(system)} | {evidence_links(system['evidence'])} |")
    if not schedule['restricted_systems']:
        lines.append('| None | — | — | — | — | No systems listed. |')
    return '\n'.join(lines)


def render(expected_tag=None):
    schedule = read_schedule(ROOT, 'A')
    systems = read_schedule(ROOT, 'C')
    tag = schedule['release_tag']
    status, version_label = release_metadata(tag)
    if expected_tag is not None and tag != expected_tag:
        raise ValueError(f'Tag {expected_tag} does not match Schedule A release_tag {tag}.')
    if schedule['status'] != status:
        raise ValueError(f'Schedule A status for {tag} must be {status}.')
    if schedule['schedule_id'] != f'ncap-standard-{tag[1:]}':
        raise ValueError('Schedule ID must match the standard edition tag.')
    if systems['release_tag'] != tag or systems['status'] != status or systems['schedule_id'] != f'ncap-systems-{tag[1:]}':
        raise ValueError('Schedule C release tag, status, and schedule ID must match this edition.')
    identifiers = {(tier, mode): f'LicenseRef-NCAP-{tier}{mode}-{tag[1:]}' for tier in TIERS for mode in MODES}
    files = {identifier: f'LICENSE-NCAP-{tier}{mode}.md' for (tier, mode), identifier in identifiers.items()}
    if schedule['license_files'] != files:
        raise ValueError('Schedule A license identifiers and filenames must match the edition and tiers.')

    example = json.loads((ROOT / 'examples/release-license.json').read_text(encoding='utf-8'))
    if (example['ncap_template_tag'] != tag or example['schedule_id'] != schedule['schedule_id']
            or example['license_identifier'] not in files
            or example['system_schedule_id'] != systems['schedule_id']
            or '-System-' not in example['license_identifier']):
        raise ValueError('The release metadata example is out of sync with the edition or schedules.')

    template = (TEMPLATES / 'LICENSE.md').read_text(encoding='utf-8')
    rows = schedule_rows(schedule)
    schedule_c = system_schedule(systems)
    for level, tier in enumerate(TIERS):
        clauses = ('source', *RECIPROCITY[:level]) if level else ('permissive',)
        obligations = '\n\n'.join(
            (TEMPLATES / 'reciprocity' / f'{name}.md').read_text(encoding='utf-8').strip()
            for name in clauses
        )
        for mode, label in MODES.items():
            identifier = identifiers[tier, mode]
            values = {
                'tier': tier,
                'exclusion_mode': label,
                'version_label': version_label,
                'license_identifier': identifier,
                'source_obligations': obligations,
                'schedule_id': schedule['schedule_id'],
                'schedule_rows': rows,
                'schedule_c': schedule_c if mode else '## Schedule C. Restricted AI Systems\n\nNot adopted in the Entity-only mode.',
            }
            text = re.sub(r'\{\{([a-z_]+)\}\}', lambda match: values[match[1]], template)
            yield ROOT / files[identifier], text


def main():
    parser = argparse.ArgumentParser(description='Render or verify the ten NCAP license texts.')
    parser.add_argument('--check', action='store_true', help='Verify without modifying files.')
    parser.add_argument('--tag', help='Verify Schedule A matches the tag being built.')
    args = parser.parse_args()
    try:
        rendered = list(render(args.tag))
    except (ValueError, OSError) as error:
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
        print('All ten license texts match the shared template, tier clauses, and applicable schedules.')


if __name__ == '__main__':
    main()
