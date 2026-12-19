# __NAME__

<div lang="de">

## Deutsch

Diese Textoberfläche zeigt doppelte Inventarnummern und die zugehörigen Seriennummern. Starte mit `dotnet run` im Projektordner. Du brauchst das .NET SDK 11.0.101, ein Paket mit Werkzeugen zum Bauen und Starten des Programms.

Der [Beispielbericht](examples/report.json) ist bereits geladen. Er ist in JSON gespeichert, einem Textformat für strukturierte Daten. Bestätige jede Eingabe mit der Eingabetaste.

- Gib `s` und dann `INV-104` ein. Vergleiche SN-1001 und SN-1002.
- Mit `b` siehst du die ganze Liste. Mit `q` beendest du das Programm.
- Mit `o` öffnest du optional einen weiteren Bericht. Gib den lokalen Pfad ohne Anführungszeichen ein. Bei einem Fehler bleibt der bisherige Bericht sichtbar.

Eine einzelne Abfrage ohne Menü ist auch mit einem Screenreader möglich. Ein Screenreader liest Text vor.

```text
dotnet run -- --text examples/report.json INV-104
```

Nutze nur fiktive Daten in lokalen JSON-Dateien bis 65536 Bytes. Für bis zu 128 Geräte braucht jedes Gerät eine eigene Seriennummer. Kennungen bestehen aus 1 bis 32 Zeichen (A bis Z, 0 bis 9 oder Bindestrich). Das [Berichtsformat](examples/report.schema.json) beschreibt die Felder der Version 1.

Teste im Projektordner mit `dotnet run -- --self-test`. Für weitere Tests führe `dotnet build` und dann `python3 tests/check.py` mit Python ab 3.11 aus. Der Rückgabewert 0 bedeutet Erfolg.

- [Aufgabe 1](../../learning/TL-01/README.md)
- [Aufgabe 2](../../learning/TL-02/README.md)
- [Aufgabe 3](../../learning/TL-03/README.md)
- [Aufgabe 4](../../learning/TL-04/README.md)
- [Aufgabe 5](../../learning/TL-05/README.md)

</div>

<div lang="en">

## English

This text interface lists duplicate inventory numbers and related serial numbers. Run `dotnet run` in the project folder. You need .NET SDK 11.0.101, a set of tools to build and run the program.

The [example report](examples/report.json) is already loaded. It uses JSON, a text format for structured data. Press Enter after each input.

- Type `s`, then `INV-104`. Compare SN-1001 with SN-1002.
- Type `b` to see the full list and `q` to quit.
- Optionally type `o` to open another report. Enter its local path without quotes. If the file fails to load, the previous report stays visible.

A single query without a menu also works with a screen reader. A screen reader reads text aloud.

```text
dotnet run -- --text examples/report.json INV-104
```

Use only fictional data in local JSON files up to 65536 bytes. Use up to 128 devices, each with a unique serial number. IDs use 1 to 32 characters (A to Z, 0 to 9 or hyphen). The [report format](examples/report.schema.json) describes the version 1 fields.

Test from the project folder with `dotnet run -- --self-test`. For more tests run `dotnet build`, then `python3 tests/check.py` with Python 3.11 or later. Exit code 0 means success.

- [Task 1](../../learning/TL-01/README.md)
- [Task 2](../../learning/TL-02/README.md)
- [Task 3](../../learning/TL-03/README.md)
- [Task 4](../../learning/TL-04/README.md)
- [Task 5](../../learning/TL-05/README.md)

</div>
