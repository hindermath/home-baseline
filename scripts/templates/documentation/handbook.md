# Darf ich das Paket starten? {#de}

Ein Paket enthält die Dateien für dein Programm. In dieser Übung entscheidest
du anhand der Angaben deiner Lehrkraft, ob du das Programm starten kannst.

## 1 · Welchen Rechner benutze ich?

Öffne auf deinem Rechner ein Terminal im Benutzerordner. Wähle einen der
beiden Befehle. Das Programm `hostname` zeigt den Namen deines Rechners an.

### PowerShell 7

```powershell
Start-Process -FilePath hostname -NoNewWindow -Wait -ErrorAction Stop
```

### Bash

```bash
hostname
```

## 2 · Wie entscheide ich?

Lies die Grafik von links nach rechts. Vergleiche zuerst den Namen und
den vollständigen Ordnerpfad mit deiner Anleitung. Stimmen beide überein,
prüfe jede Datei anhand der dort angegebenen Prüfsumme. Eine Prüfsumme ist
ein Wert, mit dem du Änderungen am Inhalt einer Datei erkennen kannst.

![Nur bei passendem Rechner, Ordner und allen Prüfsummen starten. Bei jeder Abweichung anhalten.](package-check.de.png){width=67%}

**Übung.** In deiner Anleitung steht der erfundene Name `lernplatz-07.local`.
Dein Terminal zeigt `lernplatz-03.local`. Was tust du?

**Lösung.** Halte an. Kläre mit deiner Lehrkraft, welches Gerät gemeint ist.
Prüfe dort erneut den Namen, den Ordner und alle Dateien. Fehlt eine Angabe
oder weicht eine Prüfsumme ab, starte das Programm nicht.

```{=typst}
#pagebreak()
#set text(lang: "en")
```

# Can I start the package? {#en}

A package contains the files for your program. In this exercise you use
your instructor's information to decide whether you can start the program.

## 1 · Which computer am I using?

Open a terminal in your home folder on your computer. Choose one of the
two commands. The program `hostname` displays your computer's name.

### PowerShell 7

```powershell
Start-Process -FilePath hostname -NoNewWindow -Wait -ErrorAction Stop
```

### Bash

```bash
hostname
```

## 2 · How do I decide?

Read the diagram from left to right. First compare the name and the full
folder path with your instructions. If both match, check each file against
the checksum in the instructions. A checksum is a value that helps you
detect changes to the contents of a file.

![Start only if the computer, folder and all checksums match. Stop if anything differs.](package-check.en.png){width=67%}

**Exercise.** Your instructions give the fictional name `lernplatz-07.local`.
Your terminal displays `lernplatz-03.local`. What do you do?

**Answer.** Stop. Ask your instructor which computer to use. Check the name,
folder and all files again on that computer. If any information is missing
or a checksum differs, do not start the program.
