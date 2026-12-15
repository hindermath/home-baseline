"""Prototype regression checks; run with python3 -m unittest discover -s scripts/tests -p test_dependabot_decision.py."""
import copy
import importlib.util
import pathlib
import unittest

module_path = pathlib.Path(__file__).resolve().parents[1] / "lib" / "dependabot_decision.py"
spec = importlib.util.spec_from_file_location("dependabot_decision", module_path)
decision = importlib.util.module_from_spec(spec)
spec.loader.exec_module(decision)


class DryRunTests(unittest.TestCase):
    def setUp(self):
        self.current = dict(repository="example/project", pr=1, headSha="a"*40, baseSha="b"*40)
        self.evidence = dict(self.current, gates=dict.fromkeys(decision.GATES, "pass"),
            updates=[dict(ecosystem="nuget", dependency="example", **{"from":"1.0.0","to":"1.0.1"},
                          scope="test-only", risk="low", securityRelevant=False)])

    def test_candidate_not_authority(self):
        self.assertEqual(decision.evaluate(self.evidence, self.current)["decision"], "CANDIDATE")

    def test_all_gates_fail_closed(self):
        for gate in decision.GATES:
            for status in ("fail", "unknown", "403", "cancelled", None):
                with self.subTest(gate=gate, status=status):
                    evidence = copy.deepcopy(self.evidence)
                    evidence["gates"][gate] = status
                    self.assertEqual(decision.evaluate(evidence, self.current)["decision"], "BLOCK")

    def test_missing_gate(self):
        del self.evidence["gates"]["statistics"]
        self.assertEqual(decision.evaluate(self.evidence, self.current)["decision"], "BLOCK")

    def test_stale_identity(self):
        for field in ("headSha", "baseSha", "repository", "pr"):
            with self.subTest(field=field):
                current = dict(self.current, **{field: None})
                self.assertEqual(decision.evaluate(self.evidence, current)["decision"], "BLOCK")

    def test_group_highest_risk(self):
        update = dict(self.evidence["updates"][0], risk="high")
        self.evidence["updates"].append(update)
        self.assertEqual(decision.evaluate(self.evidence, self.current)["decision"], "ESCALATE")

    def test_sensitive_ecosystems(self):
        for ecosystem in ("github-actions", "docker", "dotnet-sdk"):
            with self.subTest(ecosystem=ecosystem):
                self.evidence["updates"][0]["ecosystem"] = ecosystem
                self.assertEqual(decision.evaluate(self.evidence, self.current)["decision"], "ESCALATE")

    def test_major(self):
        self.evidence["updates"][0]["to"] = "2.0.0"
        self.assertEqual(decision.evaluate(self.evidence, self.current)["decision"], "ESCALATE")

    def test_minor_and_downgrade(self):
        for version in ("1.1.0", "0.9.9", "1.0.0"):
            with self.subTest(version=version):
                self.evidence["updates"][0]["to"] = version
                self.assertEqual(decision.evaluate(self.evidence, self.current)["decision"], "ESCALATE")

    def test_unknown_security(self):
        del self.evidence["updates"][0]["securityRelevant"]
        self.assertEqual(decision.evaluate(self.evidence, self.current)["decision"], "ESCALATE")

    def test_invalid_input(self):
        self.assertEqual(decision.evaluate(None, self.current)["decision"], "BLOCK")

    def test_empty_updates(self):
        self.evidence["updates"] = []
        self.assertEqual(decision.evaluate(self.evidence, self.current)["decision"], "BLOCK")

    def test_real_pilot(self):
        import json
        path = pathlib.Path(__file__).resolve().parents[2] / "docs" / "maintenance" / "dependabot-416-pilot.json"
        evidence = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(decision.evaluate(evidence, evidence)["decision"], "BLOCK")


if __name__ == "__main__":
    unittest.main()
