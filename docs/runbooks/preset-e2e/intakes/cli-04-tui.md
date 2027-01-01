# Vorlage 4 · TUI mit Framework / Template 4 · Framework-based TUI

**Status** · Inaktive Vorlage für A/B. Ein eigener Featurelauf nach dem [Terminaldialog](cli-03-dialog.md).

**Status (EN)** · Inactive template for A/B. A separate feature run after the [terminal dialogue](cli-03-dialog.md).

## Deutsch

Binde den [Rechnervertrag](../calculator-contract.md#deutsch) mit Katalog-Hash, Z01–Z13 und E01–E17. Prüfe Division durch null und Korrektur auch bei der Übergabe.

Erstelle in `<MSL>` eine bildschirmorientierte Terminaloberfläche (TUI) als eigenes Programm `calc-tui`. In C# sind **Terminal.Gui v2**, Projekt `Calc.Tui` und `calc-tui.dll` verbindlich. Lege die genaue Version nach der [Framework-Prüfung](../tui-frameworks.md) fest. Nur die TUI hängt vom Framework ab. Verwende den vorhandenen Rechenkern. `calc` und `calc-dlg` bleiben unabhängig startbar.

Verwende in C# wie in [Feldtest A](../tui-frameworks.md#c-formular-wie-in-feldtest-a)
zwei Eingabefelder (`TextField`), eine Auswahl mit allen vier Rechenarten
(`OptionSelector`), eine Schaltfläche (`Button`) und eine Statusanzeige (`Label`).

### Bedienung

Orientiere dich am WebCalc-Formular. Beide Zahlen, Rechenart, Schaltfläche und Rechenstatus bleiben gemeinsam sichtbar. Ordne die Zahlen bei genügend Platz nebeneinander an, sonst untereinander. Zeige die vier Rechenarten mit Namen und Zeichen. Markiere den Fokus auch ohne Farbe.

- Mit Tab und Umschalt+Tab erreichst du erste Zahl, zweite Zahl, Rechenart und Berechnen in beiden Richtungen. Pfeiltasten ändern die Auswahl. Die Eingabetaste löst die Rechnung aus. `F2` setzt das Formular zurück. `Esc` beendet es.
- Bei ungültiger Eingabe verschwindet das vorherige Ergebnis. Zeige den Fehler am Feld und im Statusbereich. Setze den Fokus auf das fehlerhafte Feld und behalte gültige Werte bei.
- Bei zu wenig Platz zeige einen lesbaren Hinweis mit der nötigen Größe. Nach Vergrößerung bleiben Eingaben und Auswahl erhalten. Beenden bleibt möglich.

**TUI-01** · Zeige diese Hilfe direkt im Formular als lesbaren Text.
In einer schmalen Ansicht darf sie umbrechen. Sie muss auch bei Fehlern
lesbar bleiben, ohne Felder, Fokus oder Meldungen zu verdecken.

- `Tab / Shift+Tab` – Feld vor / zurück · Next / previous field
- `Pfeile / Arrows` – Rechenart wählen · Select operation
- `Enter` – Berechnen · Calculate
- `F2` – Zurücksetzen · Reset
- `Esc` – Beenden · Exit

Zeige unterhalb der Mindestgröße neben dem Größenhinweis weiterhin `Esc`
zum Beenden. Nach dem Vergrößern muss die ganze Hilfe wieder lesbar sein.

### Abnahme

1. Prüfe alle fünf [Rechenbeispiele](../README.md#gemeinsamer-produktvertrag) mit dem gebauten Programm. Vergleiche die gewählte mit der ausgeführten Rechenart. Wiederhole CLI- und Dialogtests ohne TUI-Start.
2. Rechne `6 / 2`, ändere die zweite Zahl auf `0`, prüfe Fokus, Meldung und leeren Ergebnisbereich. Korrigiere auf `2` und erwarte wieder `3`. Prüfe auch leere und ungültige Eingaben sowie Zurücksetzen.
3. Prüfe im interaktiven Terminal mit Tastatur, in breiter und schmaler Ansicht sowie beim Wechsel der Fenstergröße. Vergleiche den Terminalzustand vor und nach regulärem Ende und Abbruch. Trenne automatisierte Ereignisse, Sichtprüfung und persönliche Bedienung.
4. Prüfe jede angezeigte Taste in breiter und schmaler Ansicht. Vergleiche die Wirkung mit der Hilfe. Prüfe auch den Fehlerzustand und den Wechsel über die Mindestgröße hinweg. `F2` leert Zahlen, Ergebnis und Fehler, wählt Plus und setzt den Fokus auf die erste Zahl. Nach `Esc` muss das Terminal wieder Eingaben annehmen.
5. Dokumentiere Framework, Version, Plattform, Terminal, Testfälle und Grenzen im [Laufbericht](../run-report-template.md). Prüfe anwendbare WCAG-2.2-AA-Kriterien. Gib für Screenreader und Braille jeweils die Beobachtung oder den Grund für die fehlende Prüfung an.
6. Nur C# · Belege die Steuerelemente mit einer Quellstelle. Prüfe mit Tab und Umschalt+Tab, dass der Fokus in beiden Richtungen tatsächlich zwischen den vier Bedienelementen wechselt. Ändere die Auswahl mit den Pfeiltasten und löse die Rechnung über die Schaltfläche aus.
7. B2 · Swift mit SwiftTUI. Führe die [Formular- und Barrierefreiheitsprüfungen](../tui-frameworks.md#swift-b2-de) durch. Belege die einzelnen Prüfwege getrennt.

**Abhängigkeit** · Bindend nach CLI-Vorlage 3. Erst danach folgt [das Handbuch](cli-05-handbuch.md).

## English

Bind the [calculator contract](../calculator-contract.md#english) with catalog digest, Z01–Z13 and E01–E17. Check division by zero and recovery at handoff too.

Build a separate screen-oriented terminal user interface (TUI) called `calc-tui` in `<MSL>`. C# requires **Terminal.Gui v2**, project `Calc.Tui` and `calc-tui.dll`. Pin the exact version after the [framework review](../tui-frameworks.md). Only the TUI depends on the framework. Reuse the calculation core. Keep `calc` and `calc-dlg` independently runnable.

In C#, follow [field test A](../tui-frameworks.md#c-form-based-on-field-test-a).
Use two input fields (`TextField`), a selector showing all four operations
(`OptionSelector`), a button (`Button`) and a status display (`Label`).

### Interaction

Follow the WebCalc form. Keep both numbers, operation, button and status visible together. Place the numbers side by side when space allows and stack them otherwise. Show a name and symbol for each operation. Mark focus without relying on colour.

- Tab and Shift+Tab traverse first number, second number, operation and Calculate in both directions. Arrow keys change the selection. Return calculates. `F2` resets the form. `Esc` exits.
- On invalid input clear the previous result. Show the error at the field and in the status area. Focus the invalid field and preserve valid values.
- If the terminal is too small, show the required size in readable text. Restore values and selection after enlargement. Keep exit available.

**TUI-01** · Show the [bilingual key guide](#bedienung) as readable text
directly in the form. Include `Tab / Shift+Tab` for moving between fields,
arrow keys for the operation, `Enter` to calculate, `F2` to reset and `Esc`
to exit. Wrap the text in narrow views. Keep it readable during errors
without hiding fields, focus or messages. Below the minimum size, show
the size notice and the exit key. Restore the full guide when space allows.

### Acceptance

1. Check all five [calculation examples](../README.md#shared-product-contract) with the actual build. Compare the selected and executed operation. Rerun CLI and dialogue tests without starting the TUI.
2. Calculate `6 / 2`, change the second number to `0` and check focus, message and empty result. Correct to `2` and expect `3` again. Check empty and invalid inputs and reset.
3. Test keyboard operation in an interactive terminal at wide and narrow sizes and during resize. Compare terminal state before and after normal exit and interruption. Separate automated events, visual inspection and personal use.
4. Test each displayed key at wide and narrow sizes. Compare each action with its label. Include an error state and resize across the minimum size. `F2` clears both numbers, result and error, selects addition and focuses the first number. After `Esc` the terminal must accept input again.
5. Record framework, version, platform, terminal, cases and limits in the [run report](../run-report-template.md). Review applicable WCAG 2.2 AA criteria. Record screen reader and Braille observations separately or explain why each was untested.
6. C# only · Cite the source location of the controls. Use Tab and Shift+Tab to check that keyboard focus moves between the four interactive controls in both directions. Change the selection with the arrow keys and activate the button to calculate.
7. B2 · Swift with SwiftTUI. Run the [form and accessibility checks](../tui-frameworks.md#swift-b2-en). Record evidence separately for each check.

**Dependency** · Binding after CLI template 3. Only then proceed to [the handbook](cli-05-handbuch.md).
