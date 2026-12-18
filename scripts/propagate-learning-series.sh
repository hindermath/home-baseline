#!/usr/bin/env bash
# propagate-learning-series.sh
# Propagiert Lernreihen-Material aus Level-0 (~/home-baseline-source/docs/learning-units)
# in die zugehoerigen Level-1- und Level-2-Repos einer Lernreihe.
#
# Propagates learning-series material from Level-0 into the matching Level-1 and
# Level-2 repositories of a learning series.
#
# Kernprinzipien / Core principles:
#   - Registry-gesteuerte Repo-Erkennung ueber ~/.home-baseline/level2-repository-registry.json;
#     Filter per Serien-Praefix (Standard: SecureCaseTracker). Keine hartcodierten Repo-Pfade.
#   - Serien-gebundene Quell-Auswahl: nur Dateien der gewaehlten Serie werden kopiert;
#     andere Reihen (z. B. Secure InventoryHub) bleiben unberuehrt.
#   - Level-2 haelt Root-Intakes UND docs/learning-units/ synchron; Level-1 nur docs/learning-units/.
#   - Idempotent: Kopie ueberschreibt inhaltsgleich, nur echte Aenderungen erzeugen Git-Commits.
#   - Nicht destruktiv: es werden keine Zieldateien geloescht.
#   - Dry-Run: --dry-run zeigt alle geplanten Aenderungen ohne zu schreiben.
#
# Verwendung / Usage:
#   bash ~/scripts/propagate-learning-series.sh --dry-run
#   bash ~/scripts/propagate-learning-series.sh
#   bash ~/scripts/propagate-learning-series.sh --no-push
#   bash ~/scripts/propagate-learning-series.sh --shared-guides-only --dry-run
#   bash ~/scripts/propagate-learning-series.sh --series SecureCaseTracker --home-dir ~
#
# Sichere-Entwicklung-Kurzregeln (Bash): Variablen gequotet, `--` End-of-Options,
# kein `eval` auf nicht vertrauenswuerdigem Input, `set -euo pipefail`.

set -euo pipefail

# --- Konfiguration / Configuration --------------------------------------------

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
LEVEL0_DIR="$(cd -- "${SCRIPT_DIR}/.." && pwd -P)"
SRC_UNITS="${LEVEL0_DIR}/docs/learning-units"
. "${SCRIPT_DIR}/lib/secure-development-hardening.sh"

HOME_DIR="$(cd -- ~ && pwd)"
SERIES="SecureCaseTracker"        # Registry-/Verzeichnis-Token (ohne Bindestrich)
FILE_SERIES=""                    # Datei-Praefix (mit Bindestrich); leer => aus SERIES ableiten
REGISTRY="${HOME_DIR}/.home-baseline/level2-repository-registry.json"

PR_TARGET=""
DRY_RUN=0
NO_PUSH=0
VERBOSE=0
SHARED_GUIDES_ONLY=0
REPOS_CHANGED=0
REPOS_TOTAL=0
FILES_CHANGED=0
FILES_SKIPPED_NEWER=0
REPOS_SKIPPED=0
PUSH_FAILURES=0

# --- Parameter / Arguments ----------------------------------------------------

while [ $# -gt 0 ]; do
  case "${1:-}" in
    --pr-target) PR_TARGET="${2:?Fleet-ID erforderlich / required}"; shift ;;
    --dry-run)   DRY_RUN=1 ;;
    --no-push)   NO_PUSH=1 ;;
    --shared-guides-only) SHARED_GUIDES_ONLY=1 ;;
    --verbose|-v) VERBOSE=1 ;;
    --series)    SERIES="${2:?--series benoetigt einen Wert}"; shift ;;
    --file-prefix) FILE_SERIES="${2:?--file-prefix benoetigt einen Wert}"; shift ;;
    --home-dir)  HOME_DIR="$(cd -- "${2:?--home-dir benoetigt einen Wert}" && pwd)"; shift ;;
    --registry)  REGISTRY="${2:?--registry benoetigt einen Wert}"; shift ;;
    --help|-h)
      cat <<USAGE
