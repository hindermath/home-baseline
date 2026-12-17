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



class CheckSnapshotTests(unittest.TestCase):
    def setUp(self):
        self.current = dict(repository="example/project", pr=1, headSha="a"*40, baseSha="b"*40)
        self.snapshot = dict(self.current, totalCount=1, checks=[dict(
            id=10, name="CI", headSha="a"*40, appId=1,
            status="completed", conclusion="success",
            detailsUrl="https://example.invalid/check/10",
            completedAt="2026-12-15T10:00:00Z")])

    def decision(self):
        return decision.inspect_check_snapshot(self.snapshot, self.current)["decision"]

    def test_green_is_observation_only(self):
        self.assertEqual(self.decision(), "OBSERVED_ONLY")

    def test_non_success_is_blocked(self):
        for conclusion in ("neutral", "skipped", "cancelled", "failure", None):
            with self.subTest(conclusion=conclusion):
                self.snapshot["checks"][0]["conclusion"] = conclusion
                self.assertEqual(self.decision(), "BLOCK")

    def test_missing_page(self):
        self.snapshot["totalCount"] = 2
        self.assertEqual(self.decision(), "BLOCK")

    def test_duplicate_run(self):
        self.snapshot["checks"].append(dict(self.snapshot["checks"][0]))
        self.snapshot["totalCount"] = 2
        self.assertEqual(self.decision(), "BLOCK")

    def test_stale_head_and_base(self):
        for field in ("headSha", "baseSha"):
            with self.subTest(field=field):
                current = dict(self.current, **{field: "c"*40})
                self.assertEqual(decision.inspect_check_snapshot(self.snapshot, current)["decision"], "BLOCK")
        self.snapshot["checks"][0]["headSha"] = "c"*40
        self.assertEqual(self.decision(), "BLOCK")

    def test_missing_provenance(self):
        for field in ("name", "appId", "detailsUrl", "completedAt"):
            with self.subTest(field=field):
                snapshot = copy.deepcopy(self.snapshot)
                del snapshot["checks"][0][field]
                self.assertEqual(decision.inspect_check_snapshot(snapshot, self.current)["decision"], "BLOCK")

    def test_malformed_and_empty(self):
        self.assertEqual(decision.inspect_check_snapshot(None, self.current)["decision"], "BLOCK")
        self.snapshot["checks"] = []
        self.assertEqual(self.decision(), "BLOCK")

    def test_historical_observation_all_blocked(self):
        import json
        root = pathlib.Path(__file__).resolve().parents[2] / "docs" / "maintenance"
        report = json.loads((root / "dependabot-416-check-reconciliation.json").read_text(encoding="utf-8"))
        inventory = json.loads((root / "dependabot-416-inventory.json").read_text(encoding="utf-8"))
        identity = {(pr["repository"], pr["pr"]): pr for pr in inventory["prs"]}
        snapshots = report["snapshots"]
        self.assertEqual(len(snapshots), 16)
        self.assertEqual(sum(len(s["checks"]) for s in snapshots), 345)
        self.assertEqual({(s["repository"], s["pr"]) for s in snapshots}, set(identity))
        for snapshot in snapshots:
            current = identity[(snapshot["repository"], snapshot["pr"])]
            with self.subTest(repo=snapshot["repository"], pr=snapshot["pr"]):
                self.assertEqual(snapshot["totalCount"], len(snapshot["checks"]))
                self.assertEqual(decision.inspect_check_snapshot(snapshot, current)["decision"], "BLOCK")


if __name__ == "__main__":
    unittest.main()
