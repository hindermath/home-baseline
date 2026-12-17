# __NAME__

## Deutsch

Für alle vier IT-Berufe ab dem ersten Lehrjahr. Du brauchst das .NET SDK 11.0.101, also die Werkzeuge zum Übersetzen und Starten des Programms. Öffne das Terminal im Projektordner. Gib jeden Befehl einzeln ein und drücke die Eingabetaste.

1. Starte die Selbstprüfung mit `dotnet run -c Release -- --test`. Bei Erfolg endet sie ohne Meldung mit dem Rückgabewert 0.
2. Gib `dotnet run -c Release -- "__INPUT__"` ein. Erwartet wird __ANSWER__. Das Plus addiert ganze Zahlen. In einer Formel steht A1 für die erste Zelle mit dem Wert 10.
3. Ersetze die Eingabe durch ein Fragezeichen. Du erhältst einen Texthinweis und den Fehlercode 2. Korrigiere die Eingabe und starte erneut.

Ausbildende lassen das Ergebnis vorhersagen und die Fehlermeldung erklären. Bewertet werden die Rechnung und der selbstständige zweite Versuch. Die Ausgabe ist reiner Text. Du brauchst weder Maus noch Farberkennung.

## English

For all four IT occupations from the first training year. The .NET SDK 11.0.101 contains the tools to compile and run the program. Open a terminal in the project folder. Enter one command at a time and press Enter.

1. Run `dotnet run -c Release -- --test`. Success is silent with exit code 0.
2. Enter `dotnet run -c Release -- "__INPUT__"`. Expect __ANSWER__. Plus adds whole numbers. In a formula A1 is the first cell with value 10.
3. Replace the input with a question mark. Expect a text hint and exit code 2. Correct the input and run again.

Trainers ask learners to predict the result and explain the error. Assess the calculation and independent retry. Output is plain text. No mouse or colour recognition is required.
