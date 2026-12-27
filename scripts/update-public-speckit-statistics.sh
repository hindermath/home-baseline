#!/usr/bin/env bash
# Public Spec Kit statistics; canonical implementation uses PowerShell 7.
set -euo pipefail
script_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
args=(-NoProfile -File "$script_dir/update-public-speckit-statistics.ps1")
while [ "$#" -gt 0 ]; do
  case "$1" in
    --action) args+=(-Action "${2:?--action requires Collect, CollectField, Validate or Render}"); shift ;;
    --field-reports) args+=(-FieldReports "${2:?--field-reports requires a directory}"); shift ;;
    --repo) args+=(-Repo "${2:?--repo requires a path}"); shift ;;
    --table-format) args+=(-TableFormat "${2:?--table-format requires Markdown or AccessibleHtml}"); shift ;;
    --check-only) args+=(-CheckOnly) ;;
    --dry-run) args+=(-WhatIf) ;;
    --help|-h)
      printf '%s\n' 'Usage / Verwendung: update-public-speckit-statistics.sh [--action Collect|CollectField|Validate|Render] [--field-reports PATH] [--repo PATH] [--table-format AccessibleHtml|Markdown] [--check-only|--dry-run]' 'Collect reads public GitHub via gh; CollectField reads reviewed local reports. Validate/Render replay offline. Exit: 0 success, 1 drift, 2 error.'
      exit 0 ;;
    *) printf 'Unknown argument / Unbekanntes Argument: %s\n' "$1" >&2; exit 2 ;;
  esac
  shift
done
exec pwsh "${args[@]}"
