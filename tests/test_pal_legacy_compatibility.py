"""Lossless legacy identity views, not live adoption or source authentication."""
from copy import deepcopy
import json
from pathlib import Path
import unittest

from scripts.pal_legacy_view import build_view, restore_source, schema_validator, validate_view
try:
    import jsonschema
except ImportError:
    jsonschema = None

ROOT = Path(__file__).resolve().parents[1]


@unittest.skipIf(jsonschema is None, 'jsonschema required for PAL compatibility tests')
class LegacyIdentityCompatibilityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.view = json.loads((ROOT / 'docs/examples/pal-legacy-identity-view-v0.1.json').read_text())
        cls.validator = schema_validator('legacy-identity-view')
        cls.thread_validator = schema_validator('thread')
        cls.profile_validator = schema_validator('profile')

    def build(self, source, **kwargs):
        return build_view(source, source_namespace_ref='example:legacy-identity-authority',
                          source_record_ref='example:source@2', **kwargs)

    def test_complete_fixture_and_original_contract(self):
        validate_view(self.view)
        schema = json.loads((ROOT / 'docs/schemas/persistent-agent-profile-v0.1.schema.json').read_text())
        jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker()).validate(self.view['source_record'])

    def test_round_trip_all_fields_and_unrecognized_metadata_without_mutation(self):
        original = deepcopy(self.view['source_record'])
        original['future_unknown_field'] = {'false': False, 'zero': 0, 'none': None, 'list': [1, '1', '']}
        before = deepcopy(original)
        view = self.build(original)
        self.assertEqual(original, before)
        self.assertEqual(restore_source(view), before)
        original['future_unknown_field']['list'].append('caller mutation')
        restored = restore_source(view)
        restored['future_unknown_field']['list'].append('output mutation')
        self.assertEqual(view['source_record'], before)

    def test_identity_literal_assignment_native_bindings_and_pending_state_survive(self):
        original = self.view['source_record']
        restored = restore_source(self.build(original))
        self.assertEqual(self.view['pal']['pal_id'], original['agent_id'])
        self.assertTrue(original['agent_id'].startswith('agent_'))
        for field in ('accountability', 'execution_bindings', 'extensions', 'owner_ref', 'provenance'):
            self.assertEqual(restored[field], original[field])
        self.assertEqual(restored['accountability']['assignment_ref'], 'example:assignment-001')
        native = restored['extensions']['example:unmapped-source-metadata']
        self.assertEqual(native['native_bindings']['agent_id'], 'native-agent-4')
        self.assertEqual(native['pending_operations'][0]['state'], 'outcome_unknown')

    def test_identity_authority_disambiguates_same_literal(self):
        other = build_view(self.view['source_record'], source_namespace_ref='example:other-authority',
                           source_record_ref='example:other-source')
        self.assertEqual(other['pal']['pal_id'], self.view['pal']['pal_id'])
        self.assertNotEqual(other['pal_ref'], self.view['pal_ref'])

    def test_source_location_and_name_changes_preserve_identity_reference(self):
        original = deepcopy(self.view['source_record'])
        original['presentation']['display_name'] = 'New display name'
        moved = self.build(original)
        self.assertNotEqual(moved['source_record_ref'], self.view['source_record_ref'])
        self.assertEqual(moved['pal_ref'], self.view['pal_ref'])

    def test_scoped_reference_works_in_thread_with_all_schemas_resolved_locally(self):
        thread = {'thread_id': 'example:continuing-thread', 'thread_name': 'General',
                  'pal_ref': self.view['pal_ref']}
        self.thread_validator.validate(thread)
        for state in ('open', 'archived'):
            current = dict(thread, lifecycle=state)
            self.thread_validator.validate(current)
            self.assertEqual(current['thread_id'], thread['thread_id'])
        self.assertFalse(self.thread_validator.is_valid(dict(thread, pal_ref=self.view['pal']['pal_id'])))

    def test_ordinary_qualified_profiles_and_references_are_unchanged(self):
        pal = {'pal_id': 'example:existing-qualified-id', 'pal_name': 'Example'}
        self.profile_validator.validate(pal)
        self.thread_validator.validate({'thread_id': 'example:thread', 'thread_name': 'General', 'pal_ref': pal['pal_id']})
        self.assertFalse(self.profile_validator.is_valid(self.view['pal']))
        qualified_source = deepcopy(self.view['source_record'])
        qualified_source['agent_id'] = pal['pal_id']
        with self.assertRaises(ValueError):
            self.build(qualified_source)
        scoped = dict(self.view['pal_ref'], pal_id=pal['pal_id'])
        self.assertFalse(self.thread_validator.is_valid({'thread_id': 'example:thread', 'thread_name': 'General', 'pal_ref': scoped}))

    def test_qualified_references_reject_whitespace_without_normalizing(self):
        for suffix in ('\n', '\r', '\t', ' '):
            with self.subTest(suffix=repr(suffix)):
                pal = {'pal_id': 'example:identity' + suffix, 'pal_name': 'Example'}
                self.assertFalse(self.profile_validator.is_valid(pal))
                thread = {'thread_id': 'example:thread', 'pal_ref': 'example:identity', 'thread_name': 'General'}
                for field in ('thread_id', 'pal_ref'):
                    self.assertFalse(self.thread_validator.is_valid(dict(thread, **{field: thread[field] + suffix})))
                for field in ('source_namespace_ref', 'source_record_ref', 'source_schema_ref'):
                    view = deepcopy(self.view)
                    view[field] += suffix
                    if field == 'source_namespace_ref':
                        view['pal_ref'][field] = view[field]
                    with self.assertRaises(ValueError):
                        validate_view(view)
                thread['pal_ref'] = dict(self.view['pal_ref'], source_namespace_ref='example:authority' + suffix)
                self.assertFalse(self.thread_validator.is_valid(thread))

    def test_earlier_thread_and_optional_default_reference_reject_newlines(self):
        schema = json.loads((ROOT / 'docs/schemas/agent-thread-v0.1.schema.json').read_text())
        checker = jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker())
        fixture = json.loads((ROOT / 'docs/examples/agent-threads-v0.1.json').read_text())
        thread = deepcopy(fixture['threads'][0])
        checker.validate(thread)
        for field in ('thread_id', 'agent_ref', 'canonical_source_ref'):
            self.assertFalse(checker.is_valid(dict(thread, **{field: thread[field] + '\n'})))
        schema = json.loads((ROOT / 'docs/schemas/persistent-agent-profile-v0.1.schema.json').read_text())
        checker = jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker())
        profile = dict(self.view['source_record'], default_thread_ref='example:default')
        checker.validate(profile)
        profile['default_thread_ref'] += '\n'
        self.assertFalse(checker.is_valid(profile))

    def test_projection_mismatch_rejected_beyond_schema_validation(self):
        for field, value in [('pal_id', 'agent_different'), ('pal_name', 'Different')]:
            view = deepcopy(self.view)
            view['pal'][field] = value
            self.assertTrue(self.validator.is_valid(view))
            with self.assertRaises(ValueError):
                validate_view(view)

    def test_reference_namespace_and_id_mismatch_rejected(self):
        for field, value in [('source_namespace_ref', 'example:another-authority'), ('pal_id', 'agent_different')]:
            view = deepcopy(self.view)
            view['pal_ref'][field] = value
            with self.assertRaises(ValueError):
                validate_view(view)

    def test_versions_unknown_view_fields_and_unqualified_authority_rejected(self):
        for field, value in [('schema_version', '0.2'), ('record_type', 'pal.profile'),
                             ('source_namespace_ref', 'a-machine'), ('surprise', True)]:
            with self.subTest(field=field):
                view = dict(self.view, **{field: value})
                with self.assertRaises(ValueError):
                    validate_view(view)

    def test_missing_or_nonstring_identity_and_name_are_not_invented_or_coerced(self):
        for value in (None, 1, False, [], {}, '', '  ', 'agent a', 'agent_a\n'):
            source = deepcopy(self.view['source_record'])
            source['agent_id'] = value
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.build(source)
        for value in (None, 1, False, [], {}, '', '  '):
            source = deepcopy(self.view['source_record'])
            source['presentation']['display_name'] = value
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.build(source)
        for remove in ('agent_id', 'presentation'):
            source = deepcopy(self.view['source_record'])
            del source[remove]
            with self.assertRaises(ValueError):
                self.build(source)

    def test_explicit_alternate_paths_escaped_tokens_and_arrays(self):
        source = {'identity/record': {'~id': 'agent_existing'}, 'names': [{'name': 'Example'}]}
        view = self.build(source, id_pointer='/identity~1record/~0id', name_pointer='/names/0/name')
        self.assertEqual(view['pal'], {'pal_id': 'agent_existing', 'pal_name': 'Example'})
        self.assertEqual(restore_source(view), source)

    def test_invalid_pointers_and_array_indices_are_reported(self):
        source = {'names': [{'name': 'Example'}], 'agent_id': 'agent_existing'}
        for pointer in ('', '#/agent_id', '/missing', '/bad~2escape', '/names/-/name',
                        '/names/01/name', '/names/-1/name', '/names/2/name', '/names/0'):
            with self.subTest(pointer=pointer), self.assertRaises(ValueError):
                self.build(source, name_pointer=pointer)

    def test_parallel_assignments_do_not_overwrite_legacy_assignment(self):
        original = deepcopy(self.view['source_record'])
        view = self.build(original)
        additional_assignments = [
            {'assignment_id': 'example:assignment-002', 'pal_ref': view['pal_ref'], 'scope_ref': 'example:new-scope'}]
        self.assertNotEqual(additional_assignments[0]['assignment_id'], original['accountability']['assignment_ref'])
        self.assertEqual(view['source_record']['accountability'], original['accountability'])
        self.assertEqual(view['source_record']['execution_bindings'], original['execution_bindings'])

    def test_failed_mapping_does_not_mutate_source_or_disclose_values(self):
        source = {'agent_id': 'agent_existing', 'private_metadata': 'do-not-include-in-errors'}
        before = deepcopy(source)
        with self.assertRaises(ValueError) as error:
            self.build(source)
        self.assertEqual(before, source)
        self.assertNotIn(source['private_metadata'], str(error.exception))


if __name__ == '__main__':
    unittest.main()
