# Vier Lernprojekte / Four learning projects · 1.1.0

[Start / Start](README.md) · [Q01–Q09](../../architecture/absdd-repository-template-ecosystem.md) · [PowerShell](powershell.md) · [Prüfprogramm / Test program](qualify.py)

<div lang="de">

## Deutsch

### Einsteigen

Die Grundaufgabe 01 dauert etwa 15 Minuten. Danach wählst du eine Vertiefung von etwa 25 Minuten. Die Zeiten helfen bei der Planung. Sie bewerten keine Leistung. Öffne im erzeugten Projekt zuerst die README und dann den passenden Ordner in `learning/`. Keine Aufgabe braucht Zugriff auf die private Ausbildungsbibliothek.

- StackLab (SL) erklärt eine Addition auf einem Stapel. SheetLab (SH) berechnet eine Formel mit dem Wert der Zelle A1.
- InventoryLab (IL) prüft Geräte im Hintergrund in einem einzigen Durchlauf. TerminalLab (TL) zeigt Befunde als Text. Beide enthalten fiktive Beispieldaten und laufen unabhängig.
- 02 behandelt Fachinformatik, 03 IT-System-Elektronik, 04 IT-System-Management und 05 Digitalisierungsmanagement. Texte beginnen auf Deutsch. Der englische Abschnitt folgt.

### Zwei Projekte verbinden

JSON speichert benannte Werte als Text. Der [Datenvertrag](apps/inventory/examples/report.schema.json) beschreibt das Berichtsformat. Du brauchst weder Netzwerk noch Datenbank. Starte die Befehle in zwei benachbarten, frisch erzeugten Projektordnern. Verwende einen freien Dateinamen.

1. In InventoryLab erzeugt `dotnet run -- examples/devices.json ../transfer.json` den Bericht.
2. In TerminalLab zeigt `dotnet run -- --text ../transfer.json INV-104` die Seriennummern SN-1001 und SN-1002. Für den Dialog starte `dotnet run`, gib `o` und dann den Pfad ein. Bestätige jede Eingabe mit der Eingabetaste.
3. Probiere einen fehlenden Pfad aus. Der Hinweis erklärt den Fehler. Der bisherige Bericht bleibt gekennzeichnet. Ein gültiger Bericht mit leerer Befundliste zeigt null Treffer.

Version 1 erlaubt höchstens 65 536 Bytes pro Datei und insgesamt 128 verschiedene Seriennummern. Das Programm prüft zusätzlich zur Struktur die Eindeutigkeit. Nutze nur erfundene Daten und eigene lokale Dateien. Die Beispiele enthalten keine Datenbank, keinen Webdienst und keinen automatisch installierten Systemdienst.

### Nachweise und Grenzen

