# HL-02 · Eine Rollenregel testen / Test a role rule

<div lang="de">

## Deutsch

**Fachinformatik · etwa 25 Minuten**. Löse zuerst [Aufgabe 01](../HL-01/README.md).

**Ziel und Einstieg.** Eine Rollenregel testen. Folge der [Startanleitung](../../README.md). Nutze nur erfundene Daten in einer eigenen Übungskopie.

1. Notiere deine Vermutung. Eine Übergabe ist ein Auftrag an eine zweite Rolle. Starte im Projektordner `dotnet run -- examples/accept.json`. JSON speichert benannte Werte als Text. Lies in der Ausgabe die Schritte unter `log`.
2. Starte `dotnet run -- examples/invalid.json`. Vergleiche die zweite Rolle mit dem ersten Versuch. Formuliere eine Testregel für die Ausgabe und den Rückgabewert, die vom Programm gemeldete Zahl beim Beenden. In PowerShell zeigt `$LASTEXITCODE` diese Zahl direkt nach dem Aufruf.
3. Halte Eingabe, Beobachtung und Entscheidung als Text fest. Begründe Abweichungen von deiner Vermutung.

**Selbstkontrolle.** Du erkennst, ob eine unzulässige Eingabe ein gültiges Protokoll erzeugt.

</div>

<div lang="en">

## English

**IT specialists · about 25 minutes**. First complete [task 01](../HL-01/README.md).

**Goal and setup.** Test a role rule. Follow the [getting started guide](../../README.md). Use only fictional data in your own practice copy.

1. Write down your prediction. A handoff passes a task to another role. Run `dotnet run -- examples/accept.json` in the project folder. JSON stores named values as text. Read the steps under `log` in the output.
2. Run `dotnet run -- examples/invalid.json`. Compare the second role with the first trial. Write a test rule for the output and the exit code, the number reported when the program ends. In PowerShell, check `$LASTEXITCODE` immediately after the command.
3. Record your input, observation and decision as text. Explain any differences from your prediction.

**Self-check.** You can tell whether an invalid request produces a valid log.

</div>
