# __NAME__ · Prüfliste erproben / Try a checklist

<div lang="de">

## Deutsch

Im IT-Team prüfen zwei Personen ein Geräteverzeichnis. Spec Kit ist ein Werkzeug für die Projektplanung. Ein Preset ist ein Regelpaket. Hier liefert es eine [Prüfliste](preset/templates/inventory-checklist.md) für die beiden Personen. Die [Paketbeschreibung](preset/preset.yml) verknüpft den Namen der Liste mit der Datei.

### Erster Versuch

Du brauchst PowerShell ab 7.4 und den Befehl `specify` aus Spec Kit ab Version 0.12.11. Prüfe mit `pwsh --version` und `specify --version` die verfügbaren Versionen. Fehlt ein Werkzeug, wende dich an die Ausbildungsleitung. Öffne im Projektordner ein Terminal. Zeige zuerst die Vorschau an. Sie ändert keine Dateien.

```text
pwsh -NoProfile -File ./Test-Preset.ps1 -Preview
```

Starte jetzt den Versuch.

```text
pwsh -NoProfile -File ./Test-Preset.ps1
```

1. Das Skript richtet einen eigenen Testordner ein. `add` installiert darin eine Kopie des lokalen Pakets.
2. `resolve` sucht die Datei zum Namen `inventory-checklist`. Das Skript vergleicht den Inhalt mit der Quelle und zeigt die Liste als Text. Wende die Fragen auf erfundene Daten an.
3. `remove` entfernt das Paket. Das Skript prüft, ob die Liste verschwunden ist und das Paketverzeichnis wieder leer ist.
4. Zum Schluss löscht das Skript seinen Testordner. Die Originaldateien bleiben erhalten.

Starte den Versuch nur mit vertrauten Dateien. Führe die einzelnen Schritte der Vorschau nicht im eigenen Projekt aus. Bei einem Fehler prüfe die Dateinamen und vergleiche die Paketbeschreibung mit einer unveränderten Kopie. Wiederhole danach den Versuch.

### Aufgaben

1. [Grundlagen](../../learning/PL-01/README.md)
2. [Fachinformatik](../../learning/PL-02/README.md)
3. [IT-System-Elektronik](../../learning/PL-03/README.md)
4. [IT-System-Management](../../learning/PL-04/README.md)
5. [Digitalisierungsmanagement](../../learning/PL-05/README.md)

</div>

<div lang="en">

## English

Two people on the IT team are checking a device register. Spec Kit is a project planning tool. A preset is a package of rules. Here it provides a [checklist](preset/templates/inventory-checklist.md) for both people. The [package description](preset/preset.yml) connects the checklist name to its file.

### First run

You need PowerShell 7.4 or later and the `specify` command from Spec Kit 0.12.11 or later. Check your versions with `pwsh --version` and `specify --version`. Ask your trainer if a tool is missing. Open a terminal in the project folder. First display the preview. It leaves files unchanged.

```text
pwsh -NoProfile -File ./Test-Preset.ps1 -Preview
```

Now run the exercise.

```text
pwsh -NoProfile -File ./Test-Preset.ps1
```

1. The script creates its own test folder. The `add` command installs a copy of the local package there.
2. The `resolve` command finds the file named `inventory-checklist`. The script compares the contents with the source and displays the list as text. Apply the questions to fictional records.
3. The `remove` command removes the package. The script checks that the checklist is gone and the registry of installed packages is empty again.
4. Finally, the script deletes its test folder. The original files stay in place.

Only run this exercise with trusted files. Avoid running individual preview steps in your own project. If an error occurs, check the file names and compare the package description with an unchanged copy. Then repeat the exercise.

### Tasks

1. [Basics](../../learning/PL-01/README.md)
2. [IT specialist](../../learning/PL-02/README.md)
3. [IT systems electronics](../../learning/PL-03/README.md)
4. [IT systems management](../../learning/PL-04/README.md)
5. [Digitalisation management](../../learning/PL-05/README.md)

</div>
