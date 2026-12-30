# Vorlage 3 · Terminaldialog / Template 3 · Terminal dialogue

**Status** · Inaktive Vorlage für A/B. Beginn nach erfolgreicher Prüfung von [Feature 2](cli-02-tests.md).

**Status (EN)** · Inactive template for A/B. Start after successful verification of [feature 2](cli-02-tests.md).

## Deutsch

Binde den [Rechnervertrag](../calculator-contract.md#deutsch) mit Katalog-Hash, Z01–Z13 und E01–E17. Prüfe Division durch null und Korrektur auch bei der Übergabe.

Erstelle in `<MSL>` den zeilenweisen Terminaldialog `calc-dlg`. Bei C# heißen Projekt und Programm `Calc.Dlg` und `calc-dlg.dll`. Der Dialog verwendet dieselbe Rechenlogik wie der direkte Befehl `calc` und braucht kein TUI-Framework.

1. Frage nacheinander nach erster Zahl, Rechenart und zweiter Zahl. Zeige die zulässigen Rechenarten an. Bestätige jede Eingabe mit der Eingabetaste.
2. Zeige bei einem Fehler die Ursache und wiederhole die betroffene Frage. Behalte gültige Eingaben bei, soweit eine eindeutige Korrektur möglich ist. Gib kein altes Ergebnis aus.
3. Zeige das Ergebnis als Text. `n` beginnt eine weitere Rechnung. `q` beendet den Dialog an jeder Frage.

**Abnahme** · Prüfe die fünf [Rechenbeispiele](../README.md#gemeinsamer-produktvertrag), ungültigen Text und die Korrektur von `6 / 0` zu `6 / 2`. Prüfe Wiederholung, reguläres Ende, Abbruch, Eingabeende und den Terminalzustand vor und nach jedem Ausstieg. Halte die tatsächlichen Tasteneingaben fest. Wiederhole die CLI-Tests. Der Nachweis gilt nur für den Dialog.

**Abhängigkeit** · Bindend nach CLI-Vorlage 2. Danach folgt [die bildschirmorientierte TUI](cli-04-tui.md).

## English

Bind the [calculator contract](../calculator-contract.md#english) with catalog digest, Z01–Z13 and E01–E17. Check division by zero and recovery at handoff too.

Create the line-based `calc-dlg` dialogue in `<MSL>`. For C# use project `Calc.Dlg` and program `calc-dlg.dll`. Share calculation logic with the direct `calc` command. The dialogue needs no TUI framework.

1. Ask for the first number, operation and second number in sequence. List the available operations. Confirm each entry with Return.
2. Explain errors and repeat the affected prompt. Keep valid values where the correction is unambiguous. Clear any previous result.
3. Print the result as text. Use `n` for another calculation and `q` to quit at any prompt.

**Acceptance** · Verify the five [calculation examples](../README.md#shared-product-contract), invalid text and correction from `6 / 0` to `6 / 2`. Check repeat, normal exit, interruption, end of input and terminal state before and after each exit. Record actual keystrokes. Repeat CLI tests. This evidence covers only the dialogue.

**Dependency** · Binding after CLI template 2. The [screen-oriented TUI](cli-04-tui.md) follows.
