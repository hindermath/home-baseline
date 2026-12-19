# __NAME__

<div lang="de">

## Deutsch

Der Dienst prüft eine Geräteliste einmal und beendet sich. Starte im Projektordner mit dem .NET SDK 11.0.101. Das SDK enthält die Werkzeuge zum Bauen und Starten des Programms.

```text
dotnet run -- examples/devices.json report.json
```

Der Dienst sucht gleiche Inventarnummern. Er speichert die Treffer als JSON, ein Textformat für strukturierte Daten. Er ersetzt eine vorhandene Zieldatei. Verwende deshalb einen eigenen, freien Dateinamen. Ohne Argumente gelten dieselben Pfade.

Vergleiche das Ergebnis mit [dem Beispielbericht](examples/report.json). INV-104 gehört sowohl zu SN-1001 als auch zu SN-1002. Kläre vor einer Änderung, welches Gerät welches Etikett trägt. INV-105 kommt nur einmal vor. Bei Bedarf öffne den Bericht mit der separaten Textoberfläche.

Nutze nur fiktive Daten in lokalen JSON-Dateien bis 65536 Bytes. Für bis zu 128 Geräte braucht jedes Gerät eine eigene Seriennummer. Kennungen bestehen aus 1 bis 32 Zeichen (A bis Z, 0 bis 9 oder Bindestrich). Das [Berichtsformat](examples/report.schema.json) beschreibt die Felder der Version 1.

Teste im Projektordner mit `dotnet run -- --self-test`. Für weitere Tests führe `dotnet build` und dann `python3 tests/check.py` mit Python ab 3.11 aus. Der Rückgabewert 0 bedeutet Erfolg.

- [Aufgabe 1](../../learning/IL-01/README.md)
- [Aufgabe 2](../../learning/IL-02/README.md)
- [Aufgabe 3](../../learning/IL-03/README.md)
- [Aufgabe 4](../../learning/IL-04/README.md)
- [Aufgabe 5](../../learning/IL-05/README.md)

</div>

<div lang="en">

## English

The service checks a device list once and exits. Start in the project folder with .NET SDK 11.0.101. The SDK includes the tools to build and run the program.

```text
dotnet run -- examples/devices.json report.json
```

The service finds duplicate inventory numbers. It saves results as JSON, a text format for structured data. It replaces an existing output file, so choose an unused file name. The same paths apply without arguments.

Compare the result with [the example report](examples/report.json). INV-104 belongs to both SN-1001 and SN-1002. Check which label is on each device before changing anything. INV-105 appears only once. Optionally open the report in the separate text interface.

Use only fictional data in local JSON files up to 65536 bytes. Use up to 128 devices, each with a unique serial number. IDs use 1 to 32 characters (A to Z, 0 to 9 or hyphen). The [report format](examples/report.schema.json) describes the version 1 fields.

Test from the project folder with `dotnet run -- --self-test`. For more tests run `dotnet build`, then `python3 tests/check.py` with Python 3.11 or later. Exit code 0 means success.

- [Task 1](../../learning/IL-01/README.md)
- [Task 2](../../learning/IL-02/README.md)
- [Task 3](../../learning/IL-03/README.md)
- [Task 4](../../learning/IL-04/README.md)
- [Task 5](../../learning/IL-05/README.md)

</div>