Verwendung / Usage: $(basename -- "$0") [OPTIONEN]

  --pr-target ID   Ein Sandbox-Ziel, JSON-Inventar auf stdin / one sandbox target, JSON on stdin
  --dry-run        Vorschau ohne Schreiben / Preview without writing
  --no-push        Committen ohne Push / Commit without pushing
  --shared-guides-only
                   Nur die drei gemeinsamen Lernenden-Guides in Root und
                   docs/learning-units synchronisieren; keine Intakes,
                   Begleiter, Vorlagen, Datensaetze oder README-Aenderungen
                   / synchronize only the three shared learner guides in the
                   root and docs/learning-units; no intakes, companions,
                   templates, datasets, or README changes
  --series NAME    Serien-Praefix (Standard: SecureCaseTracker)
  --home-dir DIR   Basisverzeichnis fuer Repos (Standard: ~)
  --registry PFAD  Registry-Datei (Standard: ~/.home-baseline/level2-repository-registry.json)
  --verbose,-v     Ausfuehrliche Ausgabe / Verbose output

Quelle / Source: ${SRC_UNITS}
USAGE
      exit 0
      ;;
    --) shift; break ;;
    --*) echo "Fehler / Error: Unbekannte Option / Unknown option: $1" >&2; exit 2 ;;
    *)  echo "Fehler / Error: Unerwartetes Argument / Unexpected argument: $1" >&2; exit 2 ;;
  esac
  shift
done

# Datei-Praefix aus SERIES ableiten, falls nicht gesetzt (SecureX -> Secure-X).
# Repos heissen z. B. "SecureCaseTracker", die Dateien "Secure-CaseTracker".
if [ -z "$FILE_SERIES" ]; then
  case "$SERIES" in
    Secure-*) FILE_SERIES="$SERIES" ;;
    Secure?*) FILE_SERIES="Secure-${SERIES#Secure}" ;;
    *)        FILE_SERIES="$SERIES" ;;
  esac
fi

# --- Vorabpruefungen / Prerequisite checks ------------------------------------

if [ -L "$LEVEL0_DIR/docs" ] || [ -L "$SRC_UNITS" ]; then
  echo "Fehler / Error: kanonische Lernreihen-Quelle darf kein symbolischer Link sein / canonical learning-series source must not be a symbolic link" >&2
  exit 1
fi
if [ ! -d "$SRC_UNITS" ]; then
  echo "Fehler / Error: Quelle nicht gefunden / source not found: $SRC_UNITS" >&2
  exit 1
fi
if [ -z "$PR_TARGET" ] && [ ! -f "$REGISTRY" ]; then
  echo "Fehler / Error: Registry nicht gefunden / registry not found: $REGISTRY" >&2
  exit 1
fi
for tool in python3 git; do
  command -v "$tool" >/dev/null 2>&1 || { echo "Fehler / Error: $tool erforderlich / required." >&2; exit 1; }
done

# --- Ausgabe-Hilfen / Output helpers ------------------------------------------

info() { echo "→ $*"; }
ok()   { echo "✓ $*"; }
warn() { echo "⚠ $*"; }
plan() { if [ "$DRY_RUN" -eq 1 ]; then echo "  [DRY-RUN] $*"; else echo "  [OK] $*"; fi; }

assert_safe_source_file() {
  local rel="$1"
  sdh_assert_safe_managed_source "$SRC_UNITS" "$rel"
}

validate_source_inventory() {
  local rel
  while IFS= read -r rel; do
    if ! assert_safe_source_file "$rel"; then
      echo "Fehler / Error: unsichere Lernreihen-Quelldatei abgelehnt / unsafe learning-series source rejected: ${rel}" >&2
      return 1
    fi
  done < <(propagation_unit_files)
}

validate_target_inventory() {
  local level="$1" repo="$2" rel
  while IFS= read -r rel; do
    sdh_assert_safe_managed_destination "$repo" "docs/learning-units/$rel" || return 1
  done < <(propagation_unit_files)
  if [ "$SHARED_GUIDES_ONLY" -eq 0 ] && [ "$level" = "2" ]; then
    while IFS= read -r rel; do
      sdh_assert_safe_managed_destination "$repo" "$rel" || return 1
    done < <(series_root_intakes)
  fi
  while IFS= read -r rel; do
    sdh_assert_safe_managed_destination "$repo" "$rel" || return 1
  done < <(shared_root_guides)
  if [ "$SHARED_GUIDES_ONLY" -eq 0 ]; then
    sdh_assert_safe_managed_destination "$repo" 'README.md' || return 1
  fi
}

# --- Quell-Dateimengen der Serie / Series source file sets --------------------
# Gibt relative Pfade (unter docs/learning-units) der zur Serie gehoerenden
# Dateien aus. InventoryHub bzw. andere Reihen sind ausgeschlossen, weil das
# Praefixmuster strikt an ${SERIES} bindet.

