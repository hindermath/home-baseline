# Vorlage 4: Web-Handbuch / Template 4: Web handbook

**Status:** Inaktive Vorlage. Erst nach belegtem Abschluss der Weboberfläche instanziieren und prüfen.

**EN status:** Inactive template. Instantiate and review it only after the web UI has a proven completion.

## Deutsch

Binde den [Rechnervertrag](../calculator-contract.md#deutsch) mit Katalog-Hash, Z01–Z13 und E01–E17. Prüfe Division durch null und Korrektur auch bei der Übergabe.

**Auftrag:** Schreibe eine versionierte, textorientierte Anleitung für lokalen Start, HTTP-Vertrag, Weboberfläche, Fehler, Tests und Tastaturbedienung. Erzeuge daraus ein PDF-Handbuch. Der vollständige deutsche Teil steht vor dem gleichwertigen englischen Teil; beide sind ungefähr CEFR B2 und erklären Fachbegriffe beim ersten Auftreten.

**[PS-01](../shell-examples.md#ps-01)** · Verwende in allen PowerShell-Beispielen
ausschließlich ausgeschriebene Cmdlets. Nutze `Get-FileHash` für Prüfsummen
und `Start-Process` zum Programmstart. Prüfe jeden Befehlsnamen und beide
Sprachfassungen vor der Übergabe.

**Startort** · Prüfe den [Rechnernamen](../shell-examples.md#host-check)
  vor dem Ordnerwechsel und nach jedem Umgebungswechsel. Nenne in privaten
  Anleitungen den geprüften Namen. Zeige bei hilfreichen Abläufen eine
  [Mermaid-Grafik mit Textalternative](../../../documentation-style.md#grafiken-und-erstellung).

**Prüfweg vor dem Start** · Beginne jede Sprache in PDF, QuickStart und Web mit Voraussetzungen, Prüfschritten, Sollwerten und Abbruch bei Abweichungen. Prüfe vor jedem Dienststart auch die Zuordnung des Ports nach HTTP-01. Trenne HTTP-Status, Antwortinhalt und Rückgabecode des aufrufenden Programms.

**Start aus dem Abnahmepaket** · Zeige danach PowerShell 7 (`pwsh`) zuerst, auf macOS und Linux zusätzlich Bash. Beschrifte jeden Kopierblock mit genau einer Shell. Trenne gemeinsame Bedienhinweise und Programmeingaben davon. Gib den konkreten Ordnerwechsel vom Benutzerordner, die Pfad- und Dateiprüfung, Start, Beispiel mit Sollwert und Beenden an. Rufe Startdateien als Ganzes auf. Trenne Entwicklerbefehle vom Einstieg. Prüfe die aus dem fertigen PDF kopierten Befehle mit dem tatsächlich übergebenen Paket in jeder gezeigten Shell.

**HTTP-01 (C/D)**. Zeige in Schnellstart und PDF die [Dienstprüfung](../shell-examples.md#service-check). Prüfe je Sprachpfad Host-Adresse, Antwort und Paket am Port. Zeige alle drei Wege mit Sollwerten. Vorhandene Instanz nutzen, bei abgelehnter Verbindung und freiem Port einmal starten und erneut prüfen oder bei Unklarheit anhalten.

Zeige im API-Abschnitt zuerst einen vollständigen Aufruf mit `Invoke-WebRequest` in PowerShell 7 und danach gleichwertige Aufrufe mit curl in Bash. Beschreibe das zweite Terminal, den benötigten Ordner und den geprüften Host-Port auch ohne neue Startmeldung. Prüfe Erfolg, Eingabefehler und Korrektur mit denselben Daten. Zeige in jeder Shell HTTP-Status und Antwortinhalt und prüfe beides mit den aus dem fertigen PDF kopierten Befehlen.

### Geführte Übung

Benenne die [Tastaturübung](../../../programming-handbooks.md#tastaturübungen-schritt-für-schritt)
nach ihrem Ziel, etwa „Mit der Tastatur rechnen und einen Fehler korrigieren“.
Erkläre zuerst die sichtbaren Feldnamen, den Startfokus und die Tasten.
Zeige nacheinander und gleichzeitig gedrückte Tasten eindeutig. Prüfe
nach jedem Schritt den Fokus und die erwartete Rückmeldung im Browser.

**PDF-01** · Führe in beiden Sprachen in Quelle, Schnellstart und PDF durch
Browser und HTTP. Schreibe zu jedem Schritt, was zu tun ist, was erscheint
und wie es weitergeht. Beginne mit `1 ÷ 2`. Erwarte `0.5` oder die angezeigte
lokale Schreibweise. Erzeuge eine Division durch null. Beschreibe das Feld,
die Meldung und das Löschen des alten Ergebnisses. Korrigiere den Teiler auf
`2` und prüfe das neue Ergebnis. Nutze in C die [WebCalc-Folge](../scenario-c-webcalc.md).
Verwende für die zugehörigen HTTP-Anfragen dieselben Werte. Zeige jeweils
Status (`200 → 400 → 200`) und Antwort. Erkläre das Beenden nur des selbst gestarteten Dienstes
und die Rückkehr zur Shell. Spiele die Übung aus jeder Sprachfassung des
fertigen PDFs am Paket durch und vergleiche die beobachteten Ergebnisse.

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

**Abhängigkeit:** Bindend nach Web-Vorlage 3; Abschluss der Serie.

## English

Bind the [calculator contract](../calculator-contract.md#english) with catalog digest, Z01–Z13 and E01–E17. Check division by zero and recovery at handoff too.

**Request:** Write a versioned text-first guide for local startup, HTTP contract, web UI, errors, tests and keyboard use. Generate a PDF handbook from it. Complete German comes before equivalent English; both target about CEFR B2 and explain terms on first use.

**[PS-01](../shell-examples.md#ps-01)** · Use only fully spelled out cmdlets
in all PowerShell examples. Use `Get-FileHash` for checksums and `Start-Process`
to launch programs. Check every command name and both language editions
before handoff.

**Where to start** · Check the [computer name](../shell-examples.md#host-check)
  before changing folders and after switching environments. Include the
  verified name in private guides. When it clarifies a workflow, include a
  [Mermaid diagram with equivalent text](../../../documentation-style.md#diagrams-and-publishing).

**Checks before starting** · Begin each language in the PDF, QuickStart and web guide with prerequisites, checks, expected values and when to stop on a mismatch. Before any service launch also check port ownership under HTTP-01. Distinguish HTTP status, response body and the calling program’s exit code.

**Start from the acceptance package** · Next show PowerShell 7 (`pwsh`) first and also Bash on macOS and Linux. Label each copyable block for exactly one shell. Keep shared instructions and program input separate. Give the exact folder change from the home folder, path and file checks, launch, example with expected output and exit. Run launcher files as a whole. Separate developer commands from startup. Test commands copied from the final PDF against the actual delivery package in every documented shell.

**HTTP-01 (C/D)**. Include the [service check](../shell-examples.md#service-check) in the quick start and PDF. Check host address, response and package on the port per language track. Give expected results for all three paths. Reuse a matching instance, start once and recheck after a refused connection and a confirmed free port, or pause if unsure.

In the API section, show a complete PowerShell 7 example using `Invoke-WebRequest` first, then equivalent curl commands in Bash. Explain the second terminal, working folder and the verified host port even without a new startup message. Cover success, invalid input and correction with the same data. Display and verify HTTP status and body in both shells using commands copied from the final PDF.

### Guided exercise

Name the [keyboard exercise](../../../programming-handbooks.md#keyboard-exercises-step-by-step)
by its goal, such as “Calculate and correct an error using the keyboard”.
First explain the visible field labels, initial focus and keys. Distinguish
keys pressed in order from keys held together. Check focus and expected
feedback in the browser after each step.

**PDF-01** · In both languages, guide readers through the browser and HTTP
in the source, quick start and PDF. For each step give the action, expected
response and next step. Start with `1 ÷ 2`. Expect `0.5` or its local display
format. Divide by zero. Describe the affected field, message and removal
of the previous result. Change the divisor to `2` and check the new result.
For C use the [WebCalc sequence](../scenario-c-webcalc.md).
Use the same numbers for the corresponding HTTP requests. Show each status
(`200 → 400 → 200`) and response body. Explain how to stop only your own instance and
return to the shell. Follow the exercise in both language versions of the
final PDF against the package and compare observed results.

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

**Dependency:** Binding after web template 3; closes the series.
