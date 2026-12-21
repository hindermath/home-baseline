# Übergabe im IT-Betrieb / IT handoff

<div lang="de">

## Deutsch

Bei der Inventur tragen zwei Geräte das Etikett INV-104. Das Betriebsteam meldet den Fund. Eine zweite Rolle prüft ihn. Du simulierst beide Rollen mit einer Textdatei. Es gibt keine Anmeldung, keinen KI-Dienst und keine Verbindung zu echten Geräten. Die Rollen sind frei eingegebene Beispiele. Sie beweisen keine Identität.

### Erste Schritte

Öffne ein Terminal im Projektordner. Das .NET SDK 11.0.101 enthält die Werkzeuge zum Bauen und Starten des Programms. Gib jede Zeile einzeln ein und drücke die Eingabetaste.

```text
dotnet run -- --self-test
dotnet run -- examples/accept.json
dotnet run -- examples/reject.json
dotnet run -- examples/abort.json
dotnet run -- examples/invalid.json
```

JSON ist ein Textformat mit benannten Werten. Nutze lokale UTF-8-Dateien ohne Startmarkierung bis 65 536 Bytes. Die Aufgabe `task` beginnt mit `INV-` und endet mit einer bis acht Ziffern. In `steps` stehen genau zwei Schritte mit Rolle (`role`) und Handlung (`action`).

1. Die Aufgabe ist ein Entwurf (`draft`). Das Betriebsteam (`operator`) reicht sie mit `submit` zur Prüfung ein. Der neue Zustand ist `pending`.
2. Die prüfende Person (`reviewer`) bestätigt mit `accept` oder lehnt mit `reject` ab. So entsteht `accepted` oder `rejected`. Alternativ bricht das Betriebsteam mit `abort` ab. Dann lautet der Zustand `aborted`.

Das Programm schreibt die Kennung, den Endzustand und das Protokoll (`log`) in das Terminal. Lies pro Schritt die laufende Nummer, die Rolle, die Handlung sowie den Zustand vorher und nachher. Bei einem gültigen Ablauf ist der Rückgabewert 0, auch bei Ablehnung oder Abbruch. Das letzte Beispiel ist absichtlich ungültig. Bei ungültigen Daten oder einer fehlenden Datei erhältst du den Wert 2 und kein Teilprotokoll. Prüfe [das gültige Beispiel](examples/accept.json) zum Vergleich. Ändere nur eigene Kopien. Verwende erfundene Daten.

### Aufgaben

- [01 Grundlagen](../../learning/HL-01/README.md)
- [02 Fachinformatik](../../learning/HL-02/README.md)
- [03 IT-System-Elektronik](../../learning/HL-03/README.md)
- [04 IT-System-Management](../../learning/HL-04/README.md)
- [05 Digitalisierungsmanagement](../../learning/HL-05/README.md)

</div>

<div lang="en">

## English

During an inventory check, two devices have the label INV-104. The operations team reports the finding. A second role checks it. You simulate both roles with a text file. There is no login, AI service or connection to real devices. Roles are sample inputs. They do not prove identity.

### First steps

Open a terminal in the project folder. The .NET SDK 11.0.101 includes the tools to build and run the program. Type each line separately and press Enter.

```text
dotnet run -- --self-test
dotnet run -- examples/accept.json
dotnet run -- examples/reject.json
dotnet run -- examples/abort.json
dotnet run -- examples/invalid.json
```

JSON stores named values as text. Use local UTF-8 files without a byte order mark up to 65,536 bytes. The task ID (`task`) starts with `INV-` and ends with one to eight digits. The list `steps` contains exactly two steps with a role (`role`) and an action (`action`).

1. The task starts as a `draft`. The operations team (`operator`) sends it for review with `submit`. The new state is `pending`.
2. The `reviewer` can confirm with `accept` or decline with `reject`. This produces `accepted` or `rejected`. Alternatively, the operator can use `abort`. The result is `aborted`.

The program prints the ID, final state and event record (`log`) in the terminal. For each step read the number, role, action and states before and after the action. A valid sequence returns 0, even for rejection or cancellation. The last example is invalid on purpose. Invalid data or a missing file returns 2 with no partial record. Compare with [the valid example](examples/accept.json). Edit only your copies. Use fictional data.

### Tasks

- [01 Basics](../../learning/HL-01/README.md)
- [02 IT specialists](../../learning/HL-02/README.md)
- [03 IT systems electronics](../../learning/HL-03/README.md)
- [04 IT systems management](../../learning/HL-04/README.md)
- [05 Digitalisation management](../../learning/HL-05/README.md)

</div>