series_unit_files() {
  # Ausgeschlossen: dist/, presentations/ (unveraenderte Paketierungs-/Folienpfade)
  # Eingeschlossen: das gemeinsame Secure-Trader-Universum (Systemlandschaft) und
  # der geteilte Datensatz-Baum datasets/** (Generator + CSVs + schema.sql), damit
  # das Lernwerkzeug in jedem Level-1/Level-2-Repo lauffaehig vorliegt.
  # datasets/* + datasets/*/* deckt den zweistufigen datasets-Baum ab
  # (bash-3-kompatibel, ohne globstar).
  ( cd -- "$SRC_UNITS" && {
      shopt -s nullglob
      local f
      for f in Lastenheft_"${FILE_SERIES}"*.md "${FILE_SERIES}"*.md \
               Rahmenlehrplan-Lernfeld-Mapping.md \
               IT-Berufe-"${FILE_SERIES}"-Mapping.md \
               Secure-Trader-*.md \
               START-HERE-FUER-LERNENDE.md \
               GIT-START-FUER-LERNENDE.md \
               INSTITUTIONELLES-GIT-HOSTING.md \
               lernbegleiter/"${FILE_SERIES}"*.Lernbegleiter.md \
               templates/*.md \
               datasets/* datasets/*/*; do
        [ -f "$f" ] && printf '%s\n' "$f"
      done
    } )
}

shared_root_guides() {
  printf '%s\n' START-HERE-FUER-LERNENDE.md GIT-START-FUER-LERNENDE.md INSTITUTIONELLES-GIT-HOSTING.md
}

propagation_unit_files() {
  if [ "$SHARED_GUIDES_ONLY" -eq 1 ]; then
    shared_root_guides
  else
    series_unit_files
  fi
}

# Nur die Root-Intakes (fuer Level-2 zusaetzlich in die Repo-Wurzel gespiegelt)
series_root_intakes() {
  ( cd -- "$SRC_UNITS" && {
      shopt -s nullglob
      local f
      for f in Lastenheft_"${FILE_SERIES}"*.md; do
        [ -f "$f" ] && printf '%s\n' "$f"
      done
    } )
}

# --- Registry-Erkennung / Registry discovery ----------------------------------
# Gibt "LEVEL<TAB>ABS_PFAD<TAB>EXPECTED_REMOTE" fuer passende Repos aus.
# Level-1 zuerst, dann Level-2.

discover_repos() {
  python3 - "$REGISTRY" "$SERIES" "$HOME_DIR" <<'PYEOF'
import json, sys, os
from pathlib import Path
reg, series, home = sys.argv[1], sys.argv[2], sys.argv[3]
home_root = Path(home).resolve()
data = json.load(open(reg, encoding="utf-8"))
repos = data.get("repositories", []) if isinstance(data, dict) else data
rows = []
level1_slugs = {
    "securecasetracker": "secure-casetracker-baseline",
    "secureorderdesk": "secure-orderdesk-baseline",
    "secureserviceharvester": "secure-serviceharvester",
}

def contains_control(value):
    return any(ord(char) < 32 or ord(char) == 127 for char in value)

def has_untrusted_link_component(path):
    current = Path(path.anchor)
    for part in path.parts[1:]:
        current = current / part
        if current.is_symlink() and current.lstat().st_uid != 0:
            return True
    return False

for e in repos:
    if not isinstance(e, dict):
        continue
    path = e.get("path", "")
    if not isinstance(path, str) or not path or contains_control(path):
        continue
    if series.lower() not in path.lower():
        continue
    level = e.get("level", 0)
    lexical = Path(path).expanduser() if os.path.isabs(path) else home_root / path
    lexical = Path(os.path.abspath(lexical))
    if has_untrusted_link_component(lexical):
        continue
    resolved = lexical.resolve()
    try:
        resolved.relative_to(home_root)
    except ValueError:
        continue
    abspath = str(resolved)
    if int(level) == 1:
        slug = level1_slugs.get(series.lower(), "")
    else:
        slug = os.path.basename(abspath).lower()
    if not slug:
        continue
    expected = f"https://github.com/hindermath/{slug}.git"
    rows.append((int(level), abspath, expected))
rows.sort(key=lambda r: (r[0], r[1]))
for level, abspath, expected in rows:
    print(f"{level}\t{abspath}\t{expected}")
PYEOF
}

