import json
import unicodedata

from jsonschema import Draft202012Validator


def unique_object(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'Duplicate JSON field: {key}')
        result[key] = value
    return result


def validate_schema(data, schema_path, label):
    schema = json.loads(schema_path.read_text(encoding='utf-8'))
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=Draft202012Validator.FORMAT_CHECKER)
    errors = []
    for error in validator.iter_errors(data):
        path = '/' + '/'.join(str(part) for part in error.absolute_path)
        errors.append(f'{label}{path}: {error.message}')
    if errors:
        raise ValueError('\n'.join(errors))


def read_schedule(root):
    filename = 'Schedule-A.json'
    try:
        data = json.loads((root / filename).read_text(encoding='utf-8'), object_pairs_hook=unique_object)
    except ValueError as error:
        raise ValueError(f'{filename}: {error}') from error
    validate_schema(data, root / 'schemas' / 'schedule-a.schema.json', filename)

    seen = set()
    for entry in data['listed_operators']:
        name = entry['legal_name']
        key = ' '.join(unicodedata.normalize('NFKC', name).casefold().split())
        if key in seen:
            raise ValueError(f'{filename}: duplicate legal_name: {name}')
        seen.add(key)
        scope = entry['scope_limits']
        if scope is not None and (scope.strip().casefold() in {'none', 'null', 'n/a', 'tbd', '-', '—', 'no express limits', 'no limits', 'unrestricted', 'not applicable'}
                                  or any(unicodedata.category(ch) in {'Cc', 'Cf'} for ch in scope)):
            raise ValueError(f'{filename}: use explicit null or a plain-text, substantive scope limit for {name}')
    return data
