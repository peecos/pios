"""PAL structural boundaries and fixture relationships, not runtime authorization."""
from copy import deepcopy
import json
from pathlib import Path
from scripts.pal_legacy_view import schema_validator
import unittest

try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:
    Draft202012Validator = None

ROOT = Path(__file__).resolve().parents[1]


@unittest.skipIf(Draft202012Validator is None, 'jsonschema required for PAL reference tests')
class PalSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schemas = {}
        for name in ('profile', 'thread'):
            data = json.loads((ROOT / f'docs/schemas/pal-{name}-v0.1.schema.json').read_text())
            Draft202012Validator.check_schema(data)
            cls.schemas[name] = schema_validator(name)
        cls.minimum = json.loads((ROOT / 'docs/examples/pal-minimal-v0.1.json').read_text())
        cls.example = json.loads((ROOT / 'docs/examples/pal-concurrent-v0.1.json').read_text())

    def valid(self, kind, record):
        self.assertEqual(list(self.schemas[kind].iter_errors(record)), [])

    def invalid(self, kind, record):
        self.assertTrue(list(self.schemas[kind].iter_errors(record)))

    def test_only_identity_and_name_are_required(self):
        self.assertEqual(set(self.schemas['profile'].schema['required']), {'pal_id', 'pal_name'})
        self.valid('profile', self.minimum)
        for field in self.minimum:
            item = dict(self.minimum)
            del item[field]
            self.invalid('profile', item)

    def test_minimum_needs_no_thread_assignment_owner_provider_or_adoption_state(self):
        self.assertEqual(len(self.minimum), 2)
        self.valid('profile', dict(self.minimum, pal_profile={}))
        self.valid('profile', dict(self.minimum, pal_profile={'purpose': 'Help with useful work.'}))

    def test_blank_name_and_unqualified_identity_are_invalid(self):
        for key, value in [('pal_name', ''), ('pal_name', '  '), ('pal_id', 'Rowan'), ('pal_id', 'urn:bad identity')]:
            self.invalid('profile', dict(self.minimum, **{key: value}))

    def test_rename_and_broader_expertise_do_not_change_identity(self):
        item = deepcopy(self.example['pal'])
        item['pal_name'] = 'Rory'
        item['pal_profile']['primary_roles'].append('Software prototyping')
        item['pal_profile']['preferred_interaction']['default_mode'] = 'new contextual preference'
        self.valid('profile', item)
        self.assertEqual(item['pal_id'], self.minimum['pal_id'])

    def test_profile_is_not_an_authority_or_runtime_record(self):
        for field, value in [('permissions', ['*']), ('active_assignment_ref', 'example:assignment'),
                             ('agent_session_ids', ['session-17']), ('pal_thread_ids', [])]:
            self.invalid('profile', dict(self.minimum, **{field: value}))
        self.invalid('profile', dict(self.minimum, pal_profile={'intelligence_level': 'limited'}))
        self.valid('profile', dict(self.minimum, governance_refs=['example:existing-policy']))

    def test_reference_metadata_is_optional_but_exact_when_present(self):
        self.valid('profile', dict(self.minimum, record_type='pal.profile', schema_version='0.1'))
        for field, value in [('record_type', 'technical.agent'), ('schema_version', '2'), ('revision', 0)]:
            self.invalid('profile', dict(self.minimum, **{field: value}))
        self.invalid('profile', dict(self.minimum, provenance={'modified_at': 'today'}))

    def test_general_pointer_resolves_to_same_identity(self):
        p = self.example['pal']
        self.valid('profile', p)
        t = {t['thread_id']: t for t in self.example['threads']}[p['pal_default_thread_id']]
        self.assertEqual((t['pal_ref'], t['thread_name'], t['kind']), (p['pal_id'], 'General', 'general'))

    def test_thread_can_exist_without_runtime_or_app(self):
        t = self.example['threads'][0]
        self.valid('thread', t)
        self.assertNotIn('execution_refs', t)
        self.valid('thread', {k: t[k] for k in ('thread_id', 'pal_ref', 'thread_name')})

    def test_rename_archive_unpin_and_execution_change_keep_thread_identity(self):
        t = deepcopy(self.example['threads'][1])
        t.update(thread_name='Follow-up', lifecycle='archived', execution_refs=['example:replacement'])
        self.valid('thread', t)
        self.assertEqual(t['thread_id'], self.example['threads'][1]['thread_id'])

    def test_optional_adoption_claim_requires_its_evidence(self):
        t = dict(self.example['threads'][0], adoption_state='adopted')
        self.invalid('thread', t)
        t['provenance'] = {'created_at':'2026-12-08T00:00:00Z', 'modified_at':'2026-12-08T00:00:00Z',
            'modified_by_ref':'example:author', 'evidence_refs':['example:source'], 'adoption_decision_ref':'example:decision'}
        self.valid('thread', t)

    def test_multiple_scoped_assignments_with_one_pal_and_no_general_gateway(self):
        for t in self.example['threads']:
            self.valid('thread', t)
        assignments = self.example['assignments']
        self.assertEqual(len(assignments), 2)
        self.assertEqual({a['pal_ref'] for a in assignments}, {self.minimum['pal_id']})
        self.assertEqual({a['status'] for a in assignments}, {'active'})
        self.assertEqual(len({a['scope_ref'] for a in assignments}), 2)
        self.assertNotIn('assignment_refs', self.example['threads'][0])
        indexed = {a['assignment_id']: a for a in assignments}
        for w in self.example['work']:
            a = indexed[w['assignment_ref']]
            self.assertIn(w['work_id'], a['work_refs'])
            self.assertEqual(w['mandate_ref'], a['mandate_ref'])
            self.assertEqual(w['accountable_pal_ref'], a['pal_ref'])

    def test_representation_does_not_imply_delegation(self):
        reps = [e for e in self.example['executions'] if 'represents_pal_ref' in e]
        self.assertEqual(len(reps), 2)
        self.assertTrue(all('parent_execution_ref' not in e for e in reps))
        worker = self.example['executions'][2]
        self.assertIn('delegation_ref', worker)
        self.assertEqual(worker['parent_execution_ref'], reps[0]['execution_id'])
        scopes = [s for e in self.example['executions'] for s in e['write_scope_refs']]
        self.assertEqual(len(scopes), len(set(scopes)))

    def test_native_session_collision_is_disambiguated_by_namespace(self):
        a, b = self.example['executions'][:2]
        self.assertEqual(a['native_session_id'], b['native_session_id'])
        self.assertNotEqual(a['session_namespace_ref'], b['session_namespace_ref'])
        self.assertNotEqual(a['execution_id'], b['execution_id'])

    def test_unknown_fields_require_namespaced_extensions(self):
        self.invalid('profile', dict(self.minimum, pal_nmae='typo'))
        self.invalid('profile', dict(self.minimum, extensions={'unscoped': 'value'}))
        self.valid('profile', dict(self.minimum, extensions={'example:display': 'value'}))

    def fixture_metadata(self, relative):
        # Extract the deliberately simple example frontmatter; this is not a PAL loader.
        text = (ROOT / relative).read_text()
        self.assertTrue(text.startswith('---\n'))
        metadata = text.split('---\n', 2)[1]
        return {key: json.loads(value.strip()) for line in metadata.splitlines()
                if line.strip() for key, value in [line.split(':', 1)]}

    def test_reusable_blueprint_has_no_individual_identity(self):
        b = self.fixture_metadata('docs/examples/pal-blueprints/research-collaborator/PAL.md')
        self.assertEqual(b['definition_kind'], 'blueprint')
        self.assertNotIn('pal_id', b)
        self.assertNotIn('pal_name', b)
        self.invalid('profile', b)

    def test_two_individuals_share_blueprint_but_not_identity(self):
        a = self.fixture_metadata('docs/examples/pals/rowan/PAL.md')
        b = self.fixture_metadata('docs/examples/pals/rue/PAL.md')
        self.valid('profile', a)
        self.valid('profile', b)
        self.assertNotEqual(a['pal_id'], b['pal_id'])
        self.assertEqual(a['origin_blueprint_ref'], b['origin_blueprint_ref'])
        self.assertEqual(a['pal_id'], self.minimum['pal_id'])
        self.assertNotIn('agent_session_ids', b)
        self.assertNotIn('history_refs', b)

    def test_portable_definition_needs_no_owner_or_exclusive_ecosystem(self):
        a = dict(self.minimum, definition_ref='example:definition@4',
                 origin_blueprint_ref='example:blueprint@1',
                 relationship_refs=['example:personal', 'example:organization-a', 'example:organization-b'])
        self.valid('profile', a)
        self.assertNotIn('owner_ref', a)
        self.valid('profile', dict(a, owner_ref='example:legacy-record-owner'))
        self.invalid('profile', dict(a, ecosystem='independent'))
        self.invalid('profile', dict(a, pal_type='free_agent'))

    def test_same_pal_can_have_distinct_relationship_scoped_generals(self):
        a = deepcopy(self.example['threads'][0])
        a['relationship_ref'] = 'example:relationship-a'
        b = deepcopy(a)
        b.update(thread_id='example:general-b', relationship_ref='example:relationship-b')
        self.valid('thread', a)
        self.valid('thread', b)
        self.assertEqual((a['pal_ref'], a['thread_name']), (b['pal_ref'], b['thread_name']))
        self.assertNotEqual(a['thread_id'], b['thread_id'])
        self.assertNotEqual(a['relationship_ref'], b['relationship_ref'])

    def test_definition_update_preserves_identity_and_origin(self):
        a = self.fixture_metadata('docs/examples/pals/rowan/PAL.md')
        b = dict(a, revision=a['revision'] + 1, definition_ref='example:definition@5')
        self.valid('profile', b)
        self.assertEqual(a['pal_id'], b['pal_id'])
        self.assertEqual(a['origin_blueprint_ref'], b['origin_blueprint_ref'])


if __name__ == '__main__':
    unittest.main()