normalize_github_remote() {
  local remote="${1%/}"
  remote="${remote%.git}"
  case "$remote" in
    git@github.com:*) remote="https://github.com/${remote#git@github.com:}" ;;
    ssh://git@github.com/*) remote="https://github.com/${remote#ssh://git@github.com/}" ;;
  esac
  printf '%s\n' "$remote" | tr '[:upper:]' '[:lower:]'
}

source_epoch_for() {
  local rel="$1"
  if ! git -C "$LEVEL0_DIR" ls-files --error-unmatch "docs/learning-units/${rel}" >/dev/null 2>&1 \
      || ! git -C "$LEVEL0_DIR" diff --quiet -- "docs/learning-units/${rel}"; then
    date +%s
  else
    git -C "$LEVEL0_DIR" log -1 --format=%ct -- "docs/learning-units/${rel}" 2>/dev/null || printf '0\n'
  fi
}

target_is_newer() {
  local rel="$1" repo="$2" target_rel="$3" dst="$4"
  local source_epoch target_epoch
  [ -f "$dst" ] || return 1
  cmp -s -- "${SRC_UNITS}/${rel}" "$dst" && return 1
  source_epoch="$(source_epoch_for "$rel")"
  target_epoch="$(git -C "$repo" log -1 --format=%ct -- "$target_rel" 2>/dev/null || printf '0')"
  source_epoch="${source_epoch:-0}"
  target_epoch="${target_epoch:-0}"
  [ "$target_epoch" -gt "$source_epoch" ]
}

preflight_newer_targets() {
  local level="$1" repo="$2" rel newer=0
  while IFS= read -r rel; do
    if target_is_newer "$rel" "$repo" "docs/learning-units/${rel}" "${repo}/docs/learning-units/${rel}"; then
      warn "Uebersprungen (Zieldatei neuer) / skipped (target newer): $(basename -- "$repo")/docs/learning-units/${rel}"
      newer=$((newer + 1))
    fi
  done < <(propagation_unit_files)
  if [ "$SHARED_GUIDES_ONLY" -eq 0 ] && [ "$level" = "2" ]; then
    while IFS= read -r rel; do
      if target_is_newer "$rel" "$repo" "$rel" "${repo}/${rel}"; then
        warn "Uebersprungen (Zieldatei neuer) / skipped (target newer): $(basename -- "$repo")/${rel}"
        newer=$((newer + 1))
      fi
    done < <(series_root_intakes)
  fi
  while IFS= read -r rel; do
    if target_is_newer "$rel" "$repo" "$rel" "${repo}/${rel}"; then
      warn "Uebersprungen (Zieldatei neuer) / skipped (target newer): $(basename -- "$repo")/${rel}"
      newer=$((newer + 1))
    fi
  done < <(shared_root_guides)
  FILES_SKIPPED_NEWER=$((FILES_SKIPPED_NEWER + newer))
  [ "$newer" -eq 0 ]
}

# --- Datei-Kopie / File copy --------------------------------------------------
# copy_one <rel-src-unter-SRC_UNITS> <ziel-basisdir> <repo> <ziel-relpfad>
# Legt Zielunterordner an, kopiert nur bei Inhaltsunterschied.

copy_one() {
  local rel="$1" destbase="$2" repo="$3" target_rel="$4"
  local src="${SRC_UNITS}/${rel}"
  local dst="${destbase}/${rel}"
  assert_safe_source_file "$rel" || {
    echo "Fehler / Error: unsichere Lernreihen-Quelldatei abgelehnt / unsafe learning-series source rejected: ${rel}" >&2
    return 3
  }
  sdh_assert_safe_managed_destination "$repo" "$target_rel" || return 3
  if [ -f "$dst" ] && cmp -s -- "$src" "$dst"; then
    return 1  # unveraendert
  fi

  if target_is_newer "$rel" "$repo" "$target_rel" "$dst"; then
    return 2
  fi
  if [ "$DRY_RUN" -eq 0 ]; then
    sdh_copy_managed_file_atomic "$SRC_UNITS" "$rel" "$repo" "$target_rel"
  fi
  return 0    # geaendert
}

