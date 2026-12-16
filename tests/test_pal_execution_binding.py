"""PAL execution binding example: identity comes from bindings, receipts match deliveries,
openings identify correctly, and own-work snapshots respect single writers.
Fixture consistency only, not runtime conformance."""
import json
from pathlib import Path
import re
import unittest

from public_document_privacy import assert_public_profile

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / 'docs/examples/pal-execution-binding-v0.1.json'
HERDR = ROOT / 'docs/examples/herdr'


class PalExecutionBindingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(EXAMPLE.read_text())
        cls.pal = cls.data['pal']
        cls.threads = {t['thread_id']: t for t in cls.data['threads']}
        cls.executions = {e['execution_id']: e for e in cls.data['executions']}

    def bound(self):
        return [e for e in self.executions.values() if e['represents_pal_ref']]

    def test_bound_executions_reference_the_pal_and_its_threads(self):
        for e in self.bound():
            self.assertEqual(e['represents_pal_ref'], self.pal['pal_id'])
            self.assertEqual(self.threads[e['thread_ref']]['pal_ref'], self.pal['pal_id'])

    def test_receipt_matches_exact_delivered_revision_and_hash(self):
        for e in self.bound():
            d, r = e['definition_delivery'], e['receipt']
            self.assertEqual((r['received_revision'], r['received_sha256']), (d['revision'], d['definition_sha256']))
            self.assertEqual(d['definition_sha256'], self.pal['definition_sha256'])
            self.assertRegex(d['definition_sha256'], r'^[0-9a-f]{64}$')

    def test_opening_identification_names_pal_and_short_hash(self):
        short = self.pal['definition_sha256'][:7]
        for e in self.bound():
            text = e['opening_identification']
            self.assertIn(self.pal['pal_name'], text)
            self.assertIn(f"rev {self.pal['revision']} ({short})", text)
        header = self.executions['example:execution-interview']['opening_identification']
        thread = self.threads[self.executions['example:execution-interview']['thread_ref']]['thread_name']
        self.assertTrue(header.startswith(f"{self.pal['pal_name']} › {thread} · "))

    def test_label_without_binding_does_not_establish_identity(self):
        e = self.executions['example:execution-unbound']
        self.assertIsNone(e['represents_pal_ref'])
        self.assertIsNone(e['definition_delivery'])
        self.assertEqual(e['presentation_bindings'][0]['label'], self.pal['pal_name'])
        self.assertIn('technical agent only', e['opening_identification'])

    def test_own_work_has_one_writer_and_excludes_own_thread(self):
        for e in self.bound():
            for item in e['own_work_snapshot']:
                self.assertNotEqual(item['thread_ref'], e['thread_ref'])
                writer = self.executions[item['writer_execution_ref']]
                self.assertEqual(writer['thread_ref'], item['thread_ref'])
                self.assertEqual(writer['represents_pal_ref'], e['represents_pal_ref'])
        scopes = [s for e in self.bound() for s in e['write_scope_refs']]
        self.assertEqual(len(scopes), len(set(scopes)))

    def test_helpers_act_on_behalf_and_are_not_pals(self):
        for h in self.data['helpers']:
            self.assertFalse(h['is_pal'])
            self.assertEqual(h['on_behalf_of_pal_ref'], self.executions[h['started_by_execution_ref']]['represents_pal_ref'])

    def test_presentation_bindings_are_namespaced(self):
        for e in self.executions.values():
            for b in e['presentation_bindings']:
                self.assertTrue(b['namespace_ref'].startswith('example:'))
                self.assertRegex(b['pane'], r'^w\d+:p\d+$')

    def test_public_documents_stay_deployment_neutral(self):
        texts = [EXAMPLE.read_text(), (ROOT / 'docs/pal-v0.1.md').read_text()]
        texts += [p.read_text() for p in sorted(HERDR.iterdir()) if p.is_file()]
        for text in texts:
            assert_public_profile(self, text)


if __name__ == '__main__':
    unittest.main()