Die folgenden Prüfergebnisse stammen vom 19.12.2026. Nach gesonderter Freigabe sind StackLab, SheetLab, InventoryLab und TerminalLab als private GitHub-Vorlagen der Version 1.1.0 aktiv. Den [Aktivierungsstand aller acht Vorlagen](README.md#aktive-github-vorlagen) haben wir am 28.12.2026 geprüft. Die privaten Prüfberichte gelten jeweils für den geprüften Stand. Änderungen erfordern eine erneute Prüfung der betroffenen Teile.

- **Q01–Q04.** Die beiden bisherigen MIT-Quellen bleiben unverändert. Die zwei neuen Programme sind eigener Code. InventarWorkerService und TuiVision sind fachliche Referenzen. Wir übernehmen daraus weder Quelltexte noch eine Laufzeitabhängigkeit. Nur ausdrücklich aufgeführte Dateien werden erzeugt. Vorschau, Umbenennung, unzulässige Eingaben und zwei frische Instanzen je Typ geprüft. Python und PowerShell erzeugten dieselben Prüfsummen.
- **Q05–Q06.** Alle vier Ziele bestanden Build und Selbsttest unter macOS 27.3 und im isolierten Linux-ARM64-Container. Je sechs erfolgreiche GitHub-Prüfungen für Push und Pull Request auf Windows 2022, macOS 15 und Ubuntu 22.04. Den echten Bericht und den leeren Fall prüfen die Volltests. Gitleaks ohne Fund, GSDB ohne offene Punkte. [Sicherheitsumfang](security.md). Der VoiceOver-Rotor in Safari erreichte bei allen vier lokal mit Pandoc als HTML erzeugten Grundaufgaben den Titel und die Überschriften Deutsch und Englisch. Die englische Einleitung war auswählbar. Im Terminal meldete VoiceOver die Seriennummern, den fehlenden Dateipfad, den bisherigen Bericht und die zweisprachigen Eingabehinweise der Rechenprogramme. Das ist eine Stichprobe. Spracherkennung, vollständige Terminalansagen und die GitHub-Darstellung sind damit nicht belegt.
- **Q07–Q08.** Home Baseline verwendet das Profil mit 15 Regelpaketen. Die vier eigenständigen Übungsinstanzen verwenden weiterhin das explizite [Profil mit acht Paketen](../../../scripts/config/spec-kit-governance-presets.json). Eine Aufnahme in die verwaltete Projektflotte erfordert eine neue Zuordnung. Beide Volltests prüften Installation, Auflösung und Statistik. Vier private Zielstatistiken sind aktuell. Bei der Übernahme die konkreten GitHub-Regeln, Dependabot-Läufe und Hauptzweige erneut prüfen.
- **Q09.** Ein eigener lokaler Codex-Prüfer verglich die Lerninhalte, beide Generatoren und die Funktion in isolierten Kopien. Die Stichprobe ersetzt keine didaktische Freigabe. Ausbildende suchen Lösungen anhand von Projekt, Version und Aufgabenkennung. Keine Lösungen in Lernprojekte kopieren. Die Verantwortlichen von Home Baseline pflegen die Generatoren. Vor einem Update neue Kopien erzeugen und prüfen. Bei Abweichungen die letzte freigegebene Version behalten.

### Zweite Etappe

Prüfe in CommandLab den Modulimport und fehlerhafte Eingaben, in PresetLab die Installation und Entfernung eines Regelpakets. Untersuche in SandboxLab die Herkunft und Zugriffsrechte der Build-Umgebung. Erprobe in HandoffLab eine fiktive Übergabe ohne externe Aktionen.

Die [vier weiteren Lernprojekte](qualification-stage2.md) haben eine eigene Versionsnummer und Freigabe. Die Nachweise für Version 1.1.0 gelten nur für die vier oben genannten Projekte.

</div>

<div lang="en">

## English

### Getting started

Allow about 15 minutes for exercise 01 and 25 minutes for one extension. Time helps planning and is never a grade. Start with the generated README and open the matching folder in `learning/`. No exercise requires the private teaching library.

- StackLab (SL) introduces addition on a stack. SheetLab (SH) evaluates a formula using cell A1.
- InventoryLab (IL) checks device records in a single background run. TerminalLab (TL) displays findings as text. Both include fictional data and work independently.
- Choose 02 for IT specialists, 03 for IT systems electronics technicians, 04 for IT systems management or 05 for digitalisation management. Each exercise starts in German and continues in English.

### Connecting two projects

JSON stores named values as text. The [data contract](apps/terminal/examples/report.schema.json) describes the report. No network or database is required. Use two fresh project folders under the same parent and an unused file name.

1. In InventoryLab run `dotnet run -- examples/devices.json ../transfer.json`.
2. In TerminalLab run `dotnet run -- --text ../transfer.json INV-104`. Expect SN-1001 and SN-1002. For interactive use run `dotnet run`, enter `o`, then the path. Press Enter after each input.
3. Try a missing path. The message explains the error and labels the previous report. A valid report with no findings displays zero matches.

Version 1 allows up to 65,536 bytes per file and 128 distinct serial numbers overall. The program checks uniqueness as well as structure. Use only fictional records and your own local files. The examples have no database, web service or automatically installed system service.

### Evidence and limits

The results below date from 19 December 2026. Following separate approval, StackLab, SheetLab, InventoryLab and TerminalLab are active private GitHub templates at version 1.1.0. We checked the [status of all eight templates](README.md#active-github-templates) on 28 December 2026. Private reports cover the revisions tested. Repeat affected checks after changes.

- **Q01–Q04.** The original two MIT sources are unchanged. The two new programs are original code. InventarWorkerService and TuiVision provide the concepts only. No code or runtime dependency is imported from them. Only listed files are generated. Tests covered preview, renaming, invalid inputs and two fresh instances per type. Python and PowerShell produced matching checksums.
- **Q05–Q06.** All four targets passed builds and self-tests on macOS 27.3 and in an isolated Linux ARM64 container. Each passed six hosted push and pull request checks on Windows 2022, macOS 15 and Ubuntu 22.04. Full checks cover actual exports and empty findings. Gitleaks found no leaks and GSDB had no open items. See [security scope](security.md). In Safari the VoiceOver rotor reached the title and both language headings in all four core exercises rendered locally with Pandoc. The English introduction was selectable. In Terminal, VoiceOver reported the serial numbers, the missing path, the previous report and bilingual input hints from the calculation programs. This sample does not prove speech language detection, complete terminal announcements or GitHub rendering.
- **Q07–Q08.** Home Baseline uses 15 presets. The four independent practice instances explicitly use the [eight-preset profile](../../../scripts/config/spec-kit-governance-presets.json). Joining the managed fleet requires a new profile decision. Both full checks covered installation, resolution and statistics. All four private ledgers are current. Recheck GitHub rules, Dependabot runs and default branches at delivery.
- **Q09.** An independent local Codex reviewer sampled materials, generator parity and behaviour in isolated copies. Teaching approval is separate. Instructors locate solutions by project, version and exercise ID. Keep solutions out of learner projects. Home Baseline maintainers own the generators. Create and test fresh copies before updating. Keep the last accepted version on drift.

### Second stage

Check module import and invalid input in CommandLab. Install and remove a rule package in PresetLab. Check the origin and permissions of the build environment in SandboxLab. Try a simulated handover without external actions in HandoffLab.

The [four additional learning projects](qualification-stage2.md) have their own version and approval. The evidence for version 1.1.0 covers only the four projects listed above.

</div>