ensure_readme_start_link() {
  local repo="$1"
  local readme="${repo}/README.md"
  local marker='<!-- home-baseline-learner-start -->'
  local tmp_file

  sdh_assert_safe_managed_destination "$repo" 'README.md' || return 3
  if [ -f "$readme" ] && grep -Fq "$marker" "$readme"; then
    return 1
  fi
  if [ "$DRY_RUN" -eq 0 ]; then
    tmp_file="$(mktemp)"
    if [ -f "$readme" ]; then cp -- "$readme" "$tmp_file"; else : > "$tmp_file"; fi
    cat >> "$tmp_file" <<'EOF'

<!-- home-baseline-learner-start -->
## Start fuer Lernende / Start for Learners

Beginne mit [`START-HERE-FUER-LERNENDE.md`](START-HERE-FUER-LERNENDE.md), bevor
du Unit 00 oder einen KI-Agenten startest.

*Start with [`START-HERE-FUER-LERNENDE.md`](START-HERE-FUER-LERNENDE.md) before
starting unit 00 or an AI agent.*
EOF
    sdh_replace_managed_file_atomic "$repo" 'README.md' "$tmp_file"
    rm -f -- "$tmp_file"
  fi
  return 0
}

ensure_readme_guiding_principle() {
  local repo="$1"
  local readme="${repo}/README.md"
  local marker='<!-- include-everyone-guiding-principle -->'
  local block_file tmp_file

  sdh_assert_safe_managed_destination "$repo" 'README.md' || return 3
  [ -f "$readme" ] || return 1
  grep -Fq "$marker" "$readme" && return 1

  if [ "$DRY_RUN" -eq 0 ]; then
    block_file="$(mktemp)"
    tmp_file="$(mktemp)"
    cat > "$block_file" <<'EOF'
<!-- include-everyone-guiding-principle -->
> **Leitsatz:** `Programmierung #include<everyone>`.
>
> **Guiding principle:** `Programming #include<everyone>`.
>
> **DE:** Wir gestalten Software, Dokumentation und Lernwege inklusiv und
> barrierefrei. WCAG 2.2 AA, Tastaturbedienung, Screenreader- und
> Texttauglichkeit werden von Anfang an beruecksichtigt und geprueft.
>
> **EN:** We design software, documentation, and learning paths to be inclusive
> and accessible. WCAG 2.2 AA, keyboard operation, screen-reader support, and
> text usability are considered and verified from the start.
EOF

    if grep -Eq '^#[[:space:]]+' "$readme"; then
      awk -v block_file="$block_file" '
        !inserted && /^#[[:space:]]+/ {
          print
          print ""
          while ((getline line < block_file) > 0) print line
          close(block_file)
          inserted = 1
          next
        }
        { print }
      ' "$readme" > "$tmp_file"
    else
      cat "$block_file" > "$tmp_file"
      printf '\n' >> "$tmp_file"
      cat "$readme" >> "$tmp_file"
    fi

    sdh_replace_managed_file_atomic "$repo" 'README.md' "$tmp_file"
    rm -f -- "$tmp_file"
    rm -f "$block_file"
  fi
  return 0
}

# --- Ein Repo verarbeiten / Process one repository ----------------------------

