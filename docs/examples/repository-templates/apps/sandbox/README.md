# Isoliert bauen und prüfen / Build and test in isolation

<div lang="de">

## Deutsch

Bei einer Inventur meldet das Testprogramm die erfundene Nummer INV-104. Deine Aufgabe ist, die Umgebung zu prüfen, in der es läuft. Ein Container ist ein eigener Bereich für ein Programm. Sein Image ist das Startpaket. Das [Baurezept](Containerfile) beginnt mit `scratch`, einem leeren Dateisystem. Es fügt nur das [Testprogramm](probe.go) hinzu. Ein echter Bestand oder ein fremdes Basisimage ist nicht nötig.

### Start im Projektordner

Öffne ein Terminal. Gib die erste Zeile ein und drücke die Eingabetaste. Mit PowerShell ab 7.4 kannst du so vor dem Bau prüfen, ob der Quelltext und das Rezept den vorgesehenen SHA-256-Prüfsummen entsprechen. Eine Prüfsumme ist ein Vergleichswert für den Dateiinhalt. Bewahre die Zeilenenden LF aus dem Projekt. Nutze eine vertrauenswürdige Kopie des Skripts.

```text
pwsh -NoProfile -File ./Test-Sandbox.ps1 -CheckOnly
pwsh -NoProfile -File ./Test-Sandbox.ps1 -OutputDirectory ../proof
```

Die zweite Zeile braucht Go zum Übersetzen des Codes, eine laufende lokale Podman-Umgebung für Linux ARM64 oder AMD64 und Syft für die Software-Stückliste. Getestet mit Go 1.27.5, Podman 6.2.1 und Syft 1.58.0. Wähle einen neuen Ordner anstelle von `../proof`, wenn dieser schon existiert. Ohne `-OutputDirectory ../proof` erscheint nur die Zusammenfassung.

### Ergebnisse lesen

1. Zwei lokale Bauvorgänge erzeugen mit denselben Werkzeugen dasselbe Programm und dieselbe Image-ID. Das Rezept braucht kein Netzwerk. Der Container erhält keinen Zugriff auf deine Projektordner oder Steueranschlüsse.
2. Die [Probe](probe.go) prüft die Benutzer- und Gruppennummer 65532, fehlende Sonderrechte, gesperrte Rechteerweiterung, das schreibgeschützte Stammdateisystem und das Fehlen externer Netzanschlüsse. Bei Erfolg erscheint `INV-104 OK`. Die Grenzen betragen 128 MiB Speicher und 64 Prozesse.
3. Im zweiten Lauf ist das Stammdateisystem absichtlich beschreibbar. Die Probe muss dies erkennen und mit Wert 2 abbrechen. Sie ändert keine Datei. Nur wenn auch diese Gegenprobe gelingt, endet das Skript mit Wert 0.
4. Öffne `proof.json` für die Prüfdaten und `sbom.cdx.json` für die Software-Stückliste im Format CycloneDX. JSON speichert benannte Werte als Text. Die Stückliste zeigt die erkannten Bestandteile. Prüfe bekannte Sicherheitslücken vor einem Einsatz separat. Zeit und Kennung der Stückliste können je Lauf abweichen.

Das Skript entfernt den temporären Image-Namen und die Arbeitsdateien. Bewahre nur die benötigten Nachweise auf. Bei einer Abweichung prüfe zuerst die Eingabedateien, Werkzeugversionen und die lokale Podman-Umgebung.

### Aufgaben

- [01 Grundlagen](../../learning/SB-01/README.md)
- [02 Fachinformatik](../../learning/SB-02/README.md)
- [03 IT-System-Elektronik](../../learning/SB-03/README.md)
- [04 IT-System-Management](../../learning/SB-04/README.md)
- [05 Digitalisierungsmanagement](../../learning/SB-05/README.md)

</div>

<div lang="en">

## English

During an inventory check, a test program reports the fictional number INV-104. Your task is to verify the environment in which it runs. A container is a separate space for a program. Its image is its start package. The [build recipe](Containerfile) starts with `scratch`, an empty file system. It adds only the [test program](probe.go). You need no actual inventory or external base image.

### Start in the project folder

Open a terminal. Type the first line and press Enter. With PowerShell 7.4 or newer, this checks the source code and recipe against their expected SHA-256 hashes before the build. A hash is a value used to compare file contents. Keep the project's LF line endings. Use a trusted copy of the script.

```text
pwsh -NoProfile -File ./Test-Sandbox.ps1 -CheckOnly
pwsh -NoProfile -File ./Test-Sandbox.ps1 -OutputDirectory ../proof
```

The second line needs Go to compile the code, a running local Podman environment for Linux ARM64 or AMD64, and Syft for the software bill of materials. Tested with Go 1.27.5, Podman 6.2.1 and Syft 1.58.0. Choose a new folder instead of `../proof` if it already exists. Omit `-OutputDirectory ../proof` for a summary only.

### Read the results

1. Two local builds use the same tools to produce the same program and image ID. The recipe needs no network. The container has no access to your project folders or control sockets.
2. The [probe](probe.go) checks the user and group ID 65532, absence of special permissions, blocked privilege increases, a read-only root file system and no external network interfaces. Success shows `INV-104 OK`. Limits are 128 MiB of memory and 64 processes.
3. In the second run, the root file system is writable on purpose. The probe must detect this and exit with code 2. It changes no file. The script returns 0 only if this negative test also works.
4. Open `proof.json` for the checks and `sbom.cdx.json` for the software bill of materials in CycloneDX format. JSON stores named values as text. The inventory shows detected components. Check known vulnerabilities separately before use. The time and ID of the inventory can vary between runs.

The script removes its temporary image tag and working files. Keep only the evidence you need. If the check fails, first inspect the input files, tool versions and local Podman environment.

### Tasks

- [01 Basics](../../learning/SB-01/README.md)
- [02 IT specialists](../../learning/SB-02/README.md)
- [03 IT systems electronics](../../learning/SB-03/README.md)
- [04 IT systems management](../../learning/SB-04/README.md)
- [05 Digitalisation management](../../learning/SB-05/README.md)

</div>
