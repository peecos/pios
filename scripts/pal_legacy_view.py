"""Offline, read-only PAL legacy compatibility reference adapter v0.1.

It maps an already selected source; it neither adopts identities nor verifies
source authority. Existing integrations keep their own permission and update
contracts. Requires jsonschema>=4.18,<5 (including referencing) for validation.
"""
from copy import deepcopy
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def schema_validator(kind):
    """Load the three reference schemas locally; never retrieve remote refs."""
    from jsonschema import Draft202012Validator, FormatChecker
    from referencing import Registry, Resource
    schemas = {}
    for name in ('profile', 'thread', 'legacy-identity-view'):
        schema = json.loads((ROOT / f'docs/schemas/pal-{name}-v0.1.schema.json').read_text())
        Draft202012Validator.check_schema(schema)
        schemas[name] = schema
    registry = Registry().with_resources(
        (schema['$id'], Resource.from_contents(schema)) for schema in schemas.values())
    return Draft202012Validator(schemas[kind], registry=registry, format_checker=FormatChecker())


def _value_at(source, pointer):
    """Resolve a non-root RFC 6901 JSON Pointer, with strict array indices."""
    if not isinstance(pointer, str) or not re.fullmatch(r'(?:/(?:[^~/]|~[01])*)+', pointer):
        raise ValueError('Expected a non-root JSON Pointer')
    value = source
    for encoded in pointer.split('/')[1:]:
        token = encoded.replace('~1', '/').replace('~0', '~')
        if isinstance(value, dict) and token in value:
            value = value[token]
        elif isinstance(value, list) and re.fullmatch(r'0|[1-9][0-9]*', token):
            try:
                value = value[int(token)]
            except IndexError:
                raise ValueError('Source pointer does not resolve') from None
        else:
            raise ValueError('Source pointer does not resolve')
    if not isinstance(value, str):
        raise ValueError('Mapped identity and name must be strings; no coercion is permitted')
    return value


def validate_view(view):
    """Validate structure AND exact source/projection/reference agreement.

    Errors do not include private source values. A valid view is not evidence
    that a supplied snapshot is authentic, complete or current at its source.
    """
    if not schema_validator('legacy-identity-view').is_valid(view):
        raise ValueError('Invalid PAL legacy view structure')
    for key in ('pal_id', 'pal_name'):
        if view['pal'][key] != _value_at(view['source_record'], view['field_map'][key]):
            raise ValueError(f'Mapped {key} differs from its source')
    expected = {'source_namespace_ref': view['source_namespace_ref'], 'pal_id': view['pal']['pal_id']}
    if view['pal_ref'] != expected:
        raise ValueError('Legacy reference differs from its source identity')
    return view


def build_view(source_record, *, source_namespace_ref, source_record_ref,
               id_pointer='/agent_id', name_pointer='/presentation/display_name',
               source_schema_ref=None):
    """Retain every source field and value, including unknown extensions.

    The caller selects an already adopted persistent identity and supplies its
    stable source authority. Native agent/session IDs must not be substituted.
    No source mutation, field deletion, coercion, ID creation or writeback.
    """
    source = deepcopy(source_record)
    field_map = {'pal_id': id_pointer, 'pal_name': name_pointer}
    pal = {key: _value_at(source, pointer) for key, pointer in field_map.items()}
    view = {
        'record_type': 'pal.legacy-identity-view', 'schema_version': '0.1',
        'source_namespace_ref': source_namespace_ref, 'source_record_ref': source_record_ref,
        'source_record': source, 'field_map': field_map, 'pal': pal,
        'pal_ref': {'source_namespace_ref': source_namespace_ref, 'pal_id': pal['pal_id']}
    }
    if source_schema_ref is not None:
        view['source_schema_ref'] = source_schema_ref
    return validate_view(view)


def restore_source(view):
    """Return an independent copy of the original JSON data, not original bytes."""
    validate_view(view)
    return deepcopy(view['source_record'])
