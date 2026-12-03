# propagate-agentic-toolchain-maintenance(1)

## Name

`propagate-agentic-toolchain-maintenance` - synchronisiert das kanonische
Toolchain-Wartungspaket in bestehende Level-1-/Level-2-Repositories

*synchronizes the canonical toolchain maintenance package into existing
Level-1/Level-2 repositories*

## Synopsis

```bash
bash scripts/propagate-agentic-toolchain-maintenance.sh [OPTIONEN]
```

```powershell
pwsh -NoProfile -File scripts/propagate-agentic-toolchain-maintenance.ps1 [-DryRun] [-CheckOnly]
```

## Beschreibung / Description

Level-0 unter `~/home-baseline-source` ist die kanonische Quelle fuer die beiden
Toolchain-Wartungsskripte, deren fuenf JSON-Registries und die beiden
Wartungs-Manpages. Die verwaltete Dateiliste steht in
`scripts/config/agentic-toolchain-maintenance-files.json`.

Jede im verteilten Profilkatalog angebotene Preset-Matrix muss ebenfalls im
Paket enthalten sein. Das umfasst die optionale 14er-Statistik-Matrix;
deren Verteilung aktiviert weder das Profil noch installiert sie Presets.
Die projektspezifische Profilwahl bleibt unveraendert.

Das Werkzeug verarbeitet ausschliesslich vorhandene Repository-Ziele aus der
zuvor gegen das Fleet-Manifest validierten lokalen Level-2-Registry. Eine
zusaetzliche Verzeichnissuche findet nicht statt; nicht registrierte
Legacy-Ordner bleiben unangetastet. Es kopiert nur fehlende oder abweichende
Dateien und loescht nichts. Wenn eine verwaltete Zieldatei lokal veraendert
oder als abweichende unversionierte Datei vorhanden ist, wird das gesamte
Repository uebersprungen. Andere lokale Aenderungen bleiben unberuehrt.

Der Level-0-Ausfuehrungsvertrag wird nicht verteilt. Bereits vorhandene
Projektkopien bleiben unveraendert und erteilen keine Freigabe fuer eine
Secure-Trader-Flottenwartung. Den regulaeren Lauf von der zentralen
Level-0-Quelle starten. CaseTracker/C# erhaelt am kanonischen
Repo-Pfad und mit passendem Origin eine gepruefte Maintenance-TUI-Variante:
Sie behaelt `global.json`, .NET 10 und den vollstaendigen Git-Verlauf bei.
Der Vergleich prueft die Datei gegen diese Variante; zusaetzliche Aenderungen
zaehlen als Drift. Beim Schreiben wird nur der im Manifest per SHA-256
gebundene Vorgaenger ersetzt. Ein unbekannter Stand sperrt das gesamte
Ziel. Die Variante selbst ist eine gebundene Level-0-Referenz.

Das Manifest darf eng begrenzte, begruendete Ausnahmen fuer ein exaktes Paar
aus registriertem Repository-Pfad und verwaltetem Dateipfad enthalten. Eine
Ausnahme gilt nur, wenn die abweichende Zieldatei vorhanden, Git-getrackt,
moduskonform und frei von lokalen Aenderungen ist. Fehlende, unversionierte,
modusfalsche oder lokal veraenderte Dateien bleiben blockierende Befunde.
Akzeptierte Varianten werden als `[EXCEPTED]` ausgegeben, unter
`files.raw_differences` mitgezaehlt und von `files.actionable_drift`
ausgenommen.

*Level-0 under `~/home-baseline-source` is the canonical source for both toolchain
maintenance scripts, their five JSON registries, and both maintenance man
pages. The managed file list lives in
`scripts/config/agentic-toolchain-maintenance-files.json`.*

*Every preset matrix advertised by the distributed profile catalog must also
be included in the package, including the optional fourteen-preset statistics
matrix. Distribution neither selects that profile nor installs presets.
Project-specific profile selections remain unchanged.*

