# Vorlage 5 · CLI, Dialog und TUI / Template 5 · CLI, dialogue and TUI

**Status:** Inaktive Vorlage. Erst nach belegtem Abschluss der TUI instanziieren und prüfen.

**EN status:** Inactive template. Instantiate and review it only after the TUI has a proven completion.

## Deutsch

Binde den [Rechnervertrag](../calculator-contract.md#deutsch) mit Katalog-Hash, Z01–Z13 und E01–E17. Prüfe Division durch null und Korrektur auch bei der Übergabe.

**Auftrag:** Schreibe eine versionierte, textorientierte Anleitung für CLI, Dialog und TUI. Erzeuge daraus ein Handbuch als PDF. Erkläre Installation, Aufruf, Grundrechenarten, Fehler, Tests und Tastaturbedienung für Menschen ohne Spec-Kit-Vorkenntnisse. Der vollständige deutsche Teil steht vor dem gleichwertigen englischen Teil; beide sind ungefähr CEFR B2.

**[PS-01](../shell-examples.md#ps-01)** · Verwende in allen PowerShell-Beispielen
ausschließlich ausgeschriebene Cmdlets. Nutze `Get-FileHash` für Prüfsummen
und `Start-Process` zum Programmstart. Prüfe jeden Befehlsnamen und beide
Sprachfassungen vor der Übergabe.

**Startort** · Prüfe den [Rechnernamen](../shell-examples.md#host-check)
  vor dem Ordnerwechsel und nach jedem Umgebungswechsel. Nenne in privaten
  Anleitungen den geprüften Namen. Zeige bei hilfreichen Abläufen eine
  [Mermaid-Grafik mit Textalternative](../../../documentation-style.md#grafiken-und-erstellung).

**Prüfweg vor dem Start** · Beginne jede Sprache in PDF, QuickStart und Web mit Voraussetzungen, Prüfschritten, Sollwerten und Abbruch bei Abweichungen. Auch `--help` ist ein Programmstart. Erkläre bei Fehler und Korrektur die Zahl für den Programmstatus getrennt von Ergebnis und Fehlerausgabe.

**Start aus dem Abnahmepaket** · Zeige danach PowerShell 7 (`pwsh`) zuerst, auf macOS und Linux zusätzlich Bash. Beschrifte jeden Kopierblock mit genau einer Shell. Trenne gemeinsame Bedienhinweise und Programmeingaben davon. Gib den konkreten Ordnerwechsel vom Benutzerordner, die Pfad- und Dateiprüfung, Start, Beispiel mit Sollwert und Beenden an. Rufe Startdateien als Ganzes auf. Trenne Entwicklerbefehle vom Einstieg. Prüfe die aus dem fertigen PDF kopierten Befehle mit dem tatsächlich übergebenen Paket in jeder gezeigten Shell.

Verwende für den zeilenweisen Terminaldialog den Namen `calc-dlg` (bei .NET `calc-dlg.dll`). Gleiche Paket, Startdatei, Schnellstart und PDF mit dem gebauten Programm ab. Zeige dieselbe Rechnung in allen drei Programmen. Zeige den einmaligen Aufruf mit Argumenten und den interaktiven Dialog mit Eingabereihenfolge, Wiederholung und Beenden. Erkläre beim Formular `calc-tui` (bei .NET `calc-tui.dll`) Fokuswechsel, Auswahl, Berechnen, Fehlerkorrektur, Zurücksetzen und Beenden. Benenne jeweils Datei, Startordner und Zweck.

### Geführte Übung

**PDF-01** · Beginne die Übung mit „So prüfst du alle drei Programme“.
Nutze je Programm eine eigene Überschrift. Zeige die folgenden Schritte
in Quelle, Schnellstart und PDF. Ordne jeder Eingabe das erwartete Ergebnis zu.

1. **`calc` – ein Aufruf pro Rechnung.** Zeige die Hilfe mit `calc --help`.
   Erkläre Zahl, Rechenart und zweite Zahl als drei getrennte Angaben.
   `calc 1 divide 2` ergibt `0.5`. `calc 6 divide 0` meldet Division durch null
   ohne Zahlenwert. Starte `calc 6 divide 2` erneut und erwarte `3`.
   Nach jeder Zeile wartet die Shell wieder auf einen Befehl.
   Nutze im Beispiel den echten Startbefehl des Pakets, etwa `./calc`.
2. **`calc-dlg` – eine Antwort pro Zeile.** Bestätige jeden Eintrag mit
   `Enter`. Die Folge `1 divide 2` ergibt `0.5`. Mit `n` beginnst du neu.
   Nach `6 divide 0` korrigierst du nur die zweite Zahl mit `2` und erhältst
   `3`. Mit `q` kehrst du zur Shell zurück.
3. **`calc-tui` – das Formular Schritt für Schritt bedienen und testen.**
   Beginne mit leeren Feldern, der gewählten Rechenart und dem Fokus im
   ersten Feld. Erkläre vor der ersten Folge die sichtbaren Feldnamen,
   die Fokusmarkierung und jede verwendete Taste. Nutze die Regeln für
   [Tastaturübungen](../../../programming-handbooks.md#tastaturübungen-schritt-für-schritt).
   Zeige die vollständige Folge in kurzen Schritten mit Fokus und Sollwert. Prüfe dieselben Rechnungen, `F2`, die Fehlermeldung
   ohne altes Ergebnis, Korrektur im zweiten Feld und `Esc`.

Beispiel für Java in B, sofern Pfeil links von Plus zu Teilen wechselt
und `Enter` in der Auswahl rechnet. Tippe die Ziffern ein. `Tab` geht vor,
`Shift+Tab` zurück (Umschalt halten und Tab drücken). `Left` bedeutet
Pfeil links. `Backspace` löscht links von der Schreibmarke. `F2` setzt
zurück, `Esc` beendet. Leerzeichen trennen die Schritte. Prüfe die Folge
mit jeder Umsetzung neu.

- `1 Tab 2 Tab Left Enter` ergibt `0.5`. `F2` leert das Formular.
- `6 Tab 0 Tab Left Tab Shift+Tab Enter` meldet den Fehler. Der Fokus liegt auf der zweiten Zahl.
- `Backspace 2 Enter` ergibt `3`. `F2 Esc` setzt zurück und beendet das Programm.

Erkläre anschließend Zahlenformat und Rundung. Gib nummerierte Selbsttests
mit Eingabe und Sollwert sowie Fehlerfälle mit genauer Korrektur an.
Erkläre, welche Fehler nur auf der Befehlszeile möglich sind.
Trenne Hinweise für die Entwicklung von der Übung.

Spiele beide Sprachfassungen aus dem fertigen PDF am Paket durch.
Vergleiche die Tasten mit [TUI-01](cli-04-tui.md#bedienung).
Prüfe, dass keine Tastenfolge abgeschnitten ist und jede Folge als Text
in der richtigen Reihenfolge gelesen werden kann.

### Lernteil für die Entwicklung

Übernimm den [verbindlichen Lernteil](../../../programming-handbooks.md)
für macOS, Windows und Linux/Ubuntu. Führe vom Schnellstart zu einer
eigenständigen Übungskopie in `Probe_<Sprachname>`. Erläutere jeden Schritt
ab dem ersten Ausbildungsjahr. Zeige vor dem Debuggen die Eingaben und
danach die beobachteten Werte. Verlinke ausführliche Editor- und
Debuggerhilfen für die Vertiefung. Plane je Sprache ein bis zwei Kernseiten mit
ein oder zwei kleinen Aufgaben, VS Code und Vim, Bauen oder Ausführen,
Fehlersuche mit Haltepunkt und Textausgabe sowie einer Gegenprobe.
Setze die Lösungen beider Sprachen ganz ans Ende.

Erkläre [Warnungen im Debugger](../../../programming-handbooks.md#warnungen-im-debugger-erklären)
beim zugehörigen Befehl. Kennzeichne die Ausgabe zum Lesen. Zeige, wie
man Start, bestätigten Haltepunkt, manuelle Unterbrechung und Programmende
unterscheidet. Nenne für jeden Fall den nächsten Schritt. Prüfe den Ablauf
in beiden Sprachfassungen am gewählten Werkzeug.

### Navigation und Satz

Beginne auf Seite 1 mit Titel, Sprachwahl und [verlinktem Inhaltsverzeichnis](../../../documentation-style.md#navigation-im-pdf).
Prüfe auf jeder Inhaltsseite direkt unter der ersten Überschrift die Links
„Deutsch“, „English“ und den Rücksprung zum Verzeichnis.

Nutze in beiden Sprachfassungen den [verbindlichen Satz](../../../../scripts/templates/documentation/handbook-style.typ).
Setze Text und Überschriften in New Computer Modern. Verwende für Befehle,
Code und Tastenfolgen DejaVu Sans Mono ohne Ligaturen.
Prüfe am fertigen PDF die eingebetteten Schriften und
Zeilenumbrüche. Befehle und Tastenfolgen müssen vollständig lesbar und
kopierbar bleiben. [Typst-Beispiel und Prüfung](../shell-examples.md#pdf-example)

**Abnahme:** Quelltext und PDF beschreiben denselben geprüften Stand. Prüfe im PDF Struktur, Dokumentsprache, Überschriften, Lesereihenfolge, Links und Textalternativen. Dokumentiere automatische und praktische A11Y-Prüfungen getrennt, einschließlich nicht geprüfter Kriterien. Gib keine pauschale WCAG-2.2-AA-Konformität ohne entsprechenden Nachweis an.

**Abhängigkeit:** Bindend nach CLI-Vorlage 4 ([TUI](cli-04-tui.md)). Abschluss der Serie.

## English

Bind the [calculator contract](../calculator-contract.md#english) with catalog digest, Z01–Z13 and E01–E17. Check division by zero and recovery at handoff too.

**Request:** Write a versioned text-first guide for CLI, dialogue and TUI and generate a PDF handbook from it. Explain setup, invocation, operations, errors, tests and keyboard use to people without Spec Kit experience. Complete German comes before equivalent English; both target about CEFR B2.

**[PS-01](../shell-examples.md#ps-01)** · Use only fully spelled out cmdlets
in all PowerShell examples. Use `Get-FileHash` for checksums and `Start-Process`
to launch programs. Check every command name and both language editions
before handoff.

**Where to start** · Check the [computer name](../shell-examples.md#host-check)
  before changing folders and after switching environments. Include the
  verified name in private guides. When it clarifies a workflow, include a
  [Mermaid diagram with equivalent text](../../../documentation-style.md#diagrams-and-publishing).

**Checks before starting** · Begin each language in the PDF, QuickStart and web guide with prerequisites, checks, expected values and when to stop on a mismatch. Even `--help` launches the program. For errors and corrections, explain the numeric exit code separately from the result and diagnostic output.

**Start from the acceptance package** · Next show PowerShell 7 (`pwsh`) first and also Bash on macOS and Linux. Label each copyable block for exactly one shell. Keep shared instructions and program input separate. Give the exact folder change from the home folder, path and file checks, launch, example with expected output and exit. Run launcher files as a whole. Separate developer commands from startup. Test commands copied from the final PDF against the actual delivery package in every documented shell.

For a line-based terminal dialogue use `calc-dlg` (`calc-dlg.dll` in .NET). Check the package, launcher, quick start and PDF against the built program. Use the same calculation to explain all three programs. Show a single invocation with arguments and an interactive dialogue with input order, repeat and exit. For the `calc-tui` form (`calc-tui.dll` in .NET), cover focus changes, selection, calculation, error correction, reset and exit. Give the file name, launch folder and purpose of each.

### Guided exercise

**PDF-01** · Start with “How to test all three programs”. Give each program
its own heading. Include the steps in the source, quick start and PDF.
Pair each input with its expected outcome.

1. **`calc` – one command per calculation.** Show `calc --help`.
   Explain the two numbers and the operation between them as three separate
   arguments. `calc 1 divide 2` gives `0.5`. `calc 6 divide 0` reports division
   by zero with no number. Run `calc 6 divide 2` and expect `3`. The shell
   is ready after each command. Use the actual launcher, such as `./calc`.
2. **`calc-dlg` – one answer per line.** Press `Enter` after each item.
   `1 divide 2` gives `0.5`. Start again with `n`. After `6 divide 0`
   change only the second number to `2` and expect `3`. Use `q` to exit.
3. **`calc-tui` – how to use and test the form step by step.**
   Start with empty fields, the selected operation and focus in the first
   field. Explain visible labels, the focus marker and each key before the
   first sequence. Follow the [keyboard exercise guide](../../../programming-handbooks.md#keyboard-exercises-step-by-step).
   Show the full sequence in short steps with focus and expected results. Check the same calculations, `F2`, the error with no
   previous result, correction in the second field and `Esc`.

Example from Java in B, where Left moves from addition to division and
`Enter` calculates from the selector. Type the digits. `Tab` moves forward.
`Shift+Tab` moves back (hold Shift and press Tab). `Left` means left arrow.
`Backspace` deletes to the left of the cursor. `F2` resets and `Esc` exits.
Spaces separate steps. Verify the sequence for each implementation.

- `1 Tab 2 Tab Left Enter` gives `0.5`. `F2` clears the form.
- `6 Tab 0 Tab Left Tab Shift+Tab Enter` shows the error. Focus returns to the second number.
- `Backspace 2 Enter` gives `3`. `F2 Esc` resets the form and exits.

Then explain number format and rounding. Provide numbered self-checks with
inputs and expected values, plus errors and precise corrections. Explain
which errors are specific to the command line. Keep developer notes separate.

Follow both language versions of the final PDF using the package. Compare
keys with [TUI-01](cli-04-tui.md#interaction). Check that every key sequence
is readable as text in order and fits on the page without clipping.

### Development practice

Include the [required practice section](../../../programming-handbooks.md#english)
for macOS, Windows and Linux/Ubuntu. Link from the quick start to a
self-contained copy in `Probe_<language>`. Explain each step for first-year
apprentices and beyond. Show the inputs before debugging and the observed
values afterwards. Link to detailed editor and debugger guides for further
study. Allow one or two core pages per language with
one or two small tasks, VS Code and Vim, building or running, debugging
with a breakpoint and text output, and a second check. Put the answers
for both languages at the very end.

Explain [debugger warnings](../../../programming-handbooks.md#explain-debugger-warnings)
next to the relevant command. Label sample output for reading. Show how
to distinguish launch, a confirmed breakpoint hit, manual interruption
and program exit. Give the next step for each case. Test both language
versions with the selected tool.

### Navigation and layout

Start page 1 with the title, language links and [linked contents](../../../documentation-style.md#pdf-navigation).
On each content page, check the “Deutsch”, “English” and contents links
directly below the first heading.

Apply the [required style](../../../../scripts/templates/documentation/handbook-style.typ) in both languages.
Use New Computer Modern for body text and headings. Set commands, code
and key sequences in DejaVu Sans Mono with ligatures disabled.
Check embedded fonts and line breaks in the final PDF. Commands and key
sequences must remain fully readable and copyable.
[Typst example and checks](../shell-examples.md#pdf-example)

**Acceptance:** Source and PDF describe the same tested revision. Check PDF structure, language, headings, reading order, links and text alternatives. Record automated and practical accessibility reviews separately, including untested criteria. Do not claim overall WCAG 2.2 AA conformance without supporting evidence.

**Dependency:** Binding after CLI template 4 ([TUI](cli-04-tui.md)). This closes the series.
