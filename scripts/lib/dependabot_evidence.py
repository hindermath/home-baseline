"""Read-only GitHub evidence collection for the Dependabot dry run."""
import argparse
import base64
import hashlib
from datetime import datetime, timezone
import json
import re
from string import ascii_letters, digits
import subprocess
from urllib.parse import quote

from .dependabot_decision import GATES, SHA, evaluate

PROJECT_GATES = ("statistics", "actionPins", "contractTests", "gsdb", "absdd", "riskReview")
DIGEST = re.compile(r"[0-9a-f]{64}")
POLICY_PATH = ".github/dependabot-evidence.json"
REPOSITORY_CHARACTERS = frozenset(ascii_letters + digits + "_.-")
THREAD_QUERY = """
query($owner:String!, $name:String!, $number:Int!, $endCursor:String) {
  repository(owner:$owner, name:$name) {
    pullRequest(number:$number) {
      reviewDecision
      reviewThreads(first:100, after:$endCursor) {
        nodes { id isResolved }
        pageInfo { hasNextPage endCursor }
      }
    }
  }
}
"""


class EvidenceError(Exception):
    """Collection could not establish a required fact."""


def github_api(*args):
    """Use the existing GitHub CLI session and an explicit provider."""
    try:
        result = subprocess.run(
            ["gh", "api", "--hostname", "github.com", *args],
            capture_output=True, text=True, timeout=120, check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as error:
        raise EvidenceError("provider-unavailable") from error
    if result.returncode:
        # Keep the HTTP status, never the CLI diagnostic or credentials.
        status = re.search(r"HTTP (\d{3})", result.stderr)
        raise EvidenceError(f"http-{status[1]}" if status else "provider-failed")
    try:
        return json.loads(result.stdout)
    except ValueError as error:
        raise EvidenceError("invalid-json") from error


def unique_items(items, key):
    identifiers = [item[key] for item in items]
    if None in identifiers or len(set(identifiers)) != len(identifiers):
        raise EvidenceError("missing-or-duplicate-record")
    return items


def counted_pages(pages, field):
    """GitHub repeats the total on each page. Reject changing or short totals."""
    items = [item for page in pages for item in page[field]]
    if not pages or any(page["total_count"] != len(items) for page in pages):
        raise EvidenceError("incomplete-pagination")
    return unique_items(items, "id")


def identity(pull, repository, number):
    head = pull["head"]["sha"]
    base = pull["base"]["sha"]
    if (
        pull["number"] != number
        or pull["base"]["repo"]["full_name"].casefold() != repository.casefold()
        or not SHA.fullmatch(head)
        or not SHA.fullmatch(base)
    ):
        raise EvidenceError("unexpected-pr-identity")
    return {
        "headSha": head,
        "baseSha": base,
        "baseRef": pull["base"]["ref"],
        "author": pull["user"]["login"],
        "state": pull["state"],
        "draft": pull["draft"],
        "mergeable": pull["mergeable"],
        "mergeableState": pull["mergeable_state"],
        "updatedAt": pull["updated_at"],
        "changedFiles": pull["changed_files"],
    }


def branch_rules(api, repo, branch):
    pages = api("--paginate", "--slurp", f"{repo}/rules/branches/{branch}?per_page=100")
    if not pages or not all(isinstance(page, list) for page in pages):
        raise EvidenceError("incomplete-pagination")
    rules = [rule for page in pages for rule in page]
    if any(not isinstance(rule.get("type"), str) for rule in rules):
        raise EvidenceError("invalid-branch-rule")
    return rules


def branch_protection(api, repo, branch):
    protection = api(f"{repo}/branches/{branch}/protection")
    if not isinstance(protection, dict) or not protection.get("url"):
        raise EvidenceError("invalid-branch-protection")
    return protection


def required_contexts(rules, protection):
    contexts = set()
    for rule in rules:
        if rule["type"] != "required_status_checks":
            continue
        contexts.update(
            (item["context"], item.get("integration_id"))
            for item in rule["parameters"]["required_status_checks"]
        )
    classic = protection.get("required_status_checks")
    if classic:
        checks = classic.get("checks", [])
        contexts.update((item["context"], item["app_id"]) for item in checks)
        named = {item["context"] for item in checks}
        contexts.update((name, None) for name in classic["contexts"] if name not in named)
    return sorted(contexts, key=lambda context: (context[0], context[1] or 0))


def check_contexts(contexts, runs, statuses, head):
    results = []
    for name, app in contexts:
        matches = [run for run in runs if run["name"] == name]
        matching_status = [status for status in statuses if status["context"] == name]
        success = (
            len(matches) == 1
            and not matching_status
            and matches[0]["head_sha"] == head
            and (app in (None, -1) or matches[0]["app"]["id"] == app)
            and matches[0]["status"] == "completed"
            and matches[0]["conclusion"] == "success"
        )
        # Legacy statuses cannot establish the expected integration identity.
        results.append({"name": name, "appId": app, "state": "pass" if success else "open"})
    return results


def summarize_run(run):
    return {
        "id": run["id"],
        "name": run["name"],
        "head_sha": run["head_sha"],
        "status": run["status"],
        "conclusion": run["conclusion"],
        "app": {field: run["app"][field] for field in ("id", "slug")},
        "detailsUrl": run["details_url"],
        "completedAt": run["completed_at"],
        "checkSuiteId": run["check_suite"]["id"],
    }


def workflow_evidence(api, repo, head):
    pages = api("--paginate", "--slurp", f"{repo}/actions/runs?head_sha={head}&per_page=100")
    runs = counted_pages(pages, "workflow_runs")
    if any(run["head_sha"] != head for run in runs):
        raise EvidenceError("workflow-head-mismatch")
    evidence = []
    for run in runs:
        record = {field: run[field] for field in (
            "id", "path", "head_sha", "run_attempt", "event", "status", "conclusion", "html_url",
        )}
        pages = api("--paginate", "--slurp", f"{repo}/actions/runs/{run['id']}/artifacts?per_page=100")
        artifacts = counted_pages(pages, "artifacts")
        record["artifacts"] = [
            {field: artifact.get(field) for field in ("id", "name", "digest", "expired")}
            for artifact in artifacts
        ]
        evidence.append(record)
    return evidence


def review_evidence(api, repository, number):
    owner, name = repository.split("/")
    pages = api(
        "graphql", "--paginate", "--slurp", "-f", f"query={THREAD_QUERY}",
        "-f", f"owner={owner}", "-f", f"name={name}", "-F", f"number={number}",
    )
    pulls = [page["data"]["repository"]["pullRequest"] for page in pages]
    connections = [pull["reviewThreads"] for pull in pulls]
    if not connections or [p["pageInfo"]["hasNextPage"] for p in connections] != (
        [True] * (len(connections) - 1) + [False]
    ):
        raise EvidenceError("incomplete-pagination")
    decisions = {pull["reviewDecision"] for pull in pulls}
    if len(decisions) != 1:
        raise EvidenceError("review-decision-changed")
    return {
        "decision": decisions.pop(),
        "threads": unique_items([node for page in connections for node in page["nodes"]], "id"),
    }


def confirm_no_issuer_policy(api, repo, base):
    """Distinguish a missing policy from GitHub hiding an inaccessible file."""
    tree = api(f"{repo}/git/commits/{base}")["tree"]["sha"]
    root = api(f"{repo}/git/trees/{tree}")
    if root["truncated"] is not False:
        raise EvidenceError("incomplete-base-tree")
    github = [entry for entry in root["tree"] if entry["path"] == ".github"]
    if github:
        if len(github) != 1 or github[0]["type"] != "tree":
            raise EvidenceError("invalid-base-tree")
        directory = api(f"{repo}/git/trees/{github[0]['sha']}")
        if directory["truncated"] is not False:
            raise EvidenceError("incomplete-base-tree")
        if any(entry["path"] == "dependabot-evidence.json" for entry in directory["tree"]):
            raise EvidenceError("issuer-policy-unreadable")


def project_evidence(api, repo, repository, number, first, runs):
    """Trust only a dedicated integration designated by the current base tree."""
    base = first["baseSha"]
    head = first["headSha"]
    try:
        file = api(f"{repo}/contents/{POLICY_PATH}?ref={base}")
    except EvidenceError as error:
        if str(error) == "http-404":
            confirm_no_issuer_policy(api, repo, base)
            raise EvidenceError("no-issuer-policy-on-base") from error
        raise
    if file["path"] != POLICY_PATH or file["type"] != "file" or file["encoding"] != "base64":
        raise EvidenceError("invalid-project-policy")
    blob = base64.b64decode("".join(file["content"].split()), validate=True)
    policy = json.loads(blob)
    app = policy["issuer"]
    if (
        policy["schemaVersion"] != 1 or type(app["id"]) is not int or app["id"] < 1
        or not re.fullmatch(r"[a-z0-9][a-z0-9-]*", app["slug"])
        or app["slug"] == "github-actions"
        or not isinstance(policy["context"], str) or not policy["context"].strip()
    ):
        raise EvidenceError("invalid-project-policy")
    # A GitHub Actions context alone cannot identify a trusted workflow.
    matches = [
        run for run in runs
        if run["name"] == policy["context"] and run["app"] == app
    ]
    if len(matches) != 1:
        raise EvidenceError("missing-or-ambiguous-project-check")
    run = matches[0]
    if run["head_sha"] != head or run["status"] != "completed" or run["conclusion"] != "success":
        raise EvidenceError("project-check-not-successful")
    check = api(f"{repo}/check-runs/{run['id']}")
    if summarize_run(check) != run:
        raise EvidenceError("project-check-changed")
    receipt = json.loads(check["output"]["summary"])
    verify_receipt(receipt, repository, number, first)
    return {
        "policySha256": hashlib.sha256(blob).hexdigest(),
        "checkRunId": run["id"],
        "receipt": receipt,
    }


def verify_receipt(receipt, repository, number, first):
    expected = {"repository": repository, "pr": number,
                "headSha": first["headSha"], "baseSha": first["baseSha"]}
    if receipt["schemaVersion"] != 1 or any(receipt[field] != value for field, value in expected.items()):
        raise EvidenceError("project-evidence-identity-mismatch")
    for gate in PROJECT_GATES:
        proof = receipt["gates"][gate]
        if (
            proof["status"] not in ("pass", "notApplicable")
            or gate == "riskReview" and proof["status"] != "pass"
            or not isinstance(proof["reason"], str) or not proof["reason"].strip()
            or not isinstance(proof["source"], str) or not proof["source"].startswith("https://")
            or not DIGEST.fullmatch(proof["sha256"])
        ):
            raise EvidenceError(f"unverified-project-gate:{gate}")


def owner_receipt(api, pull, repository, number, first, reviews):
    """Reuse an existing, current owner approval carrying an explicit receipt."""
    latest = {}
    for review in sorted(reviews, key=lambda item: (item["submitted_at"] or "", item["id"])):
        if review["state"] in ("APPROVED", "CHANGES_REQUESTED", "DISMISSED"):
            latest[review["login"]] = review
    receipts = []
    for review in latest.values():
        if (
            review["state"] != "APPROVED" or review["commit_id"] != first["headSha"]
            or review["author_association"] != "OWNER"
        ):
            continue
        record = api(f"{pull}/reviews/{review['id']}")
        body = record.get("body") or ""
        if not body.startswith("<!-- dependabot-project-evidence:v1 -->\n"):
            continue
        if (
            any(record[field] != review[field] for field in ("id", "state", "commit_id", "author_association"))
            or record["user"]["login"] != review["login"]
        ):
            raise EvidenceError("owner-approval-changed")
        raw = body.split("\n", 1)[1].strip()
        receipt = json.loads(raw)
        verify_receipt(receipt, repository, number, first)
        receipts.append({
            "reviewId": review["id"],
            "receiptSha256": hashlib.sha256(raw.encode("utf-8")).hexdigest(),
            "receipt": receipt,
        })
    if len(receipts) != 1:
        raise EvidenceError("missing-or-ambiguous-owner-receipt")
    return receipts[0]


def collect(repository, number, api=github_api):
    owner, separator, name = repository.partition("/") if isinstance(repository, str) else ("", "", "")
    if (
        not separator or owner in ("", ".", "..") or name in ("", ".", "..")
        or not REPOSITORY_CHARACTERS.issuperset(owner) or not REPOSITORY_CHARACTERS.issuperset(name)
        or type(number) is not int or number < 1
    ):
        raise ValueError("expected OWNER/REPO and a positive PR number")
    evidence = {
        "schemaVersion": 1,
        "repository": repository,
        "pr": number,
        "observedAt": datetime.now(timezone.utc).isoformat(),
        "provider": "github.com",
        "decision": "BLOCK",
        "blockers": [],
        "observations": {},
    }
    observed = evidence["observations"]
    blockers = evidence["blockers"]
    repo = f"repos/{repository}"
    pull = f"{repo}/pulls/{number}"

    def read(label, operation):
        try:
            observed[label] = operation()
        except (EvidenceError, AttributeError, KeyError, TypeError, ValueError, IndexError) as error:
            reason = str(error) if isinstance(error, EvidenceError) else "invalid-provider-response"
            blockers.append(f"{label}:{reason}")
        return observed.get(label)

    def list_pages(endpoint, key):
        pages = api("--paginate", "--slurp", endpoint)
        if not pages:
            raise EvidenceError("incomplete-pagination")
        return unique_items([item for page in pages for item in page], key)

    first = read("identity", lambda: identity(api(pull), repository, number))
    if first is None:
        return evidence
    head = first["headSha"]
    branch = quote(first["baseRef"], safe="")
    rules = read("rules", lambda: branch_rules(api, repo, branch))
    protection = read("protection", lambda: branch_protection(api, repo, branch))
    runs = read("checkRuns", lambda: [
        summarize_run(run) for run in counted_pages(
            api("--paginate", "--slurp", f"{repo}/commits/{head}/check-runs?filter=all&per_page=100"),
            "check_runs",
        )
    ])
    statuses = read("commitStatuses", lambda: [
        {field: status[field] for field in ("id", "context", "state")}
        for status in list_pages(f"{repo}/commits/{head}/statuses?per_page=100", "id")
    ])
    if runs is not None and any(
        run["head_sha"] != head or run["status"] != "completed" or run["conclusion"] != "success"
        for run in runs
    ):
        blockers.append("checkRuns:unresolved-observations")
    if all(value is not None for value in (rules, protection, runs, statuses)):
        contexts = read("requiredChecks", lambda: check_contexts(
            required_contexts(rules, protection), runs, statuses, head,
        ))
        if contexts is not None and any(check["state"] != "pass" for check in contexts):
            blockers.append("requiredChecks:missing-ambiguous-or-unsuccessful")
    if rules is not None:
        observed["mergeQueueRequired"] = any(rule["type"] == "merge_queue" for rule in rules)
        if observed["mergeQueueRequired"]:
            blockers.append("mergeQueue:merge-group-evidence-required")
    permissions = read("viewerPermission", lambda: api(repo)["permissions"])
    if permissions is not None and permissions.get("push") is not True:
        blockers.append("permission:write-authority-not-established")
    reviews = read("reviews", lambda: [
        {field: review[field] for field in ("id", "state", "commit_id", "submitted_at", "author_association")}
        | {"login": review["user"]["login"]}
        for review in list_pages(f"{pull}/reviews?per_page=100", "id")
    ])
    if reviews is not None and not any(
        review["state"] == "APPROVED" and review["commit_id"] == head for review in reviews
    ):
        blockers.append("review:no-current-approval")
    review = read("effectiveReview", lambda: review_evidence(api, repository, number))
    if review is not None:
        if review["decision"] != "APPROVED":
            blockers.append("review:provider-approval-not-established")
        if any(thread["isResolved"] is not True for thread in review["threads"]):
            blockers.append("reviewThreads:unresolved")

    def get_files():
        files = list_pages(f"{pull}/files?per_page=100", "filename")
        if len(files) != first["changedFiles"]:
            raise EvidenceError("incomplete-file-list")
        return [
            {field: file.get(field) for field in ("filename", "previous_filename", "status", "sha")}
            for file in files
        ]

    read("changedFiles", get_files)
    read("workflowRuns", lambda: workflow_evidence(api, repo, head))
    def verified_project():
        try:
            return project_evidence(api, repo, repository, number, first, runs or [])
        except EvidenceError as error:
            if str(error) != "no-issuer-policy-on-base" or reviews is None:
                raise
            return owner_receipt(api, pull, repository, number, first, reviews)

    project = read("projectEvidence", verified_project)
    if first["state"] != "open" or first["draft"] or first["mergeable"] is not True:
        blockers.append("identity:not-an-open-mergeable-pr")
    if first["author"] != "dependabot[bot]":
        blockers.append("identity:not-dependabot")
    if first["mergeableState"] != "clean":
        blockers.append("merge:provider-state-not-clean")
    final = read("finalIdentity", lambda: identity(api(pull), repository, number))
    if first != final:
        blockers.append("identity:changed-during-collection")
    if project is None:
        blockers.extend(f"{gate}:project-evidence-not-verified" for gate in PROJECT_GATES)
    if not blockers:
        identity_fields = {
            "repository": repository, "pr": number, "headSha": head, "baseSha": first["baseSha"],
        }
        decision = evaluate({
            **identity_fields,
            "gates": dict.fromkeys(GATES, "pass"),
            "updates": project["receipt"].get("updates"),
        }, identity_fields)
        evidence["decision"] = decision["decision"]
        evidence["reasons"] = decision["reasons"]
    return evidence


def main():
    parser = argparse.ArgumentParser(description="Collect read-only Dependabot evidence / Dependabot-Belege nur lesen")
    parser.add_argument("repository", metavar="OWNER/REPO")
    parser.add_argument("pr", type=int, metavar="PR")
    args = parser.parse_args()
    try:
        report = collect(args.repository, args.pr)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if report["decision"] == "CANDIDATE" else 1


if __name__ == "__main__":
    raise SystemExit(main())
