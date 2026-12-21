# __NAME__ · Inventar abfragen / Query inventory

<div lang="de">

## Deutsch

Im IT-Team suchst du nach Geräten mit derselben Inventarnummer. Eine Inventarnummer bezeichnet ein Gerät im Betrieb. Die Seriennummer stammt vom Hersteller. Nutze nur erfundene Daten. Alle Aufgaben funktionieren ohne Netzwerk.

### Erster Versuch

Du brauchst PowerShell ab 7.4. Öffne ein neues Terminal im Projektordner und starte `pwsh -NoProfile`. Ein Modul bündelt Befehle. Mit `Import-Module` lädst du dieses Modul für die aktuelle Sitzung. `Get-Help` zeigt Beispiele. Führe die Zeilen einzeln aus.

```powershell
Import-Module ./Inventory.psd1
Get-Help Get-InventoryFinding -Examples
Get-InventoryFinding -Path ./examples/report.json -InventoryNumber INV-104
```

Der Befehl liest eine lokale Datei im Format JSON. Dieses Textformat verbindet Feldnamen und Werte. Ein Befund enthält die Inventarnummer (`InventoryNumber`), den Grund (`Reason`) und die Seriennummern (`SerialNumbers`). Der Grund `duplicate` bedeutet, dass mehrere Geräte dieselbe Inventarnummer haben. Ohne Filter zeigt der Befehl alle Befunde. Wenn keiner passt, kommt keine Ausgabe. Zähle sie so.

```powershell
@(Get-InventoryFinding -Path ./examples/empty.json).Count
```

Erwartet wird 0. Bei `examples/invalid.json` erscheint dagegen ein Fehler. Vergleiche die Seriennummern mit der [Beispieldatei](examples/report.json). Du kannst einen eigenen Bericht der [Version 1](examples/report.schema.json) verwenden. Er darf höchstens 65 536 Bytes, 64 Befunde und 128 verschiedene Seriennummern insgesamt enthalten. Nummern enthalten 1 bis 32 Großbuchstaben A bis Z, Ziffern oder Bindestriche. Verwende jede Seriennummer nur einmal.

### Aufgaben und Abschluss

1. [Grundlagen](../../learning/CL-01/README.md)
2. [Fachinformatik](../../learning/CL-02/README.md)
3. [IT-System-Elektronik](../../learning/CL-03/README.md)
4. [IT-System-Management](../../learning/CL-04/README.md)
5. [Digitalisierungsmanagement](../../learning/CL-05/README.md)

`Remove-Module Inventory` entlädt das Modul. Prüfe danach mit `pwsh -NoProfile -File ./Test-Inventory.ps1` die Beispiele in einer eigenen Sitzung. Wenn Pester ab Version 5.5 bereitsteht, startet `Invoke-Pester ./Inventory.Tests.ps1` zusätzliche Tests. Pester ist ein Werkzeug für automatische PowerShell-Tests. Der Bericht bleibt unverändert.

</div>

<div lang="en">

## English

Your IT team is checking devices that share an inventory number. Your company uses an inventory number to identify a device. Its manufacturer supplies a serial number. Use only fictional data. You can complete all tasks offline.

### First run

Use PowerShell 7.4 or later. Open a new terminal in the project folder and run `pwsh -NoProfile`. A module groups commands. `Import-Module` loads it for your current session. `Get-Help` shows examples. Run each line separately.

```powershell
Import-Module ./Inventory.psd1
Get-Help Get-InventoryFinding -Examples
Get-InventoryFinding -Path ./examples/report.json -InventoryNumber INV-104
```

The command reads a local JSON file. This text format pairs field names with values. A finding contains an inventory number (`InventoryNumber`), a reason (`Reason`) and serial numbers (`SerialNumbers`). The reason `duplicate` means several devices share an inventory number. Omit the filter to list all findings. No output means there are no matches. Use this command to count them.

```powershell
@(Get-InventoryFinding -Path ./examples/empty.json).Count
```

Expect 0. By contrast, `examples/invalid.json` produces an error. Compare the serial numbers with the [sample file](examples/report.json). You can use your own [version 1](examples/report.schema.json) report. It may contain up to 65,536 bytes, 64 findings and 128 distinct serial numbers in total. Numbers contain 1 to 32 uppercase letters A to Z, digits or hyphens. Use each serial number only once.

### Tasks and finish

1. [Basics](../../learning/CL-01/README.md)
2. [IT specialist](../../learning/CL-02/README.md)
3. [IT systems electronics](../../learning/CL-03/README.md)
4. [IT systems management](../../learning/CL-04/README.md)
5. [Digitalisation management](../../learning/CL-05/README.md)

Run `Remove-Module Inventory` to unload the module. Then run `pwsh -NoProfile -File ./Test-Inventory.ps1` to check the examples in a separate session. With Pester 5.5 or later, `Invoke-Pester ./Inventory.Tests.ps1` runs extra tests. Pester is a tool for automated PowerShell tests. The report stays unchanged.

</div>
