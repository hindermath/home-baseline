# SL-02 · Die Summengrenze testen / Test the sum limit

<div lang="de">

## Deutsch

**Fachinformatik · 25 Minuten**. Löse zuerst [Aufgabe 01](../SL-01/README.md).

**Ziel und Einstieg.** Die Summengrenze testen. Richte das Projekt nach der [Startanleitung](../../README.md) ein.

1. Lies den Auftrag und notiere deine Vermutung. Starte im Projektordner `dotnet run -c Release -- "2+3"`. Ersetze bei weiteren Versuchen den Text in Anführungszeichen.
2. Ein Überlauf entsteht, wenn das Ergebnis nicht mehr in den Zahlentyp passt. Vergleiche 2147483646+1 und 2147483647+1. Suche in Program.cs den Schutz für die Summe.
3. Halte Eingabe, Beobachtung und Begründung als Text fest. Vergleiche mit deiner Vermutung.

**Selbstkontrolle.** Du belegst beide Fälle mit Ausgabe oder Fehlermeldung und einer Codezeile.

</div>

<div lang="en">

## English

**IT specialists · 25 minutes**. First complete [task 01](../SL-01/README.md).

**Goal and setup.** Test the sum limit. Follow the [getting started guide](../../README.md).

1. Read the task and predict the result. Run `dotnet run -c Release -- "2+3"` in the project directory. Replace the quoted text for other inputs.
2. Overflow occurs when a result exceeds the number type. Compare 2147483646+1 and 2147483647+1. Locate the check on the sum in Program.cs.
3. Record the input, observation and reasoning as text. Compare them with your prediction.

**Self-check.** You provide output or an error for both cases and cite a line of code.

</div>
