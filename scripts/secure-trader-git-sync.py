# Gerätevertrag für den Git-Abgleich auswählen / Select the device contract for Git synchronization.
"""Host only. No project paths, keys or contract overrides are accepted from the CLI."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts/lib"))
import maintenance_execution_context as context

PRIMARY = context.GIT_CONTRACT
DEVICE_DIR = "scripts/config/secure-trader-git-sync-devices"


def committed(relative):
    path = ROOT / relative
    if path.resolve() != path or not path.is_file():
        raise ValueError("Missing or linked device contract")
    raw = subprocess.check_output(["git", "-C", str(ROOT), "show", "refs/heads/main:" + relative], timeout=10)
    if path.read_bytes() != raw:
        raise ValueError("A committed main contract is required")
    return context.validate_contract(json.loads(raw))


def for_device(primary, digest):
    context.validate_contract(primary)
    if (primary.get("operationScope") != context.GIT_SCOPE
            or primary["approvalTrustState"] != context.OWNER_APPROVAL_TRUST_STATE_ACTIVE
            or not re.fullmatch("[0-9a-f]{64}", digest)):
        raise ValueError("Missing approved Git scope or invalid device binding")
    record = dict(primary, deviceBinding=digest)
    record["approvalBindingSha256"] = context.approval_binding_sha256(record)
    return context.validate_contract(record)


def select_contract(primary, digest):
    expected = for_device(primary, digest)
    if expected == primary:
        return PRIMARY
    relative = f"{DEVICE_DIR}/{digest}.json"
    if committed(relative) != expected:
        raise ValueError("Device contract differs from the shared approval")
    return relative


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--check-only", action="store_true", help="Nur prüfen / Verify only")
    mode.add_argument("--update", action="store_true", help="Prüfen und abgleichen / Verify and sync")
    mode.add_argument("--device-contract", action="store_true",
                      help="Nur Registrierungsentwurf ausgeben / Print registration draft only")
    args = parser.parse_args()
    home = Path.home()
    if ROOT != home / "home-baseline-source":
        raise ValueError("Use the Level 0 source checkout")
    primary = committed(PRIMARY)
    digest = context.device_digest(home)
    if args.device_contract:
        print(json.dumps(for_device(primary, digest), indent=2, sort_keys=True))
        return
    # The pinned host entry reads this relative path again from main and
    # enforces device, evidence, package, runtime and fleet checks itself.
    selected = select_contract(primary, digest)
    context.GIT_CONTRACT = selected
    try:
        result = context.sync_git_fleet(args.update)
    finally:
        context.GIT_CONTRACT = PRIMARY
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, TypeError, subprocess.SubprocessError) as error:
        sys.exit(f"GitSyncOnly BLOCKED: {error}")
