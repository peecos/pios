"""Validate the optional conversation format, not live adapter behavior."""
from copy import deepcopy
import json
from pathlib import Path
import unittest

try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:
    Draft202012Validator = None

ROOT = Path(__file__).resolve().parents[1]


@unittest.skipIf(Draft202012Validator is None, 'install jsonschema to validate the thread reference format')
class AgentThreadSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads((ROOT / 'docs/schemas/agent-thread-v0.1.schema.json').read_text())
        Draft202012Validator.check_schema(cls.schema)
        checker = FormatChecker()
        if 'date-time' not in checker.checkers:
            raise RuntimeError('Date-time checking is required; install jsonschema[format].')
        cls.validator = Draft202012Validator(cls.schema, format_checker=checker)
        cls.examples = json.loads((ROOT / 'docs/examples/agent-threads-v0.1.json').read_text())
        cls.general, cls.other_general, cls.focused, cls.shared = cls.examples['threads']

    def valid(self, record):
        self.assertEqual(list(self.validator.iter_errors(record)), [])

    def invalid(self, record):
        self.assertTrue(list(self.validator.iter_errors(record)))

    def test_examples_and_default_links_resolve_without_using_titles(self):
        threads = {t['thread_id']: t for t in self.examples['threads']}
        self.assertEqual(len(threads), len(self.examples['threads']))
        defaults = set()
        for t in threads.values():
            self.valid(t)
        for p in self.examples['profile_links']:
            key = (p['owner_ref'], p['agent_id'])
            self.assertNotIn(key, defaults)
            defaults.add(key)
            t = threads[p['default_thread_ref']]
            self.assertEqual((t['owner_ref'], t['agent_ref']), key)
            self.assertEqual((t['kind'], t['title']), ('general', 'General'))
        self.assertNotEqual(self.general['thread_id'], self.other_general['thread_id'])

    def test_thread_can_exist_without_work_execution_or_app(self):
        self.valid(self.general)
        for field in ('work_refs', 'execution_refs', 'surface_bindings'):
            self.assertNotIn(field, self.general)

    def test_profile_accepts_default_reference_without_changing_existing_records(self):
        schema = json.loads((ROOT / 'docs/schemas/persistent-agent-profile-v0.1.schema.json').read_text())
        validator = Draft202012Validator(schema, format_checker=FormatChecker())
        profile = json.loads((ROOT / 'docs/examples/persistent-agent-minimal-v0.1.json').read_text())
        self.assertEqual(list(validator.iter_errors(profile)), [])
        profile['default_thread_ref'] = self.general['thread_id']
        self.assertEqual(list(validator.iter_errors(profile)), [])
        profile['default_thread_ref'] = 'General'
        self.assertTrue(list(validator.iter_errors(profile)))

    def test_unqualified_title_or_native_tab_is_not_canonical_identity(self):
        for value in ('General', 'w1', ' ', 'example:bad identity'):
            t = deepcopy(self.general)
            t['thread_id'] = value
            with self.subTest(value=value):
                self.invalid(t)
        # Qualified spelling alone cannot prove authority: registry checks are separate.

    def test_adoption_needs_evidence_and_does_not_mean_binding_verified(self):
        t = deepcopy(self.focused)
        t['adoption_state'] = 'adopted'
        self.invalid(t)
        t['provenance']['adoption_decision_ref'] = 'example:adoption-decision'
        self.valid(t)
        self.assertEqual(t['surface_bindings'][0]['mapping_state'], 'proposed')

    def test_native_binding_needs_namespace_time_and_evidence(self):
        for key in ('namespace_ref', 'observed_at', 'evidence_refs'):
            t = deepcopy(self.focused)
            del t['surface_bindings'][0][key]
            with self.subTest(key=key):
                self.invalid(t)
        t = deepcopy(self.focused)
        t['surface_bindings'][0]['observed_at'] = 'today'
        self.invalid(t)
        t['surface_bindings'][0]['observed_at'] = '2026-12-08T00:00:00Z'
        t['surface_bindings'][0]['native_ids'] = {}
        self.invalid(t)

    def test_rename_unpin_archive_and_runtime_change_preserve_identity(self):
        t = deepcopy(self.focused)
        t.update(title='Workshop follow-up', lifecycle='archived', revision=2)
        t['view_states'][0].update(pin_state='unpinned', revision=2)
        t['execution_refs'].append('example:replacement-execution')
        t['surface_bindings'][0]['mapping_state'] = 'retired'
        self.valid(t)
        self.assertEqual(t['thread_id'], self.focused['thread_id'])
        self.assertEqual(t['work_refs'], self.focused['work_refs'])

    def test_state_axes_do_not_accept_task_or_process_commands(self):
        for field, value in [('kind', 'voice'), ('lifecycle', 'completed'), ('adoption_state', 'running')]:
            t = deepcopy(self.general)
            t[field] = value
            with self.subTest(field=field):
                self.invalid(t)
        t = deepcopy(self.focused)
        t['view_states'][0]['pin_state'] = 'cancelled'
        self.invalid(t)

    def test_work_can_span_threads_and_thread_can_span_work_and_surfaces(self):
        self.assertGreater(len(self.focused['work_refs']), 1)
        self.assertTrue(set(self.focused['work_refs']) & set(self.shared['work_refs']))
        self.assertGreater(len(self.focused['surface_bindings']), 1)
        self.assertGreater(len(self.focused['execution_refs']), 1)
        self.valid(self.focused)
        self.valid(self.shared)

    def test_branch_keeps_original_and_source_reference(self):
        t = deepcopy(self.focused)
        t['thread_id'] = 'example:new-branch'
        t['related_threads'] = [{'relation': 'branched_from', 'thread_ref': self.focused['thread_id'],
                                 'evidence_ref': 'example:branch-decision'}]
        self.valid(t)
        self.assertNotEqual(t['thread_id'], t['related_threads'][0]['thread_ref'])

    def test_typos_empty_evidence_and_unscoped_extensions_fail(self):
        t = deepcopy(self.general)
        t['thred_id'] = t.pop('thread_id')
        self.invalid(t)
        t = deepcopy(self.general)
        t['provenance']['evidence_refs'] = []
        self.invalid(t)
        t = deepcopy(self.general)
        t['extensions'] = {'routing': True}
        self.invalid(t)
        t['extensions'] = {'example:routing': True}
        self.valid(t)


if __name__ == '__main__':
    unittest.main()
