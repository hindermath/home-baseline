# sync-home(1)

## NAME

`sync-home.sh`, `sync-home.ps1` - synchronisiert `~/home-baseline-source` nach `~/`. *Synchronizes `~/home-baseline-source` into `~/`.*

## SYNOPSIS

```bash
bash scripts/sync-home.sh [options]
```

```powershell
pwsh -NoProfile -File scripts/sync-home.ps1 [options]
```

## DESCRIPTION

Das Skript synchronisiert die im Home-Sync-v2-Manifest als `homeRuntime`
klassifizierten, mit Git versionierten Dateien aus `~/home-baseline-source` in
die lokale Betriebskopie `~/`. Dazu gehoeren Skripte, gemeinsame Agent-Guidance
und ausgewaehlte Spec-Kit-Oberflaechen. `sourceOnly`-Artefakte werden direkt aus
dem dauerhaften Klon gelesen; `machineLocal`-Dateien bleiben lokal verwaltet.
Standardmaessig wird zuvor `git pull` im Klon und danach ein pfadbegrenzter
`git commit` in `~/` ausgefuehrt; beide Schritte lassen sich abschalten. Ein
echter No-op erzeugt auch unter dem mit macOS gelieferten Bash 3.2 keinen Commit
und endet erfolgreich.

*The script synchronizes Git-tracked files classified as `homeRuntime` by the
Home Sync v2 manifest from `~/home-baseline-source` into the local runtime copy
`~/`. `sourceOnly` artifacts are read from the permanent clone and
`machineLocal` files remain locally managed. By default, sync pulls the clone
first and creates a path-limited Home commit afterwards; both steps are
optional. A real no-op creates no commit and succeeds under macOS Bash 3.2.*

Nach einem Lauf ohne Commit kann eine Datei bereits mit der Quelle
übereinstimmen, obwohl sie im letzten Home-Commit noch fehlt oder abweicht.
Die Prüfung meldet solche verwalteten Dateien mit `[COMMIT]` und Exitcode 1.
Der nächste normale Lauf nimmt sie ohne erneutes Kopieren in den Commit auf.
Weicht eine vorgemerkte Version zusätzlich vom Inhalt auf der Festplatte ab,
stoppt der Lauf mit `home-index-conflict`. Prüfe dann `git diff --cached` und
`git diff`. Der Modus `--runtime-only` überspringt diese Commit-Prüfung.

*After a run without a commit, a managed file may already match the source
while still missing or different in the last Home commit. Check mode reports
these files with `[COMMIT]` and exit code 1. The next normal run includes them
without copying again. If a staged version also differs from the working
file, sync stops with `home-index-conflict`. Review `git diff --cached` and
`git diff`. Runtime-only mode skips this commit check.*

### Agentendateien / Agent files

Die gemeinsame `.gitignore` lässt unter `.agents/skills/` und `.claude/skills/`
nur `speckit-<name>/SKILL.md` als neue Dateien zu. In `.claude/commands/` und
`.opencode/command/` gilt `speckit.<name>.md`. Für Copilot bleiben
`.github/agents/speckit.<name>.agent.md`, `.github/prompts/speckit.<name>.prompt.md`
und beide Anleitungsdateien sichtbar. `.github/skills/` bleibt lokal.
Prüfe neue Begleitdateien mit `git check-ignore -v --no-index -- PFAD`.
Die Regeln ändern keine bereits versionierten Dateien. Welche Dateien ins
Home-Verzeichnis gelangen, bestimmt weiterhin `scripts/config/home-sync-manifest.json`.

*The shared Git rules admit new files under the two skill roots only as
`speckit-<name>/SKILL.md`. Claude and OpenCode commands use `speckit.<name>.md`.
Copilot keeps the agent and prompt patterns above and both instruction files.
Git ignores new files under `.github/skills/`. Check new supporting files with
`git check-ignore -v --no-index -- PATH`. Already tracked files stay tracked.
The Home sync manifest still determines which files reach Home.*

Der Klon bleibt dauerhaft die versionierte Level-0-Quelle. SHA-256, Dateimodus
und Quell-Commit werden unter `~/.home-baseline/home-sync-state.json`
protokolliert. Lokale Konflikte stoppen den Lauf vor dem ersten Schreibzugriff.
In der ABS-DD-Sandbox bleiben normale schreibende Sync-Laeufe nach
`/home/adedev` gesperrt. Der ausdrueckliche Runtime-only-Modus ist zugelassen:
Er verteilt nur `homeRuntime`, deaktiviert Pull und Commit und ueberspringt
Git-Konfiguration, Git-Identitaet und die Initialisierung eines Home-Repositories.

*Normal writing sync runs targeting `/home/adedev` remain blocked in the
ABS-DD sandbox. The explicit runtime-only mode is allowed: it distributes only
`homeRuntime`, disables pull and commit, and skips Git configuration, Git
identity, and Home repository initialization.*

Beim Wechsel von State v1 auf v2 werden Pfade ausserhalb von `homeRuntime` aus
der Verwaltung entlassen, aber nicht geloescht. Nur explizite
`legacyCleanupPaths` erlauben eine Entfernung. Ein lokal veraenderter
Cleanup-Pfad bleibt ein blockierender Konflikt. Freigegebene Pfade bleiben im
lokalen State als Provenienz erhalten.

*During the v1-to-v2 state transition, paths outside `homeRuntime` are released
from management without deletion. Only explicit `legacyCleanupPaths` permit
removal. A locally modified cleanup target remains a blocking conflict.
Released paths remain in local state as provenance.*

## OPTIONS

| Bash | PowerShell | Bedeutung / Meaning |
|---|---|---|
| `--pull` | — | `git pull` vor dem Sync (Standard) |
| `--no-pull` | `-NoPull` | Kein `git pull`, nur kopieren |
| `--commit` | — | `git commit` in `~/` nach dem Sync (Standard) |
| `--no-commit` | `-NoCommit` | Kein automatischer Commit in `~/` |
| `--dry-run` | `-WhatIf` | Nur anzeigen, was gemacht wuerde |
| `--check-only` | `-CheckOnly` | Ohne Pull und Schreibzugriff auf Drift pruefen |
| `--runtime-only` | `-RuntimeOnly` | Nur `homeRuntime` ohne Git-Nebenwirkungen anwenden |
| `--force` | `-Force` | Gepruefte Konflikte verwalteter Dateien ueberschreiben |

## EXAMPLES

```bash
bash ~/scripts/sync-home.sh --no-pull
```

```bash
bash ~/scripts/sync-home.sh --check-only
```

```bash
bash ~/home-baseline-source/scripts/sync-home.sh --runtime-only
```

```powershell
pwsh -NoProfile -File scripts/sync-home.ps1 -NoCommit
```

```powershell
pwsh -NoProfile -File scripts/sync-home.ps1 -RuntimeOnly
```

## EXIT STATUS

| Code | Bedeutung / Meaning |
|---:|---|
| 0 | Erfolg / success |
| 1 | Drift oder Konflikt / drift or conflict |
| 2 | Betriebs- oder Konfigurationsfehler / operational or configuration error |

## SEE ALSO

`sync-constitution.1`
