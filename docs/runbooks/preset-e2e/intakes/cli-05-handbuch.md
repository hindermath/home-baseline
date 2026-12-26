# Vorlage 5 · CLI, Dialog und TUI / Template 5 · CLI, dialogue and TUI

**Status:** Inaktive Vorlage. Erst nach belegtem Abschluss der TUI instanziieren und prüfen.

**EN status:** Inactive template. Instantiate and review it only after the TUI has a proven completion.

## Deutsch

**Auftrag:** Schreibe eine versionierte, textorientierte Anleitung für CLI, Dialog und TUI. Erzeuge daraus ein Handbuch als PDF. Erkläre Installation, Aufruf, Grundrechenarten, Fehler, Tests und Tastaturbedienung für Menschen ohne Spec-Kit-Vorkenntnisse. Der vollständige deutsche Teil steht vor dem gleichwertigen englischen Teil; beide sind ungefähr CEFR B2.

**Start aus dem Abnahmepaket:** Zeige auf der ersten Seite jeder Sprache zuerst PowerShell 7 (`pwsh`), auf macOS und Linux danach Bash als eigene Alternative. Gib den konkreten Ordnerwechsel vom Benutzerordner, die Pfad- und Dateiprüfung, Start, Beispiel mit Sollwert und Beenden an. Rufe Startdateien als Ganzes auf. Trenne Entwicklerbefehle vom Einstieg. Prüfe die aus dem fertigen PDF kopierten Befehle mit dem tatsächlich übergebenen Paket in jeder gezeigten Shell.

Verwende für den zeilenweisen Terminaldialog den Namen `calc-dlg` (bei .NET `calc-dlg.dll`). Gleiche Paket, Startdatei, Schnellstart und PDF mit dem gebauten Programm ab. Zeige dieselbe Rechnung in allen drei Programmen. Zeige den einmaligen Aufruf mit Argumenten und den interaktiven Dialog mit Eingabereihenfolge, Wiederholung und Beenden. Erkläre beim Formular `calc-tui` (bei .NET `calc-tui.dll`) Fokuswechsel, Auswahl, Berechnen, Fehlerkorrektur, Zurücksetzen und Beenden. Benenne jeweils Datei, Startordner und Zweck.

**Abnahme:** Quelltext und PDF beschreiben denselben geprüften Stand. Prüfe im PDF Struktur, Dokumentsprache, Überschriften, Lesereihenfolge, Links und Textalternativen. Dokumentiere automatische und praktische A11Y-Prüfungen getrennt, einschließlich nicht geprüfter Kriterien. Gib keine pauschale WCAG-2.2-AA-Konformität ohne entsprechenden Nachweis an.

**Abhängigkeit:** Bindend nach CLI-Vorlage 4 ([TUI](cli-04-tui.md)). Abschluss der Serie.

## English

**Request:** Write a versioned text-first guide for CLI, dialogue and TUI and generate a PDF handbook from it. Explain setup, invocation, operations, errors, tests and keyboard use to people without Spec Kit experience. Complete German comes before equivalent English; both target about CEFR B2.

**Start from the acceptance package:** On the first page of each language, show PowerShell 7 (`pwsh`) first and a separate Bash alternative on macOS and Linux. Give the exact folder change from the home folder, path and file checks, launch, example with expected output and exit. Run launcher files as a whole. Separate developer commands from startup. Test commands copied from the final PDF against the actual delivery package in every documented shell.

For a line-based terminal dialogue use `calc-dlg` (`calc-dlg.dll` in .NET). Check the package, launcher, quick start and PDF against the built program. Use the same calculation to explain all three programs. Show a single invocation with arguments and an interactive dialogue with input order, repeat and exit. For the `calc-tui` form (`calc-tui.dll` in .NET), cover focus changes, selection, calculation, error correction, reset and exit. Give the file name, launch folder and purpose of each.

**Acceptance:** Source and PDF describe the same tested revision. Check PDF structure, language, headings, reading order, links and text alternatives. Record automated and practical accessibility reviews separately, including untested criteria. Do not claim overall WCAG 2.2 AA conformance without supporting evidence.

**Dependency:** Binding after CLI template 4 ([TUI](cli-04-tui.md)). This closes the series.
