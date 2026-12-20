import argparse
import json
import re
import subprocess
from fnmatch import fnmatchcase
from pathlib import Path

from release_versions import RELEASE_NAMESPACE, RELEASE_TAG


ROOT = Path(__file__).resolve().parents[1]
LOCK = 'release-tags.json'


def git(*args):
    return subprocess.check_output(['git', *args], cwd=ROOT, text=True, encoding='utf-8')


def main():
    parser = argparse.ArgumentParser(description='Verify the recorded NCAP release refs.')
    parser.add_argument('--baseline', help='Prior main revision for checking the append-only lock.')
    parser.add_argument('--lock-ref', help='Read the lock from this revision instead of the working tree.')
    parser.add_argument('--local', action='store_true', help='Check local refs before pushing a release.')
    args = parser.parse_args()

    lock = git('show', f'{args.lock_ref}:{LOCK}') if args.lock_ref else (ROOT / LOCK).read_text(encoding='utf-8')
    expected = json.loads(lock)
    if not isinstance(expected, dict) or not expected or not all(
        RELEASE_TAG.fullmatch(tag) and isinstance(oid, str) and re.fullmatch(r'[0-9a-f]{40}', oid)
        for tag, oid in expected.items()
    ):
        parser.exit(1, f'{LOCK} must map NCAP release tags to their exact Git ref object IDs.\n')

    if args.baseline and args.baseline.strip('0') and git('ls-tree', args.baseline, '--', LOCK).strip():
        prior = json.loads(git('show', f'{args.baseline}:{LOCK}'))
        changed = [tag for tag, oid in prior.items() if expected.get(tag) != oid]
        if changed:
            parser.exit(1, 'Existing release lock entries changed or disappeared: ' + ', '.join(changed) + '\n')

    if args.local:
        refs = git('for-each-ref', '--format=%(objectname) %(refname)', 'refs/tags')
    else:
        refs = git('ls-remote', '--refs', '--tags', 'origin')
    actual = {}
    problems = []
    for line in refs.splitlines():
        oid, full_ref = line.split()
        tag = full_ref.removeprefix('refs/tags/')
        if '/' in tag or not fnmatchcase(tag, RELEASE_NAMESPACE):
            continue
        if not RELEASE_TAG.fullmatch(tag):
            problems.append(f'{tag} uses the protected release namespace but is not a supported release tag')
        else:
            actual[tag] = oid

    for tag, oid in expected.items():
        if tag not in actual:
            problems.append(f'{tag} is missing')
        elif actual[tag] != oid:
            problems.append(f'{tag} was moved: expected {oid}, found {actual[tag]}')
    problems.extend(f'{tag} is not recorded in {LOCK}' for tag in sorted(actual.keys() - expected.keys()))
    if problems:
        parser.exit(1, '\n'.join(problems) + '\n')
    print(f'Verified {len(expected)} immutable release tag refs.')


if __name__ == '__main__':
    main()
