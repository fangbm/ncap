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
MODES = {'': 'Entity-only', 'S': 'Entity + System'}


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


def render(expected_tag=None):
    schedule = read_schedule(ROOT)
    tag = schedule['release_tag']
    status, version_label = release_metadata(tag)
    if expected_tag is not None and tag != expected_tag:
        raise ValueError(f'Tag {expected_tag} does not match Schedule A release_tag {tag}.')
    if schedule['status'] != status:
        raise ValueError(f'Schedule A status for {tag} must be {status}.')
    if schedule['schedule_id'] != f'ncap-standard-{tag[1:]}':
        raise ValueError('Schedule ID must match the standard edition tag.')
    identifiers = {(level, suffix): f'LicenseRef-NCAP-{level}{suffix}-{tag[1:]}'
                   for level in range(len(TIERS)) for suffix in MODES}
    files = {identifier: f'LICENSE-NCAP-{level}{suffix}.md' for (level, suffix), identifier in identifiers.items()}
    if schedule['license_files'] != files:
        raise ValueError('Schedule A license identifiers and filenames must match the edition and tiers.')

    example = json.loads((ROOT / 'examples/release-license.json').read_text(encoding='utf-8'))
    if (example['ncap_template_tag'] != tag or example['schedule_id'] != schedule['schedule_id']
            or example['license_identifier'] not in files):
        raise ValueError('The release metadata example is out of sync with the edition or Schedule A.')

    template = (TEMPLATES / 'LICENSE.md').read_text(encoding='utf-8')
    rows = schedule_rows(schedule)
    system_definitions = (TEMPLATES / 'system-definitions.md').read_text(encoding='utf-8').strip() + '\n\n'
    system_restriction = (TEMPLATES / 'system-restriction.md').read_text(encoding='utf-8').strip() + '\n'
    for level, tier in enumerate(TIERS):
        clauses = ('source', *RECIPROCITY[:level]) if level else ('permissive',)
        obligations = '\n\n'.join(
            (TEMPLATES / 'reciprocity' / f'{name}.md').read_text(encoding='utf-8').strip()
            for name in clauses
        )
        for suffix, label in MODES.items():
            identifier = identifiers[level, suffix]
            values = {
                'license_name': f'NCAP-{level}{suffix}',
                'tier_description': tier,
                'exclusion_mode': label,
                'version_label': version_label,
                'license_identifier': identifier,
                'source_obligations': obligations,
                'schedule_id': schedule['schedule_id'],
                'schedule_rows': rows,
                'system_definitions': system_definitions if suffix else '',
                'system_restriction': system_restriction if suffix else '',
                'system_grant_note': ' The processing condition in Section 3.6 also applies to eligible recipients.' if suffix else '',
                'system_cure_note': (' For prohibited Processing under Section 3.6, stop the affected job or route and '
                                     'correct its configuration, including fallbacks where relevant. Remove improperly '
                                     'supplied copies under your control and request their removal by processors acting '
                                     'on your instructions where practicable.') if suffix else '',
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
    if args.check:
        expected_files = {file for file, _ in rendered}
        differences.extend(f'{file.name} (unexpected)' for file in sorted(set(ROOT.glob('LICENSE-NCAP-*.md')) - expected_files))
    if differences:
        parser.exit(1, 'Regenerate the license files with tools/render_licenses.py: ' + ', '.join(differences) + '\n')
    if args.check:
        print('All ten license texts match the shared template, tier clauses, and Schedule A.')


if __name__ == '__main__':
    main()