process_repo() {
  local level="$1" repo="$2" expected_remote="$3"
  REPOS_TOTAL=$((REPOS_TOTAL + 1))
  local name; name="$(basename -- "$repo")"

  if [ -L "$repo" ] || [ ! -d "$repo/.git" ]; then
    warn "Uebersprungen (kein Git-Repo) / skipped (not a git repo): $repo"
    REPOS_SKIPPED=$((REPOS_SKIPPED + 1))
    return
  fi

  # Leere/unborn Klone werden nicht automatisch ueberschrieben.
  if ! git -C "$repo" rev-parse --verify HEAD >/dev/null 2>&1; then
    warn "Uebersprungen (leerer/unborn Klon) / skipped (empty/unborn clone): $name"
    REPOS_SKIPPED=$((REPOS_SKIPPED + 1))
    return
  fi

  # Sauberkeit pruefen (nur ausserhalb Dry-Run relevant fuer Commit).
  if [ -n "$(git -C "$repo" status --porcelain 2>/dev/null)" ]; then
    warn "Uebersprungen (nicht sauberer Arbeitsbaum) / skipped (dirty tree): $name"
    REPOS_SKIPPED=$((REPOS_SKIPPED + 1))
    return
  fi
  # Nur ein bereits ausgechecktes main mit origin/main als Upstream ist erlaubt.
  local cur; cur="$(git -C "$repo" branch --show-current 2>/dev/null || true)"
  if [ "$cur" != "main" ]; then
    warn "Uebersprungen (Branch ist nicht main) / skipped (branch is not main): $name ($cur)"
    REPOS_SKIPPED=$((REPOS_SKIPPED + 1))
    return
  fi
  local upstream; upstream="$(git -C "$repo" rev-parse --abbrev-ref 'main@{upstream}' 2>/dev/null || true)"
  if [ "$upstream" != "origin/main" ]; then
    warn "Uebersprungen (main folgt nicht origin/main) / skipped (main does not track origin/main): $name"
    REPOS_SKIPPED=$((REPOS_SKIPPED + 1))
    return
  fi
  local actual_remote
  actual_remote="$(git -C "$repo" remote get-url origin 2>/dev/null || true)"
  if [ "$(normalize_github_remote "$actual_remote")" != "$(normalize_github_remote "$expected_remote")" ]; then
    warn "Uebersprungen (unerwartetes origin) / skipped (unexpected origin): $name ($actual_remote)"
    REPOS_SKIPPED=$((REPOS_SKIPPED + 1))
    return
  fi
  if [ "$DRY_RUN" -eq 1 ]; then
    if ! git -C "$repo" fetch --dry-run origin >/dev/null 2>&1; then
      warn "Uebersprungen (Remote nicht erreichbar) / skipped (remote unavailable): $name"
      REPOS_SKIPPED=$((REPOS_SKIPPED + 1))
      return
    fi
  else
    if ! git -C "$repo" fetch --quiet origin; then
      warn "Uebersprungen (fetch fehlgeschlagen) / skipped (fetch failed): $name"
      REPOS_SKIPPED=$((REPOS_SKIPPED + 1))
      return
    fi
    if ! git -C "$repo" pull --ff-only --quiet origin main; then
      warn "Uebersprungen (kein Fast-forward) / skipped (not fast-forwardable): $name"
      REPOS_SKIPPED=$((REPOS_SKIPPED + 1))
      return
    fi
  fi

  if ! validate_target_inventory "$level" "$repo"; then
    warn "Uebersprungen (unsicherer Zielpfad) / skipped (unsafe target path): $name"
    REPOS_SKIPPED=$((REPOS_SKIPPED + 1))
    return
  fi

  if ! preflight_newer_targets "$level" "$repo"; then
    warn "Uebersprungen (mindestens eine Zieldatei ist neuer) / skipped (at least one target file is newer): $name"
    REPOS_SKIPPED=$((REPOS_SKIPPED + 1))
    return
  fi

  info "Repo (Level ${level}): ${name}"
  local changed=0 rel copy_status readme_status

  # 1) docs/learning-units/ synchronisieren (alle Ebenen)
  while IFS= read -r rel; do
    if copy_one "$rel" "${repo}/docs/learning-units" "$repo" "docs/learning-units/${rel}"; then
      changed=$((changed + 1)); FILES_CHANGED=$((FILES_CHANGED + 1))
      [ "$VERBOSE" -eq 1 ] && plan "docs/learning-units/${rel}"
    else
      copy_status=$?
      [ "$copy_status" -eq 1 ] || [ "$copy_status" -eq 2 ] || return "$copy_status"
    fi
  done < <(propagation_unit_files)

  # 2) Root-Intakes (nur Level-2)
  if [ "$SHARED_GUIDES_ONLY" -eq 0 ] && [ "$level" = "2" ]; then
    while IFS= read -r rel; do
      if copy_one "$rel" "$repo" "$repo" "$rel"; then
        changed=$((changed + 1)); FILES_CHANGED=$((FILES_CHANGED + 1))
        [ "$VERBOSE" -eq 1 ] && plan "(root) ${rel}"
      else
        copy_status=$?
        [ "$copy_status" -eq 1 ] || [ "$copy_status" -eq 2 ] || return "$copy_status"
      fi
    done < <(series_root_intakes)
  fi

  # 3) Beide Einstiegsleitfaeden in die Repo-Wurzel spiegeln (Level 1 und 2).
  while IFS= read -r rel; do
    if copy_one "$rel" "$repo" "$repo" "$rel"; then
      changed=$((changed + 1)); FILES_CHANGED=$((FILES_CHANGED + 1))
      [ "$VERBOSE" -eq 1 ] && plan "(root) ${rel}"
    else
      copy_status=$?
      [ "$copy_status" -eq 1 ] || [ "$copy_status" -eq 2 ] || return "$copy_status"
    fi
  done < <(shared_root_guides)

  # 4) Der fokussierte Guide-Modus darf README und sonstige Serienartefakte
  # bewusst nicht beruehren. Der normale Modus behaelt das bisherige Verhalten.
  if [ "$SHARED_GUIDES_ONLY" -eq 0 ]; then
    if ensure_readme_guiding_principle "$repo"; then
      changed=$((changed + 1)); FILES_CHANGED=$((FILES_CHANGED + 1))
      [ "$VERBOSE" -eq 1 ] && plan "README.md (Leitsatz)"
    else
      readme_status=$?
      [ "$readme_status" -eq 1 ] || return "$readme_status"
    fi
    if ensure_readme_start_link "$repo"; then
      changed=$((changed + 1)); FILES_CHANGED=$((FILES_CHANGED + 1))
      [ "$VERBOSE" -eq 1 ] && plan "README.md (Lernenden-Einstieg)"
    else
      readme_status=$?
      [ "$readme_status" -eq 1 ] || return "$readme_status"
    fi
  fi

  if [ "$changed" -eq 0 ]; then
    ok "${name}: bereits aktuell / already up to date"
    return
  fi

  plan "${name}: ${changed} Datei(en) geaendert / file(s) changed"

  if [ "$DRY_RUN" -eq 1 ]; then
    return
  fi

  # Commit + Push
  if [ "$SHARED_GUIDES_ONLY" -eq 1 ]; then
    git -C "$repo" add -- \
      docs/learning-units/START-HERE-FUER-LERNENDE.md \
      docs/learning-units/GIT-START-FUER-LERNENDE.md \
      docs/learning-units/INSTITUTIONELLES-GIT-HOSTING.md
  else
    git -C "$repo" add -A -- docs/learning-units >/dev/null 2>&1 || true
    [ "$level" = "2" ] && git -C "$repo" add -A -- 'Lastenheft_'"${FILE_SERIES}"'*.md' >/dev/null 2>&1 || true
    git -C "$repo" add -- README.md
  fi
  # Level-2 whitelist-style .gitignore files may ignore root Markdown by default.
  # Force only the canonical learner and hosting guides, never arbitrary ignored files.
  git -C "$repo" add -f -- START-HERE-FUER-LERNENDE.md GIT-START-FUER-LERNENDE.md INSTITUTIONELLES-GIT-HOSTING.md

  if git -C "$repo" diff --cached --quiet; then
    ok "${name}: keine Git-Aenderung nach Add / no staged change"
    return
  fi

  git -C "$repo" diff --cached --check
  if [ "$SHARED_GUIDES_ONLY" -eq 1 ]; then
    git -C "$repo" commit -q -m "docs(learning-units): gemeinsame Lernenden-Guides synchronisieren

Uebernimmt ausschliesslich die drei kanonischen Einstiegs- und Hosting-Guides
aus Level-0 (home-baseline) in die Repo-Wurzel und docs/learning-units/."
  else
    git -C "$repo" commit -q -m "docs(learning-units): ${SERIES} Lernenden-Einstieg synchronisieren

Uebernimmt das kanonische ${SERIES}-Lernmaterial aus Level-0 (home-baseline),
einschliesslich Startanleitungen, Unit-00-Verweisen und Container-First-Gate."
  fi
  REPOS_CHANGED=$((REPOS_CHANGED + 1))
  ok "${name}: committet / committed"

  if [ "$NO_PUSH" -eq 1 ]; then
    info "${name}: Push uebersprungen (--no-push)"
  else
    if git -C "$repo" push --quiet origin main 2>/dev/null; then
      ok "${name}: gepusht / pushed"
    else
      warn "${name}: Push fehlgeschlagen / push failed"
      PUSH_FAILURES=$((PUSH_FAILURES + 1))
    fi
  fi
}

