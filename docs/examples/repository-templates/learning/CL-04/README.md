# CL-04 · Eine Rechnung prüfen / Check an invoice

<div lang="de">

## Deutsch

**IT-System-Management · etwa 25 Minuten**. Löse zuerst [Aufgabe 01](../CL-01/README.md).

**Ziel und Einstieg.** Eine Rechnung prüfen. Folge der [Startanleitung](../../README.md). Nutze nur erfundene Daten in einer eigenen Übungskopie.

1. Notiere deine Vermutung. Ein Modul bündelt Befehle. Lade es im Projektordner mit PowerShell 7 über `Import-Module ./Inventory.psd1`. Suche dann mit `Get-InventoryFinding -Path ./examples/report.json -InventoryNumber INV-104`.
2. Ein Lieferant berechnet je 80 Euro für Geräte mit SN-1001 und SN-1002. Für SN-1001 liegt ein Lieferbeleg vor. Welchen Betrag kannst du damit belegen? Formuliere eine Rückfrage.
3. Halte Eingabe, Beobachtung und Entscheidung als Text fest. Begründe Abweichungen von deiner Vermutung.

**Selbstkontrolle.** Du trennst Suchergebnis, Liefernachweis und offenen Betrag.

</div>

<div lang="en">

## English

**IT system management · about 25 minutes**. First complete [task 01](../CL-01/README.md).

**Goal and setup.** Check an invoice. Follow the [getting started guide](../../README.md). Use only fictional data in your own practice copy.

1. Write down your prediction. A module groups commands. Load it in PowerShell 7 from the project folder with `Import-Module ./Inventory.psd1`. Then run `Get-InventoryFinding -Path ./examples/report.json -InventoryNumber INV-104` to search.
2. A supplier charges 80 euros each for devices SN-1001 and SN-1002. There is a delivery note for SN-1001. What amount does it support? Draft a question for the supplier.
3. Record your input, observation and decision as text. Explain any differences from your prediction.

**Self-check.** You distinguish the search result, proof of delivery and outstanding amount.

</div>
