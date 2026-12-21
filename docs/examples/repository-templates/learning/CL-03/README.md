# CL-03 · Eine Geräteprüfung vorbereiten / Prepare a device check

<div lang="de">

## Deutsch

**IT-System-Elektronik · etwa 25 Minuten**. Löse zuerst [Aufgabe 01](../CL-01/README.md).

**Ziel und Einstieg.** Eine Geräteprüfung vorbereiten. Folge der [Startanleitung](../../README.md). Nutze nur erfundene Daten in einer eigenen Übungskopie.

1. Notiere deine Vermutung. Ein Modul bündelt Befehle. Lade es im Projektordner mit PowerShell 7 über `Import-Module ./Inventory.psd1`. Suche dann mit `Get-InventoryFinding -Path ./examples/report.json -InventoryNumber INV-104`.
2. Auf zwei Übungskarten stehen SN-1001 und SN-1003. Beide tragen INV-104. Gleiche die Karten mit der Ausgabe ab. Schreibe eine Prüfliste für die Werkstatt. Verändere keine Etiketten.
3. Halte Eingabe, Beobachtung und Entscheidung als Text fest. Begründe Abweichungen von deiner Vermutung.

**Selbstkontrolle.** Deine Liste nennt Übereinstimmung, Abweichung und einen sicheren nächsten Schritt.

</div>

<div lang="en">

## English

**IT systems electronics technicians · about 25 minutes**. First complete [task 01](../CL-01/README.md).

**Goal and setup.** Prepare a device check. Follow the [getting started guide](../../README.md). Use only fictional data in your own practice copy.

1. Write down your prediction. A module groups commands. Load it in PowerShell 7 from the project folder with `Import-Module ./Inventory.psd1`. Then run `Get-InventoryFinding -Path ./examples/report.json -InventoryNumber INV-104` to search.
2. Two practice cards show SN-1001 and SN-1003. Both carry INV-104. Compare the cards with the output. Write a workshop checklist. Leave all labels unchanged.
3. Record your input, observation and decision as text. Explain any differences from your prediction.

**Self-check.** Your checklist identifies a match, a discrepancy and a safe next step.

</div>