# The read-only sandbox source has no Git history. Receive reviewed source
# timestamps and both file digests from the host, never credentials or paths
# to execute. Derive every destination from the canonical series inventory.
prepare_learning_pr() {
  local repo level rel dest changes
  case "$SERIES" in SecureCaseTracker|SecureOrderDesk|SecureServiceHarvester) ;; *) return 2 ;; esac
  [ "$FILE_SERIES" = "Secure-${SERIES#Secure}" ] || return 2
  repo="$(sdh_pr_target "$LEVEL0_DIR" "$PR_TARGET" "$SERIES")" || return 2
  level="$(python3 -c 'import json,sys; print(next(r["level"] for r in json.load(open(sys.argv[1]))["targets"] if r["id"]==sys.argv[2]))' "$SCRIPT_DIR/config/agentic-workspace-fleet.json" "$PR_TARGET")"
  validate_target_inventory "$level" "$repo" || return 2
  changes="$(python3 - "$SRC_UNITS" "$repo" "$level" "$SHARED_GUIDES_ONLY" \
      3<&0 4< <(propagation_unit_files) 5< <(shared_root_guides) <<'PY'
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys

source, repo = map(Path, sys.argv[1:3])
with os.fdopen(3) as stream:
    inventory = json.load(stream)
with os.fdopen(5) as stream:
    guides = set(stream.read().splitlines())

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

