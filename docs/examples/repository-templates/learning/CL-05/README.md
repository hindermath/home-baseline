# CL-05 · Eine Korrektur nachverfolgen / Track a correction

<div lang="de">

## Deutsch

**Digitalisierungsmanagement · etwa 25 Minuten**. Löse zuerst [Aufgabe 01](../CL-01/README.md).

**Ziel und Einstieg.** Eine Korrektur nachverfolgen. Folge der [Startanleitung](../../README.md). Nutze nur erfundene Daten in einer eigenen Übungskopie.

1. Notiere deine Vermutung. Ein Modul bündelt Befehle. Lade es im Projektordner mit PowerShell 7 über `Import-Module ./Inventory.psd1`. Suche dann mit `Get-InventoryFinding -Path ./examples/report.json -InventoryNumber INV-104`.
2. Suche zusätzlich nach INV-999. Entwirf einen Ablauf für beide Suchergebnisse. Lege fest, wann ein Mensch prüft und wann du einen Vorgang abschließen darfst.
3. Halte Eingabe, Beobachtung und Entscheidung als Text fest. Begründe Abweichungen von deiner Vermutung.

**Selbstkontrolle.** Dein Ablauf erklärt, was eine fehlende Fundstelle aussagt und wer Änderungen bestätigt.

</div>

<div lang="en">

## English

**Digitalisation management · about 25 minutes**. First complete [task 01](../CL-01/README.md).

**Goal and setup.** Track a correction. Follow the [getting started guide](../../README.md). Use only fictional data in your own practice copy.

1. Write down your prediction. A module groups commands. Load it in PowerShell 7 from the project folder with `Import-Module ./Inventory.psd1`. Then run `Get-InventoryFinding -Path ./examples/report.json -InventoryNumber INV-104` to search.
2. Also search for INV-999. Design a process for both results. Decide when someone must review them and when you may close a case.
3. Record your input, observation and decision as text. Explain any differences from your prediction.

**Self-check.** Your process explains the limits of an empty result and who confirms changes.

</div>
