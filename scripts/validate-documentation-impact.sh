#!/usr/bin/env bash
# Validate Documentation Impact evidence through the portable PowerShell core.
set -euo pipefail

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
EVIDENCE=""
BASE=""
HEAD_SHA=""
INVENTORY=0

usage() {
  cat <<'USAGE'
Verwendung / Usage:
  bash scripts/validate-documentation-impact.sh --base SHA --head SHA [--inventory] [--evidence PATH]
  Git-Diff und Nachweis 1.2 prüfen / Check Git changes and evidence 1.2
  bash scripts/validate-documentation-impact.sh --evidence DATEI

Prueft den strukturellen Documentation-Impact-Vertrag.
Validates the structural Documentation Impact contract.
USAGE
}

while [ $# -gt 0 ]; do
  case "$1" in
    --base) BASE="${2:?missing base SHA}"; shift ;;
    --head) HEAD_SHA="${2:?missing head SHA}"; shift ;;
    --inventory) INVENTORY=1 ;;
    --evidence) EVIDENCE="${2:?--evidence requires a file}"; shift ;;
    -h|--help) usage; exit 0 ;;
    *) printf 'Unknown argument: %s\n' "$1" >&2; exit 2 ;;
  esac
  shift
done

if [[ -n "$BASE" || -n "$HEAD_SHA" || "$INVENTORY" == 1 ]]; then
  [[ "$BASE" =~ ^[0-9a-f]{40}$ && "$HEAD_SHA" =~ ^[0-9a-f]{40}$ ]] || { usage >&2; exit 2; }
  set -- --base "$BASE" --head "$HEAD_SHA"
  if [[ -n "$EVIDENCE" ]]; then set -- "$@" --evidence "$EVIDENCE"; fi
  if [[ "$INVENTORY" == 1 ]]; then set -- "$@" --inventory; fi
  exec python3 -B "$SCRIPT_DIR/lib/documentation_ci.py" "$@"
fi
[ -n "$EVIDENCE" ] || { usage >&2; exit 2; }
command -v pwsh >/dev/null 2>&1 || {
  printf '%s\n' 'PowerShell 7 (pwsh) is required.' >&2
  exit 2
}
exec pwsh -NoProfile -File "${SCRIPT_DIR}/validate-documentation-impact.ps1" \
  -Evidence "$EVIDENCE"
