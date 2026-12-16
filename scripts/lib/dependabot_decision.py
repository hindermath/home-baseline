"""Read-only prototype for issue 416; evidence collection is a separate trust boundary.

No network, writes, credentials, approvals or merge operations. Callers must
supply independently verified current repository/PR/head/base and gate evidence.
A candidate is never an authorization to merge.
"""
import re

GATES = (
    "identity", "statistics", "checks", "rulesets", "branchProtection",
    "review", "threads", "conflicts", "permission", "mergeQueue",
    "actionPins", "contractTests", "gsdb", "absdd", "riskReview",
)
SHA = re.compile(r"[0-9a-f]{40}")


def evaluate(evidence, current):
    """Return a deterministic dry-run decision and ordered reasons."""
    if not isinstance(evidence, dict) or not isinstance(current, dict):
        return {"decision": "BLOCK", "reasons": ["invalid-input"]}
    reasons = []
    for field in ("repository", "pr", "headSha", "baseSha"):
        value = evidence.get(field)
        valid = (
            isinstance(value, str) and bool(SHA.fullmatch(value))
            if field.endswith("Sha") else
            type(value) is int and value > 0 if field == "pr" else
            isinstance(value, str) and bool(re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", value))
        )
        if not valid or value != current.get(field):
            reasons.append("identity:" + field)
    gates = evidence.get("gates")
    if not isinstance(gates, dict):
        gates = {}
    for gate in GATES:
        if gates.get(gate) != "pass":
            reasons.append("gate:" + gate)
    updates = evidence.get("updates")
    if not isinstance(updates, list) or not updates:
        reasons.append("updates:missing")
        updates = []
    escalation = False
    for index, update in enumerate(updates):
        if not isinstance(update, dict):
            reasons.append(f"updates:{index}:invalid")
            continue
        if not all(isinstance(update.get(k), str) and update[k].strip()
                   for k in ("ecosystem", "dependency", "from", "to", "scope")):
            reasons.append(f"updates:{index}:incomplete")
        risk = update.get("risk")
        if risk not in ("low", "review", "high"):
            reasons.append(f"updates:{index}:unknown-risk")
        if risk != "low" or update.get("securityRelevant") is not False:
            escalation = True
        if update.get("ecosystem") not in ("nuget", "npm"):
            escalation = True
        old, new = update.get("from"), update.get("to")
        versions = [re.fullmatch(r"(\d+)\.(\d+)\.(\d+)", v)
                    if isinstance(v, str) else None for v in (old, new)]
        if not all(versions):
            escalation = True
        else:
            previous, proposed = (tuple(map(int, match.groups())) for match in versions)
            if proposed <= previous or previous[:2] != proposed[:2]:
                escalation = True
    if reasons:
        return {"decision": "BLOCK", "reasons": reasons}
    if escalation:
        return {"decision": "ESCALATE", "reasons": ["risk:requires-human-review"]}
    return {"decision": "CANDIDATE", "reasons": ["dry-run-only:no-merge-authority"]}

def inspect_check_snapshot(snapshot, current):
    """Check structural completeness only; never grant a required-check pass.

    A provider response is untrusted until collected by an authorized reader.
    This conservative offline prototype deliberately blocks neutral, skipped,
    cancelled, incomplete and duplicate observations pending adjudication.
    """
    if not isinstance(snapshot, dict) or not isinstance(current, dict):
        return {"decision": "BLOCK", "reasons": ["invalid-input"]}
    reasons = []
    for field in ("repository", "pr", "headSha", "baseSha"):
        value = snapshot.get(field)
        valid = (
            isinstance(value, str) and bool(SHA.fullmatch(value))
            if field.endswith("Sha") else
            type(value) is int and value > 0 if field == "pr" else
            isinstance(value, str) and bool(re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", value))
        )
        if not valid or value != current.get(field):
            reasons.append("identity:" + field)
    checks = snapshot.get("checks")
    count = snapshot.get("totalCount")
    if not isinstance(checks, list) or not checks:
        reasons.append("checks:missing")
        checks = []
    if type(count) is not int or count < 1 or count != len(checks):
        reasons.append("checks:incomplete")
    seen = set()
    for i, check in enumerate(checks):
        if not isinstance(check, dict):
            reasons.append(f"check:{i}:invalid")
            continue
        check_id = check.get("id")
        if type(check_id) is not int or check_id < 1 or check_id in seen:
            reasons.append(f"check:{i}:invalid-or-duplicate-id")
        else:
            seen.add(check_id)
        if check.get("headSha") != snapshot.get("headSha"):
            reasons.append(f"check:{i}:stale-head")
        if not (
            isinstance(check.get("name"), str) and check["name"].strip()
            and type(check.get("appId")) is int and check["appId"] > 0
            and isinstance(check.get("detailsUrl"), str)
            and check["detailsUrl"].startswith("https://")
            and isinstance(check.get("completedAt"), str)
            and check["completedAt"].strip()
        ):
            reasons.append(f"check:{i}:missing-provenance")
        if check.get("status") != "completed" or check.get("conclusion") != "success":
            reasons.append(f"check:{i}:not-success")
    if reasons:
        return {"decision": "BLOCK", "reasons": reasons}
    return {
        "decision": "OBSERVED_ONLY",
        "reasons": ["required-contexts-applicability-and-authority-not-established"],
    }
