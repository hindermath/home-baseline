# install-spec-kit-governance-presets(1)

## Name

`install-spec-kit-governance-presets` — installiert die zentral konfigurierte GitHub-Spec-Kit-Governance-Preset-Matrix

*installs the centrally configured GitHub Spec Kit governance preset matrix*

## Synopsis

```bash
bash scripts/install-spec-kit-governance-presets.sh [--repo PATH] [--preset-config PATH] [--check-only] [--force [--offline-dir PATH]] [--dry-run]
```

```powershell
pwsh -NoProfile -File scripts/install-spec-kit-governance-presets.ps1 [-Repo PATH] [-PresetConfig PATH] [-CheckOnly | -Force [-OfflineDir PATH] [-WhatIf]]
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

## Offline-Reparatur / Offline repair

Im vollständigen Level-0-Quellklon prüft `--offline-dir` mit `--force`
die 15 ZIPs (`<id>.zip`) anhand von Matrix und
[Quellenliste](https://github.com/hindermath/home-baseline/blob/main/docs/maintenance/preset-source-lock.json).
Nutze zuerst `--check-only`, bei Abweichung die Vorschau mit `--dry-run`.
Erst nach Freigabe entfällt die Vorschau. PowerShell 7 verwendet `-CheckOnly`,
`-OfflineDir`, `-Force` und `-WhatIf`. Prüfe danach erneut. Erforderlich sind ein sauberer
Git-Arbeitsbaum auf einem Branch, Python 3, die Spec-Kit-CLI und ein Dateisystem
mit harten Links. Die Reparatur sperrt den Git-Index beim Schreiben. Die Vorschau
prüft die Archive und zeigt die geplanten Ersetzungen. Der Schreibmodus baut
einen separaten Kandidaten auf. Er ersetzt die verwalteten Preset-Dateien
einschließlich der Registry und aktualisiert generierte Agentenbefehle.
Eine unterbrochene Reparatur erfordert eine manuelle Prüfung der Sicherung
unter `.specify/.preset-repair`. Fehlende bisherige Agentenbefehle oder geänderte Ausführungsrechte gegenüber
den ZIPs (POSIX) sperren den Ersatz. Keine direkte Host-Reparatur von Sandbox-Zielen.

In the complete Level 0 source checkout, `--offline-dir` with `--force` checks
15 local ZIPs (`<id>.zip`) against the matrix and source lock. Start with
`--check-only`. On drift, preview with `--dry-run`, apply only after approval,
then check again. PowerShell 7 uses `-CheckOnly`, `-OfflineDir`, `-Force`
and `-WhatIf`. A clean Git tree on a branch, Python 3, the Spec Kit CLI and a filesystem
with hard links are required. Repair locks the Git index while publishing.
Preview checks archives and lists replacements. Apply builds a separate
candidate before replacing managed preset files including the registry and
updating generated agent commands. After interruption, review the backup in
`.specify/.preset-repair` manually. Loss of prior agent registrations or executable modes differing from the ZIPs
(POSIX) blocks replacement. Never repair sandbox targets on the host.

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

## Pilot 16

**Optionales 16er-Profil / Optional 16-preset profile**

Vom Wurzelordner des Level-0-Quellklons aus arbeiten. Benutze eine eigene
Git-Testkopie im Nachbarordner `pilot`, initialisiert mit Spec Kit 0.12.11,
und einem geprüften 15er-Ausgangsstand. Vorher Registry, Presets und
generierte Befehle außerhalb der Testkopie sichern. Die Vorschau darf
nur Security Scan Governance v0.2.1 mit Priorität 16 ergänzen. Bei Drift
der anderen 15 Einträge anhalten. Die Beispiele verändern keine Installation.

Start in the Level 0 source root. Use a separate Git copy in the sibling
directory `pilot`, initialized with Spec Kit 0.12.11 and a verified 15-preset
baseline. Save the registry, presets and commands outside the pilot first.
Expect only Security Scan Governance v0.2.1 at priority 16 in the preview.
Stop on any other drift. The examples below are read-only.

### PowerShell 7

```powershell
$matrix = 'scripts/config/spec-kit-security-scan-governance-presets.json'
$installer = './scripts/install-spec-kit-governance-presets.ps1'
& $installer -Repo ../pilot -CheckOnly
& $installer -Repo ../pilot -PresetConfig $matrix -WhatIf
```

### Bash

```bash
matrix=scripts/config/spec-kit-security-scan-governance-presets.json
installer=scripts/install-spec-kit-governance-presets.sh
bash "$installer" --repo ../pilot --check-only
bash "$installer" --repo ../pilot --preset-config "$matrix" --dry-run
```

Nur im freigegebenen Pilot die letzte Zeile ohne Vorschauoption ausführen.
Danach mit derselben Matrix und `-CheckOnly` oder `--check-only` prüfen.
Erwartet werden genau 16 Einträge. `speckit.security-scan-status` liest den Stand,
`speckit.security-scan` erstellt den Auftrag und `speckit.security-scan-review`
wertet unabhängig bestätigte Berichte aus. Nur ein aktuelles `Pass` erlaubt
die abhängige Übergabe. Das Projekt verantwortet Quellen und Ausführung.
[Bedienung und Grenzen](https://github.com/hindermath/spec-kit-preset-security-scan-governance/blob/v0.2.1/docs/guide.md).
Der Pilot bleibt bis zur persönlichen Abnahme erhalten.

**Agenten prüfen.** Wechsle im Terminal in den Stamm der Pilotkopie.
Führe dort die folgenden Tests aus. Sie prüfen für jeden Agenten auch den
Kern sowie beide Ergänzungen von `plan` und `implement`. Bei einem
Platzhalter `{CORE_TEMPLATE}` in Claude die oben beschriebene Neuerzeugung
für den betroffenen Skill ausführen und erneut prüfen. Die vollständige
Prüfung der 15er-Installationsbindung läuft im unveränderten Quellklon.
Ihre Registry-Prüfsumme darf nicht an den Pilot angepasst werden.

**Check agents.** From the pilot root run the following tests. For each
agent, check the core and both contributions to `plan` and `implement`.
If Claude contains an unresolved `{CORE_TEMPLATE}`, regenerate the affected
skill as documented above and repeat the checks. Run the full 15-preset
installation lock check in the unchanged source checkout. Keep its registry
digest unchanged.

```text
python3 -B scripts/tests/test_spec_kit_agent_surface_parity.py -k pilot -k single_owner -k composed_governance -k registered_commands -k scan_wrapper
```

**Rückkehr zu 15.** Sichere vor der Installation die vollständigen Ordner
`.specify`, `.agents`, `.claude`, `.github`, `.opencode` und weitere aktive
Agentenordner. Verwende eine zweite Testkopie. Der Befehl
`specify preset remove security-scan-governance` allein genügt mit CLI
0.12.11 nicht. Er kann den Implementierungs-Skill entfernen, andere
Befehle ändern und Scan-Skills zurücklassen. Bei eigenen Änderungen
anhalten. Bewahre die betroffenen Ordner separat auf und stelle die
gesicherten Ordner vollständig in leeren Zielpfaden wieder her. Prüfe
Dateiliste und Inhalte auf Gleichheit. Wiederhole die erste Prüfung ohne
Pilotmatrix und erwarte 15 Einträge. Behalte den Pilot bis zur Abnahme.

Only in the authorized pilot, rerun the last command without its preview
flag. Then select the same matrix and use `-CheckOnly` or `--check-only`.
Expect exactly 16 entries. The status command reads the current state,
the request prepares the subject and review evaluates independently approved
evidence. Only a current Pass permits dependent handoff. The project owns
sources and execution. Retain the pilot until personal acceptance.

**Return to 15.** Before installation back up the complete `.specify`,
`.agents`, `.claude`, `.github`, `.opencode` and any other active agent
directories. Use a second test copy. With CLI 0.12.11, running
`specify preset remove security-scan-governance` alone may drop the
implementation skill, change other commands and leave scan skills behind.
Stop if there are unrelated edits. Set the affected directories aside and
restore the full backups into empty destinations. Verify identical file
lists and contents. Repeat the initial check without the pilot matrix
and expect 15 entries. Keep the pilot until personal acceptance.
