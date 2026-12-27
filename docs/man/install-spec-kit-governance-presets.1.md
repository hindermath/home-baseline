# install-spec-kit-governance-presets(1)

## Name

`install-spec-kit-governance-presets` — installiert die zentral konfigurierte GitHub-Spec-Kit-Governance-Preset-Matrix

*installs the centrally configured GitHub Spec Kit governance preset matrix*

## Synopsis

```bash
bash scripts/install-spec-kit-governance-presets.sh [--repo PATH] [--preset-config PATH] [--check-only] [--force] [--dry-run]
```

```powershell
pwsh -NoProfile -File scripts/install-spec-kit-governance-presets.ps1 [-Repo PATH] [-PresetConfig PATH] [-CheckOnly | -Force [-WhatIf]]
```

## Beschreibung / Description

Das Werkzeug liest `scripts/config/spec-kit-constitution-governance-presets.json` und
installiert oder prueft die dort genannten 15 Governance-Presets in
Level-0-, Level-1- und Level-2-Spec-Kit-Repositories.
Die Skriptlogik enthaelt keine fest eingebauten Preset-Versionen. Neue
Versionen gelten bei Neuinstallationen. Prüfe vor einer Neuinstallation mit
`--force` die vorhandenen Dateien auf lokale Ergänzungen.

*The tool reads `scripts/config/spec-kit-constitution-governance-presets.json` and installs
the 15 listed governance presets in level-0, level-1, and level-2 Spec Kit
repositories. The script logic
does not hard-code preset versions. New versions apply to new installations.
Check for local customizations before reinstalling with `--force`.*

Die Installation ist projektlokal. `.specify/presets/` wird versioniert, waehrend
`.specify/presets/.cache/` nicht committed wird.

*Installation is project-local. `.specify/presets/` is versioned, while
`.specify/presets/.cache/` is not committed.*

Nach der Installation normalisiert das Werkzeug trailing whitespace in
Markdown-Dateien unter `.specify/presets/`. Dadurch blockieren fremde
Preset-ZIP-Artefakte keine lokalen Git-Hooks; fachliche Inhalte bleiben
unveraendert.

*After installation, the tool normalizes trailing whitespace in Markdown files
under `.specify/presets/`. This prevents external preset ZIP artefacts from
blocking local Git hooks; semantic content remains unchanged.*

## Optionen / Options

Unter PowerShell erzwingt der Installer UTF-8 fuer die Standard- und
Fehlerausgabe jedes `specify`-Aufrufs. Damit scheitern Statuszeichen wie das
Haekchen auch in umgeleiteten Windows-Logs nicht an CP1252. Prozessumgebung
und Konsolen-Ausgabecodierung werden auch bei Fehlern wiederhergestellt;
Benutzer- und Systemeinstellungen bleiben unveraendert. CLI-Fehler brechen
weiterhin ab, auch beim Ermitteln bereits installierter Presets.

*Under PowerShell, the installer forces UTF-8 for stdout and stderr of each
`specify` call, preventing status symbols from failing with CP1252 in redirected
Windows logs. Process environment and console output encoding are restored
even after failure; user and system settings are unchanged. CLI failures still
abort, including failures while detecting installed presets.*

| Bash | PowerShell | Bedeutung / Meaning |
|---|---|---|
| `--repo PATH` | `-Repo PATH` | Ziel-Repository; wiederholbar |
| `--preset-config PATH` | `-PresetConfig PATH` | Alternative Preset-Matrix |
| `--check-only` | `-CheckOnly` | Exakte installierte Matrix ohne Schreibzugriff prüfen |
| `--force` | `-Force` | Vorhandene Presets entfernen und aus der Matrix neu installieren |
| `--dry-run` | `-WhatIf` | Nur anzeigen, keine Schreiboperationen |

`--check-only` / `-CheckOnly` ist ein ausschliesslich lesender Modus und kann
nicht mit `--force` / `-Force` oder `--dry-run` / `-WhatIf` kombiniert werden.

*`--check-only` / `-CheckOnly` is an exclusively read-only mode and cannot be
combined with `--force` / `-Force` or `--dry-run` / `-WhatIf`.*

## Beispiele / Examples

Starte im Level-0-Quellklon. Prüfe zuerst den Iststand und sieh Dir die
geplanten Änderungen an. Die Beispiele führen keine Installation aus.

Start in the Level 0 source checkout. Check the installed state, then preview
the proposed changes. These commands do not install anything.

```powershell
Set-Location -LiteralPath (Join-Path $HOME 'home-baseline-source') -ErrorAction Stop
pwsh -NoProfile -File scripts/install-spec-kit-governance-presets.ps1 -CheckOnly
pwsh -NoProfile -File scripts/install-spec-kit-governance-presets.ps1 -Force -WhatIf
```

```bash
cd "$HOME/home-baseline-source" &&
  bash scripts/install-spec-kit-governance-presets.sh --check-only
(cd "$HOME/home-baseline-source" &&
  bash scripts/install-spec-kit-governance-presets.sh --force --dry-run)
```

## Nachweis / Evidence

Nach der Installation im Level-0-Quellklon mit PowerShell oder Bash prüfen.
After installation, run these checks in the Level 0 source checkout with PowerShell or Bash.

```text
specify preset list
specify preset info security-governance
specify preset resolve spec-template
python3 -B scripts/tests/test_spec_kit_agent_surface_parity.py
```

Der Matrixcheck vergleicht Registry, ID und Version im Manifest ohne Spec Kit.
Die Installation benötigt `specify`. Prüfe außerdem die erzeugten Befehle.
Bei Spec Kit 0.12.11 kann Claude für `specify`, `plan` und `tasks` nur die letzte
Ergänzung erhalten. Bei fehlenden Beiträgen anhalten und die drei Skills über
`CommandRegistrar.register_commands` aus den vollständigen Dateien unter
`.specify/presets/security-governance/.composed/` neu erzeugen. Danach die
Agentenprüfung wiederholen. Die Paketquellen bleiben unverändert.

The matrix check compares the registry, ID and manifest version without Spec Kit.
Installation requires `specify`. Also verify generated commands. Spec Kit
0.12.11 may leave only the final contribution in Claude's `specify`, `plan` and
`tasks` skills. If contributions are missing, stop and regenerate those skills
using `CommandRegistrar.register_commands` with the complete files under
`.specify/presets/security-governance/.composed/`. Repeat the parity check.
Keep package sources unchanged.
