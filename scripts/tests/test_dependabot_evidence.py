"""Regression cases for collecting authenticated observations without granting approval."""
import base64
import json
import unittest

from scripts.lib.dependabot_evidence import (
    PROJECT_GATES, EvidenceError, check_contexts, collect, counted_pages, required_contexts,
    review_evidence,
)

HEAD = "a" * 40
BASE = "b" * 40
REPO = "example/project"
PULL = {
    "number": 42,
    "head": {"sha": HEAD},
    "base": {"sha": BASE, "repo": {"full_name": REPO}, "ref": "main"},
    "user": {"login": "dependabot[bot]"},
    "state": "open",
    "draft": False,
    "mergeable": True,
    "mergeable_state": "clean",
    "updated_at": "2026-12-16T00:00:00Z",
    "changed_files": 0,
}


class DependabotEvidenceTests(unittest.TestCase):
    def test_incomplete_or_duplicate_check_pages(self):
        for pages in (
            [{"total_count": 2, "check_runs": [{"id": 1}]}],
            [{"total_count": 2, "check_runs": [{"id": 1}, {"id": 1}]}],
        ):
            with self.subTest(pages=pages), self.assertRaises(EvidenceError):
                counted_pages(pages, "check_runs")

    def test_incomplete_review_thread_pages(self):
        pages = [{"data": {"repository": {"pullRequest": {"reviewDecision": "REVIEW_REQUIRED", "reviewThreads": {
            "pageInfo": {"hasNextPage": True}, "nodes": [],
        }}}}}]
        with self.assertRaisesRegex(EvidenceError, "incomplete-pagination"):
            review_evidence(lambda *_: pages, REPO, 42)

    def test_branch_rules_and_classic_required_checks_both_apply(self):
        rules = [{
            "type": "required_status_checks",
            "parameters": {"required_status_checks": [{"context": "build", "integration_id": 8}]},
        }]
        classic = {"required_status_checks": {"checks": [], "contexts": ["test"]}}
        self.assertEqual(required_contexts(rules, classic), [("build", 8), ("test", None)])

    def test_wrong_app_stale_head_and_ambiguous_attempts_do_not_pass(self):
        check = {"name": "build", "head_sha": HEAD, "app": {"id": 8},
                 "status": "completed", "conclusion": "success"}
        self.assertEqual(check_contexts([("build", 8)], [check], [], HEAD)[0]["state"], "pass")
        for runs in (
            [check | {"app": {"id": 9}}], [check | {"head_sha": BASE}],
            [check, check], [], [check | {"conclusion": "neutral"}],
        ):
            with self.subTest(runs=runs):
                self.assertEqual(check_contexts([("build", 8)], runs, [], HEAD)[0]["state"], "open")

    def test_live_failures_and_changed_head_remain_visible(self):
        reads = 0

        def response(*args):
            nonlocal reads
            endpoint = args[-1]
            if endpoint.endswith("/pulls/42"):
                reads += 1
                return PULL if reads == 1 else PULL | {"head": {"sha": BASE}}
            if endpoint.endswith("/protection") or "/contents/" in endpoint:
                raise EvidenceError("http-403")
            if endpoint.endswith("/check-runs?filter=all&per_page=100"):
                return [{"total_count": 0, "check_runs": []}]
            if "/actions/runs" in endpoint:
                return [{"total_count": 0, "workflow_runs": []}]
            if args[0] == "graphql":
                return [{"data": {"repository": {"pullRequest": {"reviewDecision": "REVIEW_REQUIRED", "reviewThreads": {
                    "pageInfo": {"hasNextPage": False},
                    "nodes": [{"id": "T1", "isResolved": False}],
                }}}}}]
            if endpoint == f"repos/{REPO}":
                return {"permissions": {"push": False}}
            return [[]]

        result = collect(REPO, 42, response)
        self.assertEqual(result["decision"], "BLOCK")
        for blocker in (
            "protection:http-403", "review:no-current-approval", "reviewThreads:unresolved",
            "identity:changed-during-collection", "absdd:project-evidence-not-verified",
        ):
            self.assertIn(blocker, result["blockers"])
        self.assertNotIn("requiredChecks", result["observations"])

    def test_candidate_requires_authenticated_base_policy_and_exact_receipt(self):
        app = {"id": 8, "slug": "example-evidence-app"}
        check = {"id": 9, "name": "project-evidence", "head_sha": HEAD, "app": app,
                 "status": "completed", "conclusion": "success", "details_url": "https://example.test",
                 "completed_at": "2026-12-16T00:00:00Z", "check_suite": {"id": 99}}
        policy = {"schemaVersion": 1, "issuer": app, "context": check["name"]}
        receipt = {
            "schemaVersion": 1, "repository": REPO, "pr": 42, "headSha": HEAD, "baseSha": BASE,
            "updates": [{"ecosystem": "nuget", "dependency": "Library", "from": "1.2.3",
                         "to": "1.2.4", "scope": "test", "risk": "low", "securityRelevant": False}],
            "gates": {gate: {"status": "pass", "reason": "fixture",
                             "source": "https://example.test/payload", "sha256": "c" * 64}
                      for gate in PROJECT_GATES},
        }

        issuer_configured = True

        def answer(*args):
            endpoint = args[-1]
            if endpoint.endswith("/pulls/42"):
                return PULL
            if endpoint.endswith("/protection"):
                return {"url": "https://api.github.com/protection"}
            if endpoint.endswith("/check-runs?filter=all&per_page=100"):
                return [{"total_count": 1, "check_runs": [check]}]
            if "/git/commits/" in endpoint:
                return {"tree": {"sha": "d" * 40}}
            if "/git/trees/" in endpoint:
                return {"truncated": False, "tree": []}
            if endpoint.endswith("/check-runs/9"):
                return check | {"output": {"summary": json.dumps(receipt)}}
            if "/contents/" in endpoint:
                self.assertTrue(endpoint.endswith(f"?ref={BASE}"))
                if not issuer_configured:
                    raise EvidenceError("http-404")
                return {"path": ".github/dependabot-evidence.json", "type": "file", "encoding": "base64",
                        "content": base64.b64encode(json.dumps(policy).encode()).decode()}
            if "/actions/runs" in endpoint:
                return [{"total_count": 0, "workflow_runs": []}]
            if args[0] == "graphql":
                return [{"data": {"repository": {"pullRequest": {
                    "reviewDecision": "APPROVED",
                    "reviewThreads": {"pageInfo": {"hasNextPage": False}, "nodes": []},
                }}}}]
            reviewer = {"id": 12, "state": "APPROVED", "commit_id": HEAD, "submitted_at": None,
                        "user": {"login": "maintainer"}, "author_association": "OWNER"}
            if endpoint.endswith("/reviews?per_page=100"):
                return [[reviewer]]
            if endpoint.endswith("/reviews/12"):
                return reviewer | {"body": '<!-- dependabot-project-evidence:v1 -->\n' + json.dumps(receipt)}
            if endpoint == f"repos/{REPO}":
                return {"permissions": {"push": True}}
            return [[]]

        self.assertEqual(collect(REPO, 42, answer)["decision"], "CANDIDATE")
        receipt["baseSha"] = HEAD
        stale = collect(REPO, 42, answer)
        self.assertEqual(stale["decision"], "BLOCK")
        self.assertIn("projectEvidence:project-evidence-identity-mismatch", stale["blockers"])
        receipt["baseSha"] = BASE
        app["slug"] = "github-actions"
        invalid_issuer = collect(REPO, 42, answer)
        self.assertIn("projectEvidence:invalid-project-policy", invalid_issuer["blockers"])
        issuer_configured = False
        self.assertEqual(collect(REPO, 42, answer)["decision"], "CANDIDATE")

    def test_rejects_malformed_repository_path_before_contacting_provider(self):
        for repository in ("example/project/pulls", "missing-owner-separator", "example/..", "example/ä", "example/-/-"):
            with self.subTest(repository=repository), self.assertRaises(ValueError):
                collect(repository, 42, lambda *_: self.fail("unexpected provider call"))