with os.fdopen(4) as stream:
    files = stream.read().splitlines()
for rel in files:
    if not rel.isprintable() or ".." in Path(rel).parts or Path(rel).is_absolute():
        sys.exit("Unsafe source path")
    mirrors = ["docs/learning-units/" + rel]
    if rel in guides or (sys.argv[3:] == ["2", "0"] and rel.startswith("Lastenheft_")):
        mirrors.append(rel)
    expected = digest(source / rel)
    for dest in mirrors:
        target = repo / dest
        actual = digest(target) if target.is_file() else None
        if actual == expected:
            continue
        if dest.startswith("Lastenheft_") and not actual and any(
                p.name.startswith(target.stem + ".") and p.suffix == ".md"
                for p in repo.iterdir()):
            print("Archiv geschützt / archived:", dest, file=sys.stderr)
            continue
        row = inventory.get(dest)
        if not row or row.get("source") != expected or row.get("target") != actual:
            sys.exit("Inventar abweichend / stale inventory: " + dest)
        epoch = row["epoch"]
        if type(epoch) is not int or epoch <= 0:
            sys.exit("Invalid source timestamp")
        if actual:
            stamp = subprocess.check_output(
                ["git", "-C", str(repo), "log", "-1", "--format=%ct", "--", dest], text=True).strip()
            if not stamp or int(stamp) > epoch:
                print("Neueres Ziel geschützt / target protected:", dest, file=sys.stderr)
                continue
        print(rel, dest, sep="\t")
PY
)" || return 2
  [ -n "$changes" ] || return 0
  while IFS=$'\t' read -r rel dest; do
    plan "$dest"
    if [ "$DRY_RUN" -eq 0 ]; then
      sdh_copy_managed_file_atomic "$SRC_UNITS" "$rel" "$repo" "$dest" || return 2
    fi
  done <<< "$changes"
}

if [ -n "$PR_TARGET" ]; then
  validate_source_inventory
  prepare_learning_pr
  exit 0
fi

# --- Hauptlauf / Main run -----------------------------------------------------

echo "Lernreihen-Propagation / Learning-series propagation"
echo "Serie / Series:   ${SERIES}"
echo "Quelle / Source:  ${SRC_UNITS}"
echo "Registry:         ${REGISTRY}"
[ "$DRY_RUN" -eq 1 ] && echo "Modus / Mode:     DRY-RUN (keine Aenderungen / no changes)"
[ "$SHARED_GUIDES_ONLY" -eq 1 ] && echo "Umfang / Scope:   SHARED-GUIDES-ONLY"
echo

validate_source_inventory || exit 1

file_count="$(propagation_unit_files | wc -l | tr -d ' ')"
lb_count="$(propagation_unit_files | grep -c '^lernbegleiter/' || true)"
info "Quell-Dateien der Serie / series source files: ${file_count} (davon Lernbegleiter / of which companions: ${lb_count})"
echo

found=0
while IFS=$'\t' read -r level repo expected_remote; do
  [ -z "${level:-}" ] && continue
  found=$((found + 1))
  process_repo "$level" "$repo" "$expected_remote"
  echo
done < <(discover_repos)

if [ "$found" -eq 0 ]; then
  warn "Keine Repos fuer Serie '${SERIES}' in der Registry gefunden."
  exit 1
fi

echo "---------------------------------------------"
echo "Repos gesamt / total:      ${REPOS_TOTAL}"
echo "Repos geaendert / changed: ${REPOS_CHANGED}"
echo "Repos uebersprungen / skipped: ${REPOS_SKIPPED}"
echo "Dateien geaendert / files: ${FILES_CHANGED}"
echo "Neuere Zieldateien bewahrt / newer target files preserved: ${FILES_SKIPPED_NEWER}"
echo "Push-Fehler / push failures: ${PUSH_FAILURES}"
[ "$DRY_RUN" -eq 1 ] && echo "(DRY-RUN: nichts geschrieben / nothing written)"
if [ "$REPOS_SKIPPED" -gt 0 ] || [ "$PUSH_FAILURES" -gt 0 ]; then
  warn "Lauf mit uebersprungenen Repos oder Push-Fehlern beendet / completed with skipped repos or push failures"
  exit 1
fi
ok "Fertig / Done."