*The tool processes only existing repository targets from the local Level-2
registry after that registry has been validated against the fleet manifest. It
does not perform additional directory discovery, so unregistered legacy
directories remain untouched. It copies only missing or different files and
deletes nothing. If a managed target file has a local modification or exists
as a different untracked file, the complete repository is skipped. Other local
changes remain untouched.*

*The Level-0 execution contract is not distributed. Existing project copies
remain untouched and do not authorize Secure Trader fleet maintenance. Start
regular maintenance from the central Level-0 source. At the canonical
repository path and with its expected
origin, CaseTracker/C# receives a reviewed Maintenance TUI variant retaining
`global.json`, .NET 10 and full Git history. Comparison uses the expected
variant; additional changes count as drift. A write replaces only the
predecessor bound by SHA-256 in the manifest. An unknown revision blocks the
whole target. The variant itself is a bound Level-0 reference.*

*The manifest may contain narrowly scoped, justified exceptions for an exact
pair of registered repository path and managed file path. An exception applies
only when the different target file exists, is tracked by Git, has the expected
mode, and has no local modifications. Missing, untracked, mode-mismatched, or
locally modified files remain blocking findings. Accepted variants are reported
as `[EXCEPTED]`, counted under `files.raw_differences`, and excluded from
`files.actionable_drift`.*

## Optionen / Options

| Bash | PowerShell | Bedeutung / Meaning |
|---|---|---|
| `--dry-run` | `-DryRun` oder `-WhatIf` | Vorschau ohne Schreiben / Preview without writing |
| `--check-only` | `-CheckOnly` | Drift pruefen; Exit 1 bei Abweichungen / Check drift; exit 1 on differences |
| `--only-level1` | `-OnlyLevel1` | Nur Level-1 / Level-1 only |
| `--only-level2` | `-OnlyLevel2` | Nur Level-2 / Level-2 only |
| `--repo PATH` | `-Repo PATH` | Einzelnes Repository / Single repository |
| `--home-dir PATH` | `-HomeDir PATH` | Alternative Erkennungsbasis / Alternative discovery root |
| `--registry PATH` | `-Registry PATH` | Alternative Level-2-Registry |
| `--manifest PATH` | `-Manifest PATH` | Alternative kanonische Dateiliste / Alternative canonical file manifest |
| `--verbose` | `-Verbose` | Unveraenderte Dateien anzeigen / Show unchanged files |

## Sicherer Ablauf / Safe Workflow

```bash
bash scripts/propagate-agentic-toolchain-maintenance.sh --dry-run
bash scripts/propagate-agentic-toolchain-maintenance.sh
bash scripts/propagate-agentic-toolchain-maintenance.sh --check-only
```

```powershell
pwsh -NoProfile -File scripts/propagate-agentic-toolchain-maintenance.ps1 -WhatIf
pwsh -NoProfile -File scripts/propagate-agentic-toolchain-maintenance.ps1
pwsh -NoProfile -File scripts/propagate-agentic-toolchain-maintenance.ps1 -CheckOnly
```

Das Werkzeug fuehrt absichtlich keine Git-Commits oder Pushes aus. Nach der
Propagation werden ausschliesslich die im Manifest genannten Dateien geprueft,
gestaged, commitet und gepusht.

*The tool intentionally performs no Git commits or pushes. After propagation,
only files named by the manifest are reviewed, staged, committed, and pushed.*

## Exitcodes / Exit Codes

| Code | Bedeutung / Meaning |
|---:|---|
| `0` | Erfolgreich; im Check-Modus kein Drift / Success; no drift in check mode |
| `1` | Check-Modus hat Drift gefunden / Check mode found drift |
| `2` | Eingabe-, Manifest-, Erkennungs- oder Schutzfehler / Input, manifest, discovery, or protection error |

## Dateien / Files

- `scripts/config/agentic-toolchain-maintenance-files.json`
- `~/.home-baseline/level2-repository-registry.json`
- `scripts/maintain-agentic-brew-apps.sh`
- `scripts/maintain-agentic-winget-apps.ps1`
