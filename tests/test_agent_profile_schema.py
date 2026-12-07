"""Reference-format validation only; these tests do not establish runtime authority.

Requires jsonschema with Draft 2020-12 and date-time format support.
The existing documentation suite remains usable without this optional dependency.
"""

from copy import deepcopy
import json
from pathlib import Path
import unittest

try:
    from jsonschema import Draft202012Validator, FormatChecker
except ImportError:
    Draft202012Validator = None


ROOT = Path(__file__).resolve().parents[1]


@unittest.skipIf(Draft202012Validator is None, "install jsonschema to validate the agent reference format")
class AgentProfileSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads((ROOT / "docs/schemas/persistent-agent-profile-v0.1.schema.json").read_text())
        Draft202012Validator.check_schema(cls.schema)
        checker = FormatChecker()
        if "date-time" not in checker.checkers:
            raise RuntimeError("Schema tests require date-time checking; install jsonschema[format].")
        cls.validator = Draft202012Validator(cls.schema, format_checker=checker)
        cls.minimal = json.loads((ROOT / "docs/examples/persistent-agent-minimal-v0.1.json").read_text())
        cls.populated = json.loads((ROOT / "docs/examples/persistent-agent-populated-v0.1.json").read_text())

    def assert_valid(self, record):
        self.assertEqual(list(self.validator.iter_errors(record)), [])

    def assert_invalid(self, record):
        self.assertTrue(list(self.validator.iter_errors(record)), "invalid reference record was accepted")

    def test_shipped_examples_and_unnamed_background_identity(self):
        self.assert_valid(self.minimal)
        self.assert_valid(self.populated)
        background = deepcopy(self.populated)
        del background["presentation"]
        self.assert_valid(background)

    def test_candidate_cannot_enable_or_pause_operation(self):
        for state in ("enabled", "paused"):
            candidate = deepcopy(self.populated)
            candidate["adoption_state"] = "recognized"
            candidate["operation_state"] = state
            with self.subTest(state=state):
                self.assert_invalid(candidate)

    def test_adoption_requires_decision_provenance(self):
        for remove_group in (False, True):
            candidate = deepcopy(self.populated)
            if remove_group:
                del candidate["provenance"]
            else:
                del candidate["provenance"]["adoption_decision_ref"]
            with self.subTest(remove_group=remove_group):
                self.assert_invalid(candidate)

    def test_enabled_assignment_requires_accountability_and_scopes(self):
        candidate = deepcopy(self.populated)
        del candidate["accountability"]
        self.assert_invalid(candidate)
        for field in ("accountable_party_ref", "mandate_ref", "scope_ref", "members", "coordination_ref"):
            candidate = deepcopy(self.populated)
            del candidate["accountability"][field]
            with self.subTest(field=field):
                self.assert_invalid(candidate)
        candidate = deepcopy(self.populated)
        del candidate["accountability"]["members"][0]["scope_ref"]
        self.assert_invalid(candidate)

    def test_single_runtime_assignment_and_team_are_distinguishable(self):
        candidate = deepcopy(self.populated)
        candidate["accountability"]["composition"] = "single_runtime"
        self.assert_invalid(candidate)
        candidate["accountability"]["members"] = candidate["accountability"]["members"][:1]
        del candidate["accountability"]["coordination_ref"]
        # Bindings may also reference historical executions, not only current members.
        self.assert_valid(candidate)

    def test_operation_configuration_does_not_falsify_observations(self):
        for configuration, observation in (("enabled", "stopped"), ("paused", "running")):
            candidate = deepcopy(self.populated)
            candidate["operation_state"] = configuration
            candidate["runtime_observation"]["state"] = observation
            with self.subTest(configuration=configuration):
                self.assert_valid(candidate)

    def test_retirement_preserves_observed_running_discrepancy(self):
        candidate = deepcopy(self.populated)
        candidate["adoption_state"] = "retired"
        candidate["operation_state"] = "disabled"
        self.assert_invalid(candidate)
        candidate["provenance"]["retirement_decision_ref"] = "example:retirement-decision"
        self.assert_valid(candidate)
        candidate["operation_state"] = "enabled"
        self.assert_invalid(candidate)

    def test_voice_and_multiple_roles_do_not_require_runtime_or_name(self):
        candidate = deepcopy(self.minimal)
        candidate["interaction_modes"] = ["advisory"]
        candidate["interfaces"] = ["text", "voice"]
        candidate["responsibility"] = {"role_refs": ["example:research", "example:brand"]}
        self.assert_valid(candidate)

    def test_accepted_name_requires_attributable_decision(self):
        candidate = deepcopy(self.populated)
        del candidate["presentation"]["name_decision_ref"]
        self.assert_invalid(candidate)
        candidate["presentation"]["name_state"] = "proposed"
        self.assert_valid(candidate)

    def test_association_requires_original_provenance_and_decision_when_settled(self):
        candidate = deepcopy(self.populated)
        del candidate["work_associations"][0]["original_execution_ref"]
        self.assert_invalid(candidate)
        for state in ("accepted", "rejected", "revoked"):
            candidate = deepcopy(self.populated)
            association = candidate["work_associations"][0]
            association["state"] = state
            with self.subTest(state=state):
                self.assert_invalid(candidate)
                association["decision_ref"] = "example:association-decision"
                self.assert_valid(candidate)
        candidate["work_associations"][0]["relation"] = "original_executor"
        self.assert_invalid(candidate)

    def test_observations_need_time_and_evidence_but_unknown_model_can_be_omitted(self):
        for field in ("observed_at", "evidence_ref"):
            candidate = deepcopy(self.populated)
            del candidate["execution_bindings"][0]["observation"][field]
            with self.subTest(field=field):
                self.assert_invalid(candidate)
        candidate = deepcopy(self.populated)
        del candidate["execution_bindings"][0]["model"]
        del candidate["execution_bindings"][0]["session_id"]
        self.assert_valid(candidate)
        candidate["runtime_observation"]["observed_at"] = "yesterday"
        self.assert_invalid(candidate)

    def test_extensions_are_namespaced_and_typos_do_not_silently_pass(self):
        for key in ("adoption_stat", "profile"):
            candidate = deepcopy(self.minimal)
            candidate[key] = "adopted"
            with self.subTest(key=key):
                self.assert_invalid(candidate)
        candidate = deepcopy(self.minimal)
        candidate["extensions"] = {"example:routing": {"preferred": True}}
        self.assert_valid(candidate)
        candidate["extensions"] = {"routing": True}
        self.assert_invalid(candidate)

    def test_empty_identity_unknown_state_and_unbounded_fixed_term_are_rejected(self):
        for field, value in (("agent_id", " "), ("operation_state", "active"), ("lifespan", "fixed_term")):
            candidate = deepcopy(self.minimal)
            candidate[field] = value
            with self.subTest(field=field):
                self.assert_invalid(candidate)
        candidate["planned_end_at"] = "2027-01-01T00:00:00Z"
        self.assert_valid(candidate)


if __name__ == "__main__":
    unittest.main()
