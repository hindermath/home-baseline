# CL-02 · Keine Treffer und Fehler trennen / Distinguish empty results from errors

<div lang="de">

## Deutsch

**Fachinformatik · etwa 25 Minuten**. Löse zuerst [Aufgabe 01](../CL-01/README.md).

**Ziel und Einstieg.** Keine Treffer und Fehler trennen. Folge der [Startanleitung](../../README.md). Nutze nur erfundene Daten in einer eigenen Übungskopie.

1. Notiere deine Vermutung. Ein Modul bündelt Befehle. Lade es im Projektordner mit PowerShell 7 über `Import-Module ./Inventory.psd1`. Suche dann mit `Get-InventoryFinding -Path ./examples/report.json -InventoryNumber INV-104`.
2. Ersetze im Suchbefehl `report.json` erst durch `empty.json`, dann durch `invalid.json`. Entwirf für beide Fälle eine Prüfung in Pester, einem Testwerkzeug für PowerShell.
3. Halte Eingabe, Beobachtung und Entscheidung als Text fest. Begründe Abweichungen von deiner Vermutung.

**Selbstkontrolle.** Deine Tests prüfen die Zahl der Ergebnisse und den Fehlerfall getrennt.

</div>

<div lang="en">

## English

**IT specialists · about 25 minutes**. First complete [task 01](../CL-01/README.md).

**Goal and setup.** Distinguish empty results from errors. Follow the [getting started guide](../../README.md). Use only fictional data in your own practice copy.

1. Write down your prediction. A module groups commands. Load it in PowerShell 7 from the project folder with `Import-Module ./Inventory.psd1`. Then run `Get-InventoryFinding -Path ./examples/report.json -InventoryNumber INV-104` to search.
2. In the search command, replace `report.json` first with `empty.json`, then with `invalid.json`. Design a check for each case in Pester, a PowerShell test tool.
3. Record your input, observation and decision as text. Explain any differences from your prediction.

**Self-check.** Your tests check the result count and the error separately.

</div>
