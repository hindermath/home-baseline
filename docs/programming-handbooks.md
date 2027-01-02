# Lernteil für Programmierhandbücher / Practice section for programming handbooks

[Deutsch](#deutsch) · [English](#english)

## Deutsch

**Jedes neue oder neu aufgelegte Programmierhandbuch auf Level 0, 1 und 2
enthält einen Lernteil für macOS, Windows und Linux/Ubuntu.** Das gilt für
alle Programmiersprachen und alle angebotenen Formate, auch Markdown, PDF
und Web. Grundlage ist der persönlich abgenommene Swift-Lernteil aus
Feldtest B. Das Projektteam passt die [Vorlage](../scripts/templates/documentation/programming-practice.md)
an den eigenen Quellcode an. Archivierte Fassungen bleiben erhalten.

### Prüfweg vor dem Start

Beginne jede Sprachfassung mit den Voraussetzungen. Zeige für den Rechner,
den Arbeitsordner, die Laufzeit und die Dateien jeweils den Prüfschritt,
den erwarteten Wert und die Hilfe bei Abweichungen. Bei einem Fehler
anhalten, korrigieren und erneut prüfen. Erst dann darf der erste Aufruf
folgen, auch bei `--help`. Verlinke die Prüfschritte von jedem Direkteinstieg.
Stelle nötige Vergleichswerte in jeder Ausgabe bereit.

Führe in PDF, QuickStart und Web jeweils von der Prüfung über die Wahl der
Shell zum Start, zur Übung und zur Fehlerkorrektur. Schließe Selbsttests
und Lernteil an. Zeige unter jeder Shell-Überschrift nur deren Befehle,
PowerShell 7 zuerst, Bash gesondert. Erkläre Eingaben im Programm separat.
Unterscheide Ergebnis, Fehlerausgabe und den Rückgabecode, die Zahl für
den Abschluss des Programms. Prüfe die Reihenfolge und die kopierten
Befehle in jeder fertigen Ausgabe und in beiden Sprachen.

### Tastaturübungen Schritt für Schritt

Benenne die Tätigkeit in der Überschrift, etwa „Das Formular Schritt für
Schritt bedienen und testen“. Die Zahl der Eingaben sagt wenig über die
Aufgabe aus. Beschreibe zuerst, was auf dem Bildschirm steht. Erkläre den
Fokus, also die Stelle, an der die nächste Eingabe wirkt. Nutze die im
Programm sichtbaren Feldnamen und erkläre die verwendeten Tasten.

Zeige, welche Tasten man nacheinander drückt und welche man zusammen hält.
Bei `Shift+Tab` hältst du die Umschalttaste und drückst einmal Tab.
`Tab Tab` bedeutet zweimal nacheinander Tab. Leerzeichen trennen hier
Schritte. Nenne eine tatsächlich einzugebende Leertaste ausdrücklich.
Gliedere die Übung in kurze Schritte mit erwarteter Wirkung, Fehlerkorrektur
und Rückweg. Prüfe die Folge aus jeder Ausgabe am gelieferten Programm.

### Was lernen die Leserinnen und Leser?

Schreibe für alle [vier IT-Ausbildungsberufe und vier Fachrichtungen](documentation-style.md#auf-welchem-rechner-beginne-ich)
ab dem ersten Jahr. Erkläre Fachwörter beim ersten Gebrauch. Nutze etwa
CEFR B2. Stelle Deutsch vor die gleichwertige englische Fassung. Plane
**ein bis zwei Kernseiten je Sprache** für die Übung ein. Verlinke
ausführliche Editorhilfen und Vertiefungen separat. In Web und Markdown
entspricht das einem kurzen Kapitel mit direkt erreichbaren Details.

Der Einstieg muss **ab dem ersten Ausbildungsjahr** ohne Vorwissen zum
Projekt oder zum Debugger verständlich sein. Auch erfahrene Entwicklerinnen
und Entwickler sollen direkt zu den Startwerten, zur Fehlersuche oder zur
Gegenprobe springen können. Nenne vor jedem Schritt Ziel, Voraussetzungen
und genauen Ort. Zeige dann die Eingabe, das erwartete Ergebnis und was
bei einer Abweichung zu tun ist. Sage, was eine Eingabe ist und was nur
als Vergleich dient.

1. **Einstieg.** Verlinke den Lernteil im Inhaltsverzeichnis und unter
   „Entwicklung“ im Schnellstart. Erkläre alle dort genannten Schritte auch
   im Handbuch. Liefere den passenden Quellstand und eine lesbare Textfassung
   mit. Eine kleine, eigenständig nutzbare Kopie genügt. Die Übung muss
   nach Entfernung des Testverzeichnisses ohne dessen Pfade funktionieren.
2. **Erster Lauf.** Zeige vom Benutzerordner aus den Weg in einen freien
   Übungsordner. Verwende `Probe_<Sprachname>` mit ausgeschriebenem Namen
   im Beispiel, etwa `Probe_CSharp`, `Probe_Go`, `Probe_Java`, `Probe_Python`,
   `Probe_Rust` oder `Probe_Swift`. Bei belegtem Ziel vor dem Kopieren
   anhalten. Prüfe, dass ein zweiter Versuch fremde Arbeit unverändert lässt.
   Nenne benötigte Werkzeuge, Dateien und Versionen. Zeige,
   wie man die unveränderte Kopie übersetzt oder mit dem passenden
   Laufzeitprogramm ausführt. Gib den erwarteten Ausgangswert an.
3. **Selbst ändern.** Stelle ein oder zwei kleine Aufgaben zum eigenen
   Projekt. Nenne Datei, Suchtext und Ziel. Lass Lernende das Ergebnis
   vorhersagen, eine Änderung speichern, neu bauen oder starten und den
   Istwert vergleichen. Erkläre die Rückkehr zum Ausgangsstand. Das
   abgenommene Paket und persönliche Dateien bleiben unverändert.
4. **Fehler untersuchen.** Zeige, wie man mit einem Debugger, einem
   Werkzeug zur Fehlersuche, an einer Stelle anhält, Werte liest,
   fortsetzt und beendet. Nutze das zur Sprache passende Werkzeug, etwa
   LLDB für Swift. Zeige denselben Zusammenhang zusätzlich mit einer
   vorübergehenden Textausgabe und deren Entfernung.
   Zeige vor dem Start in VS Code die konkrete Konfigurationsdatei, ihre
   Ablage, die Auswahl und jeden einzelnen Eingabewert. Trenne davon den
   Terminalweg mit einem passenden Debugger. Erkläre, ob er am Programmstart
   oder an der Quellzeile hält und welche Werte er zeigt. Erkläre für die
   Diagnose Zweck, Einfügestelle, Beispielwerte, Ausgabekanal und Rückbau.
   Nutze nur Übungsdaten. Ändere einen Wert und prüfe danach den Ausgangsstand.
5. **Lösungen ganz am Ende.** Verlinke die Lösungen aus den Aufgaben.
   Zeige nach beiden Sprachteilen die genaue Änderung, den Grund,
   erwartete Werte, eine Gegenprobe und Hilfe bei Abweichungen. Bei
   getrennten Ausgaben stehen die Lösungen jeweils am Ende. Das Swift-Beispiel
   zeigt die Folge `4 → 8 → 11 → 8`. Finde zuerst die falsche Rechenart,
   prüfe die Addition, ändere eine Zahl und setze sie wieder zurück.

### Warnungen im Debugger erklären

Kündige eine erwartbare Warnung vor dem Befehl an. Zeige die Meldung direkt
danach als **Beispielausgabe zum Lesen**. Erkläre, wann sie auftreten kann,
was zu prüfen ist und wann man fortfahren darf. Trenne Shell, Eingaben im
Debugger und Ausgaben. Zeige pro Schritt nur die jetzt nötigen Befehle.

Bei LLDB kann `no locations (pending)` erscheinen, solange die Bibliothek
mit der gewünschten Funktion noch fehlt. Prüfe den Funktionsnamen.
`launched` bestätigt den Start. Für einen Treffer müssen der Haltegrund
`stop reason = breakpoint` und die erwartete Funktion oder Quellzeile
zusammenpassen. Erst dann die geplanten Werte prüfen und fortsetzen.

Erkläre die Hilfe bei ausbleibendem Halt direkt daneben. Beschreibe, wie
man die Eingabeaufforderung erkennt, einen laufenden Prozess bei Bedarf
einmal unterbricht und dessen Zustand prüft. Trenne manuellen Halt,
anderen Haltegrund und ein bereits beendetes Programm. Zeige, wann man
Hilfe holt und einen zweiten Start vermeidet. Prüfe den Treffer und die
Gegenfälle getrennt mit passenden Werkzeugen in einer Übungskopie.

### Welche Wege müssen funktionieren?

| System | Was die Anleitung zeigen muss |
|---|---|
| macOS | PowerShell 7 und Bash, benötigte Systemwerkzeuge, Mac-Tasten und Startpfad |
| Windows | PowerShell 7 unter Windows, erforderliche Entwicklungswerkzeuge, Pfade und Dateiendungen |
| Linux/Ubuntu | PowerShell 7 und Bash, Pakete, Großschreibung und Ausführungsrechte |

Zeige [PowerShell 7 zuerst mit ausgeschriebenen Cmdlets](runbooks/preset-e2e/shell-examples.md#ps-01).
Trenne Bash, Debugger-Eingaben und Quelltext klar. Erkläre beide Editorwege
für dieselbe Aufgabe. In **VS Code** gehören Öffnen, Zeile finden, Bearbeiten,
Speichern und die Hilfe zur Barrierefreiheit dazu. Zeige in **Vim** im
Terminal zusätzlich den Wechsel zwischen Eingabe und Befehlen sowie das
Beenden. Erkläre, wie man wieder zur Shell gelangt. Trenne gleiche Schritte
von Betriebssystemunterschieden. Wenn die Anwendung nur auf einem System
läuft, verwende für die anderen eine ausführbare Übung mit gemeinsamer
Logik und benenne die Grenze.

### Wie wird geprüft?

Prüfe die endgültigen Beispiele und Lösungen in einer frischen Kopie.
Erfasse je System, Shell und Editor die Versionen, Soll- und Istwerte,
Fehlersuche und Rückkehr zum Ausgangsstand. Kennzeichne fehlende native
Tests mit „offen“ und Grund. Ein Containerlauf oder WSL belegt keinen
nativen Windows-Lauf. Die Abnahme des didaktischen Aufbaus ist separat.

Prüfe die anwendbaren Kriterien der [WCAG 2.2 AA](documentation-style.md#vor-der-übergabe-prüfen).
Halte Tastatur, Screenreader, Braillezeile und Textfassung getrennt fest.
Vergleiche bei Änderungen an Code, Werkzeugen oder Plattformen erneut
Schnellstart, Handbuch, Übungsdateien, Lösungen und beide Sprachfassungen.

## English

**Every new or revised Level 0, 1 or 2 programming handbook must include
a practice section for macOS, Windows and Linux/Ubuntu.** This applies to
every programming language and format provided, including Markdown, PDF
and web. The personally accepted Swift section from field test B is the
model. Adapt the [template](../scripts/templates/documentation/programming-practice.md#english)
to your project code. Preserve archived editions.

### Checks before starting

Begin each language version with prerequisites. For the computer, working
folder, runtime and files, show how to check each item, what to expect
and how to recover. Stop on errors, fix them and check again. Only then
show the first call, including `--help`. Link back to the checks from
each direct entry point. Include required reference values in each format.

In the PDF, QuickStart and web guide, lead readers from checks through
shell choice to launch, practice and error recovery. Follow with self-tests
and development exercises. Under each shell heading show only its commands,
PowerShell 7 first and Bash separately. Explain input to the program
separately. Distinguish the result, error output and exit code, the number
that tells you how the program ended. Check the order and copied commands
in each finished format and both languages.

### Keyboard exercises step by step

Name the activity in the heading, for example “How to use and test the form
step by step”. An input count says little about the task. First describe
what is on screen. Explain focus, the place where the next input takes
effect. Use the labels shown in the program and explain the keys used.

Show which keys to press in order and which to hold together. For
`Shift+Tab`, hold Shift and press Tab once. `Tab Tab` means press Tab
twice in succession. Spaces here separate steps. Name the space bar
explicitly when readers need to press it. Use short steps with expected
effects, error recovery and a way back. Test the sequence from each
format with the delivered program.

### What will readers learn?

Write for readers from their first training year onwards in [all four IT occupations and all four specialisations](documentation-style.md#which-computer-do-i-start-on).
Explain terms on first use. Aim for CEFR B2. Put German first, followed by
equivalent English. Allow **one or two core pages per language** for practice.
Link to separate editor guides and optional detail. Use a short chapter with
direct links to these details in web and Markdown editions.

Start with no assumed knowledge of the project or debugger. Experienced
developers should be able to jump directly to launch settings, debugging
or the second check. For each step explain the purpose, prerequisites,
exact location, input, expected result and what to do if it differs.
Make it clear what to type and what to compare.

1. **Start.** Link to the section from the contents and the development
   section of the quick start. Explain all those steps in the handbook.
   Supply matching source files and a readable text edition. A small,
   self-contained copy is enough. The exercise must still work after
   removal of the test folder and its paths.
2. **First run.** Show how to reach a fresh practice folder from the home
   folder. Use `Probe_<language>` and expand the name in examples, such as
   `Probe_CSharp`, `Probe_Go`, `Probe_Java`, `Probe_Python`, `Probe_Rust` or
   `Probe_Swift`. Stop before copying if the target exists. Verify a repeated
   attempt leaves existing work unchanged. List tools, files and versions. Show how to compile the original
   copy or run it with its interpreter. Give the expected initial result.
3. **Make a change.** Set one or two small tasks based on the project.
   Give the file, search text and goal. Ask readers to predict the result,
   save a change, rebuild or rerun and compare the actual value. Show how
   to restore the initial state. Preserve the accepted package and personal files.
4. **Investigate an error.** Show how to use a debugger, a tool for finding
   errors, to pause at a specific point, inspect values, continue and exit.
   Choose a tool for the language, such as LLDB for Swift. Also show how
   to inspect the same values with temporary text output and remove it.
   Before starting in VS Code, show the configuration file, where to put it,
   how to select it and each input value. Show the separate terminal route
   with a suitable debugger. Explain whether it stops at program entry or a
   source line and which values are visible. Explain the purpose, insertion
   point, sample values, output stream and removal of the diagnostic line.
   Use practice data only. Change one value and verify the restored state.
5. **Answers at the very end.** Link to answers from the tasks. After both
   language sections, show the exact change, reason, expected results, a
   second check and help for unexpected results. Place answers last in
   each separate edition. In the Swift example, `4 → 8 → 11 → 8` shows how
   to find the wrong operation, check addition, change one number and restore it.

### Explain debugger warnings

Introduce an expected warning before the command. Show the message immediately
after it as **sample output to read**. Explain when it can occur, what to
check and when to proceed. Separate shell commands, debugger input and
output. Show only the commands needed at the current step.

LLDB can report `no locations (pending)` while the library that contains
the target function has yet to load. Check the function name.
`launched` confirms startup. To confirm a hit, check that the stop reason
`stop reason = breakpoint` and the expected function or source line match.
Only then inspect the planned values and continue.

Put troubleshooting next to the step where a stop might be missed. Explain
how to recognise the prompt, interrupt a running process once if needed
and check its state. Distinguish manual interruption, other stop reasons
and a process that has already exited. Show when to ask for help and
avoid a second launch. Test a hit and the other cases separately with
appropriate tools in a practice copy.

### Which paths must work?

| System | What to show |
|---|---|
| macOS | PowerShell 7 and Bash, required system tools, Mac keys and launch path |
| Windows | Native PowerShell 7, required development tools, paths and file extensions |
| Linux/Ubuntu | PowerShell 7 and Bash, packages, case sensitivity and execute permissions |

Show [PowerShell 7 first with full cmdlet names](runbooks/preset-e2e/shell-examples.md#ps-01).
Separate Bash, debugger input and source code. Cover both editors for the
same task. In **VS Code**, show how to open the file, find a line, edit,
save and open accessibility help. In terminal **Vim**, also show how to
switch between entering text and giving commands, and how to quit. Explain
how to return to the shell. Separate common steps from platform differences.
For a platform-specific application, provide a runnable exercise using
shared logic on other systems and state the limit of that exercise.

### How do we check the result?

Test the final examples and answers in a fresh copy. Record versions,
expected and actual results, debugging and restoration per system, shell
and editor. Mark missing native checks as pending with a reason. Containers
and WSL cannot establish a native Windows result. Record acceptance of
the teaching approach separately.

Check applicable [WCAG 2.2 AA criteria](documentation-style.md#check-before-handoff).
Record keyboard, screen reader, braille display and text edition checks
separately. When code, tools or platforms change, compare the quick start,
handbook, practice files, answers and both language editions again.
