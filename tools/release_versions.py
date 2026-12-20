import re


RELEASE_NAMESPACE = 'v[0-9]*.[0-9]*'
NUMBER = r'(?:0|[1-9][0-9]*)'
RELEASE_TAG = re.compile(
    rf'v(?P<number>{NUMBER}\.{NUMBER}(?:\.{NUMBER})?)(?:(?P<draft>-draft)|-rc\.(?P<rc>[1-9][0-9]*))?'
)


def release_metadata(tag):
    match = RELEASE_TAG.fullmatch(tag)
    if not match:
        raise ValueError(f'Unsupported release tag: {tag}')
    label = f'Version {match["number"]}'
    if match['draft']:
        return 'discussion-draft', f'{label} (discussion draft)'
    if match['rc']:
        return 'release-candidate', f'{label} (release candidate {match["rc"]})'
    return 'release', label
