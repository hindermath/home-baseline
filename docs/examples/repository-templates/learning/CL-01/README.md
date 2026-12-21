# CL-01 · Einen Befund lesen / Read a finding

<div lang="de">

## Deutsch

**Gemeinsame Grundlagen · etwa 15 Minuten**. Beginne hier. Wähle anschließend eine Vertiefung.

**Ziel und Einstieg.** Einen Befund lesen. Folge der [Startanleitung](../../README.md). Nutze nur erfundene Daten in einer eigenen Übungskopie.

1. Notiere deine Vermutung. Ein Modul bündelt Befehle. Lade es im Projektordner mit PowerShell 7 über `Import-Module ./Inventory.psd1`. Suche dann mit `Get-InventoryFinding -Path ./examples/report.json -InventoryNumber INV-104`.
2. Öffne die Hilfe mit `Get-Help Get-InventoryFinding`. Ordne jedem Suchwert das passende Feld der Berichtsdatei zu. Welche Seriennummern gehören zur gesuchten Inventarnummer des Betriebs?
3. Halte Eingabe, Beobachtung und Entscheidung als Text fest. Begründe Abweichungen von deiner Vermutung.

**Selbstkontrolle.** Du kannst die Suche wiederholen und die Herkunft beider Nummernarten erklären.

</div>

<div lang="en">

## English

**Common fundamentals · about 15 minutes**. Start here. Then choose an extension.

**Goal and setup.** Read a finding. Follow the [getting started guide](../../README.md). Use only fictional data in your own practice copy.

1. Write down your prediction. A module groups commands. Load it in PowerShell 7 from the project folder with `Import-Module ./Inventory.psd1`. Then run `Get-InventoryFinding -Path ./examples/report.json -InventoryNumber INV-104` to search.
2. Open help with `Get-Help Get-InventoryFinding`. Match each search value to the report. Which serial numbers belong to the requested company inventory number?
3. Record your input, observation and decision as text. Explain any differences from your prediction.

**Self-check.** You can repeat the search and explain who assigns each type of number.

</div>
