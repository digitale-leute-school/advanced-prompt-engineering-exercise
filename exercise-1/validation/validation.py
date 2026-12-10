"""Offline schema-subset and quote checks; not a general JSON Schema validator."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

def validate(value, schema, path='$'):
    """Fail-closed validator for type/properties/required/items/additionalProperties.

    This small demo is not a general JSON Schema implementation.
    """
    allowed = {'type', 'properties', 'required', 'items', 'additionalProperties', 'description'}
    if set(schema) - allowed:
        raise ValueError(f'{path}: unsupported schema keyword')
    types = schema['type']
    types = types if isinstance(types, list) else [types]
    actual = 'null' if value is None else {str: 'string', dict: 'object', list: 'array'}.get(type(value))
    if actual not in types:
        raise ValueError(f'{path}: expected {types}, got {type(value).__name__}')
    if actual == 'object':
        missing = set(schema.get('required', [])) - set(value)
        extra = set(value) - set(schema['properties'])
        if missing or (extra and schema.get('additionalProperties') is False):
            raise ValueError(f'{path}: missing={sorted(missing)}, extra={sorted(extra)}')
        for key, item in value.items():
            validate(item, schema['properties'][key], f'{path}.{key}')
    elif actual == 'array':
        for i, item in enumerate(value):
            validate(item, schema['items'], f'{path}[{i}]')

def check_result(result, diff):
    validate(result, json.loads((ROOT / 'schema.json').read_text()))
    for item in result['breaking_changes'] + result['other_changes']:
        if not item['evidence']:
            raise ValueError('Every change needs evidence')
        for quote in item['evidence']:
            if not quote.strip() or quote not in diff:
                raise ValueError(f'Evidence not found in input: {quote!r}')
