# Persönliche Abnahme und Ablage / Personal acceptance and storage

## Deutsch

Für jeden Lauf A–D gilt nach dem letzten Feature ein **verbindlicher Halt zur persönlichen Abnahme**. Plane die Ablage vor dem Start im [Auftrag](maintainer-order-template.md). Der Maintainer dokumentiert die Entscheidungen im [Gesamtbericht](run-report-template.md).

### Wo liegen die Ergebnisse?

Ermittle auf dem Host im echten Benutzerkonto vor dem Wechsel ins Test-HOME den Dokumente-Ordner. Verwende darin `Preset-E2E-Berichte/<Run-ID>/Gesamtbericht.md`. Jede Run-ID bekommt einen eigenen Ordner. Ein gemeinsamer Bericht für gleichzeitig beauftragte Szenarien führt die beteiligten IDs und getrennten Ergebnisse auf.

| Host | Bevorzugte Ablage | Beispiel im Dateimanager |
|---|---|---|
| macOS | Persönlicher Ordner `~/Documents`, bevorzugt in [iCloud Drive](https://support.apple.com/de-de/109344), wenn „Schreibtisch und Dokumente“ bereits aktiv ist | Finder → iCloud Drive → Dokumente → Preset-E2E-Berichte |
| Windows | Öffne im Explorer den Ordner Dokumente und kopiere seinen vollständigen Pfad. Prüfe ihn mit `Get-Item -LiteralPath` in PowerShell 7. Berücksichtige eine bestehende Umleitung zu OneDrive. | Explorer → Dokumente → Preset-E2E-Berichte |
| Linux | Bash · `xdg-user-dir DOCUMENTS` für den [konfigurierten Dokumente-Ordner](https://manpages.ubuntu.com/manpages/noble/man1/xdg-user-dir.1.html) verwenden | Dateien → Dokumente oder Documents → Preset-E2E-Berichte |

Prüfe den absoluten, beschreibbaren Zielordner außerhalb des Testbereichs. Fehlt die Zuordnung, liefert sie nur das Home-Verzeichnis oder fehlt `xdg-user-dir`, prüfe zuerst `~/Dokumente` und `~/Documents` (unter Windows `$HOME\Documents`). Bei mehreren möglichen oder fehlenden Zielen den Ablageort klären. Für Sandbox-Läufe nur die genehmigte Übergabe zum Host nutzen. Keine Synchronisation einrichten oder umstellen. Den tatsächlichen Pfad ausgeben. Ein lokaler Dateinachweis belegt keinen abgeschlossenen Cloud-Abgleich.

Nur geprüfte Übergabedateien dort ablegen. Test-HOME, Zugangsdaten, Anmeldeprofile, private Agentendaten und Rohprotokolle bleiben außerhalb synchronisierter Ordner.

### Wann geht es weiter?

1. **Übergeben.** Erst nach allen Features alle vereinbarten Programme, PDFs, `QuickStart.md`, den [Lernteil mit Übungskopie und Lösungen](../../programming-handbooks.md) und den Bericht bereitstellen. In einer frischen Shell aus dem Benutzerordner testen, PowerShell 7 zuerst mit [PS-01](shell-examples.md#ps-01). Absolute Pfade, Start und Beenden nennen. Die Paket- und PDF-Prüfsummen festhalten. In C/D den Stand bei Übergabe und die [Dienstprüfung vor dem Start](shell-examples.md#service-check) je Sprachpfad angeben.
2. **Warten.** Die prüfende Person probiert die Ergebnisse aus und meldet ihre Beobachtungen. Das [Lernprüfblatt](learner-review-template.md) hilft dabei. Bis zur ausdrücklichen Abnahme bleiben Arbeitsstände und Pakete erhalten. Technischer Erfolg, Zeitablauf und geschlossene Terminals reichen dafür nicht. Bei Änderungswünschen den betroffenen Stand korrigieren, erneut prüfen und erneut vorlegen.
3. **Abnahme erfassen.** Person, Datum, Szenario, Sprachpfade und geprüfte Fassung mit der jeweiligen Entscheidung festhalten. Nur ausdrücklich abgenommene Teile abschließen. Ausgelassene Einzelprüfungen, insbesondere zu Hilfsmitteln, bleiben offen. Erst jetzt Rückmeldungen auswerten und den Abschlussbericht fertigstellen. Veröffentlichung und Löschung benötigen jeweils einen eigenen Auftrag.
   Prüfe im Bericht vor der Bereinigung auch die [Laufstatistik](../../spec-kit-runs/README.md#field-runs).
   Gleiche alle gestarteten Features mit den Belegen ab. Führe `CollectField` und
   `Render` im Level-0-Quellklon aus und prüfe die Summen. Bei Widersprüchen
   Quellen erhalten. Die Statistik gibt weder Veröffentlichung noch Löschung frei.
4. **Aufbewahrung klären.** Ohne gezielten Löschauftrag alles erhalten. Vor dem Löschen die genauen Testpfade und die im Berichtsordner zu entfernenden Dateien festlegen. Bei synchronisierten Ordnern auf die Wirkung auf anderen Geräten hinweisen. Bei „nur Gesamtbericht“ zuerst alle wesentlichen Nachweise, Versionsstände und Prüfsummen in den Bericht übernehmen. Verweise auf wegfallende Dateien durch Klartext ersetzen und Befehle als historische Beispiele kennzeichnen.
5. **Kontrollieren.** Bericht erneut einlesen und mit dem vorgesehenen Inhalt vergleichen. Geschützte Home-Dateien und Registry vor und nach der freigegebenen Bereinigung mit dem Ausgangsstand abgleichen. Nur eindeutig zugeordnete Ressourcen des Laufs entfernen. Bei Abweichungen anhalten. Im Bericht den tatsächlichen Restbestand und die Grenzen der erneuten Prüfung vermerken. Zum Abschluss den vollständigen Berichtspfad nennen.

## English

Every A–D run **must pause for personal acceptance** after the last feature. Plan storage in the [request](maintainer-order-template.md) before starting. The maintainer records decisions in the [report](run-report-template.md).

### Where are the results?

Resolve the host user's Documents folder before switching to the test HOME. Use `Preset-E2E-Berichte/<Run-ID>/Gesamtbericht.md` beneath it. Give each run ID its own folder. A combined report for jointly requested concurrent scenarios lists their IDs and separate outcomes.

| Host | Preferred location | File manager example |
|---|---|---|
| macOS | Personal `~/Documents`, preferably in [iCloud Drive](https://support.apple.com/en-us/109344) when Desktop and Documents is already enabled | Finder → iCloud Drive → Documents → Preset-E2E-Berichte |
| Windows | Open Documents in Explorer and copy its full path. Verify it with `Get-Item -LiteralPath` in PowerShell 7. Respect existing redirection to OneDrive. | Explorer → Documents → Preset-E2E-Berichte |
| Linux | In Bash use `xdg-user-dir DOCUMENTS` for the [configured Documents directory](https://manpages.ubuntu.com/manpages/noble/man1/xdg-user-dir.1.html) | Files → Documents or Dokumente → Preset-E2E-Berichte |

Verify an absolute writable destination outside the test area. If resolution fails, returns the home directory itself or `xdg-user-dir` is missing, check `~/Dokumente` and `~/Documents` first (`$HOME\Documents` on Windows). Clarify missing or ambiguous destinations. For sandbox runs use only the approved transfer to the host. Leave sync settings unchanged. Print the actual path. Local file checks cannot confirm cloud sync.

Place only reviewed handoff files there. Keep test homes, credentials, login profiles, private agent data and raw logs outside synced folders.

### When can work continue?

1. **Hand over.** After all features, provide the agreed programs, PDFs, `QuickStart.md`, the [practice section with its source copy and answers](../../programming-handbooks.md#english) and the report. Test from the user folder in a fresh shell, PowerShell 7 first with [PS-01](shell-examples.md#ps-01). Give absolute paths, startup and exit instructions. Record package and PDF digests. In C/D state the service status at handover and the [check before startup](shell-examples.md#service-check) for each track.
2. **Wait.** The reviewer tries the results and gives feedback using the [learner review sheet](learner-review-template.md) as a guide. Retain workspaces and packages until explicit acceptance. Technical success, elapsed time and closed terminals are insufficient. Fix requested changes, retest the affected scope and present the revised edition again.
3. **Record acceptance.** Capture reviewer, date, scenarios, language tracks, exact revision and decision. Close only explicitly accepted parts. Untested details, including assistive technology, remain open. Now evaluate feedback and finish the report. Publication and deletion each require a separate request.
   Before cleanup, reconcile [run counts](../../spec-kit-runs/README.md#field-runs)
   against evidence for every started feature. Run `CollectField` and `Render`
   in the Level 0 source checkout and verify totals. Preserve sources on conflicts.
   Statistics never authorize publishing or deletion.
4. **Agree on retention.** Keep everything without a targeted deletion request. Identify exact test paths and handoff files to remove. Explain the effect on other devices for synced folders. For report-only retention, first embed essential evidence, versions and digests. Replace links to departing files with plain text and label historical commands.
5. **Verify.** Read the report back and compare the intended content. Verify protected home files and registry against the original digests before and after authorized cleanup. Remove only resources belonging to this run. Stop on discrepancies. Record actual retained files and limits on rechecking. Give the full report path at closeout.

## Kopierprüfung / Copy test

DE: Prüfe jede gerenderte Seite visuell und jede kopierbare Befehlszeile gegen
die freigegebene Quelle. Starte aus dem Benutzerordner pro Sprache und Shell
eine frische Sitzung. Prüfe bei jedem Programm Start, Ergebnis, Fehler,
Korrektur und Rückkehr. Protokolliere Seiten, Links, Befehle und Sitzungen mit
Soll- und Ist-Anzahl, Status und Beleg. Fehlende, doppelte, umgebrochene oder
übersprungene Beispiele vor Abnahme korrigieren und erneut aus dem PDF testen.

EN: Inspect every rendered page visually and compare each copyable command
against the approved source. Open a fresh session from the user folder per
language and shell. Check startup, result, error, correction and exit for
every program. Record expected and observed page, link, command and session
counts with status and evidence. Fix missing, duplicate, broken or skipped
examples before acceptance and repeat from the final PDF.
