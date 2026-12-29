# Vom Markdown zum PDF / From Markdown to PDF

[Deutsch](#deutsch) · [English](#english)

## Deutsch

Dieser Weg ist optional. Du pflegst Text und Beispiele in Markdown.
Pandoc übersetzt sie in die Satzsprache Typst. Typst gestaltet daraus
das PDF nach dem [gemeinsamen Standard](documentation-style.md).

Die kurze Paketprüfung zeigt den Satz. Für ein Programmierhandbuch
ergänze vor dem Export den [verbindlichen Lernteil](programming-handbooks.md).
Füge die Übungen in den jeweiligen Sprachteil ein. Setze die Lösungen
beider Sprachen ans Ende und prüfe danach Navigation und Umbrüche erneut.

### Beispiel vorbereiten

1. Prüfe, ob Pandoc und Typst verfügbar sind. Der Beispielbau auf macOS
   verwendete Pandoc 3.15 und Typst 0.15.1. Halte die verwendeten Versionen fest.
2. Lege einen neuen, leeren Arbeitsordner an. Kopiere aus dem Level-0-Quellklon
   die [Übung](../scripts/templates/documentation/handbook.md),
   [Hauptdatei](../scripts/templates/documentation/handbook.typ),
   [Satzvorlage](../scripts/templates/documentation/handbook-style.typ)
   und beide Grafiken auf [Deutsch](../scripts/templates/documentation/package-check.de.png)
   und [Englisch](../scripts/templates/documentation/package-check.en.png) hinein.
   Öffne dort ein Terminal. Der nächste Schritt schreibt `body.typ` und
   `handbook.pdf` neu. Nutze nur geprüfte Quellen.
3. Wähle unten einen Befehlsblock und führe ihn vollständig aus. Die Option
   `--ignore-system-fonts` verwendet hier die mit Typst gelieferten Schriften.
   Bei einer Fehlermeldung prüfe Programmversionen und Arbeitsordner.
   Verwende keine ältere Ausgabe als Ergebnis des neuen Laufs.

### Projekt anpassen und prüfen

Ändere die Übung in `handbook.md` sowie Titel und Fußzeile in `handbook.typ`.
Die Datei `body.typ` entsteht bei jedem Lauf neu. Der Abschnitt `{=typst}`
vor dem englischen Text schaltet die Sprache um. Lass die Marken `{#de}` und `{#en}` an den
ersten Überschriften ihrer Sprache stehen. In Typst heißen sie `<de>` und
`<en>`. Die Vorlage erzeugt Seite 1 mit Sprachwahl und Inhaltsverzeichnis
aus den ersten beiden Überschriftenebenen. Die Übung beginnt auf Seite 2,
die Übersetzung auf Seite 3. Prüfe alle 14 Links in diesem Beispiel.

Die Vorlage ergänzt die Navigation unter jeder Überschrift der ersten
Ebene. Plane längere Kapitel so, dass jede neue Seite mit einer Überschrift
beginnt. Bei einer kleineren Überschrift füge direkt darunter im Typst-Block
`#navigation()` ein. Importiere dafür auch `navigation` aus der Satzvorlage.
Kontrolliere den fertigen Umbruch nach den [Navigationsregeln](documentation-style.md#navigation-im-pdf).

Die Grafiken liegen fertig vor. Bei Änderungen bearbeite die Mermaid-Quellen
auf [Deutsch](../scripts/templates/documentation/package-check.de.mmd) und
[Englisch](../scripts/templates/documentation/package-check.en.mmd).
Erzeuge beide PNG-Dateien mit dem lokalen Mermaid-Werkzeug des Projekts
neu und halte dessen Version fest. Pandoc bindet hier fertige Bilder ein.
Prüfe alle Wege in Bild, Alternativtext und Erklärung. Prüfe außerdem die
Schriftarten, die Lesereihenfolge und die kopierten Befehle. Die Option
`ua-1` fordert den PDF-Standard PDF/UA-1 für barrierefreie Dokumente an.
Die [Prüfung der anwendbaren WCAG-Kriterien](documentation-style.md#vor-der-übergabe-prüfen)
bleibt erforderlich.

## English

This workflow is optional. Maintain the text and examples in Markdown.
Pandoc converts them into the Typst typesetting language. Typst creates
a PDF using the [shared style](documentation-style.md#english).

The short package check demonstrates typesetting. For a programming handbook,
add the [required practice section](programming-handbooks.md#english) before
export. Insert exercises into each language section. Put answers for both
languages last and check the navigation and page breaks again.

### Prepare the example

1. Check that Pandoc and Typst are available. The macOS example used
   Pandoc 3.15 and Typst 0.15.1. Record your versions.
2. Create an empty working folder. Copy the [exercise](../scripts/templates/documentation/handbook.md),
   [main file](../scripts/templates/documentation/handbook.typ),
   [style](../scripts/templates/documentation/handbook-style.typ)
   and both images in [German](../scripts/templates/documentation/package-check.de.png)
   and [English](../scripts/templates/documentation/package-check.en.png)
   from the Level 0 source checkout. Open a terminal in that folder.
   The next step overwrites `body.typ` and `handbook.pdf`. Use reviewed sources only.
3. Choose one command block below and run the entire block. Here,
   `--ignore-system-fonts` uses the fonts bundled with Typst. If an error
   occurs, check the program versions and working folder. Discard stale output
   when assessing a new build.

### Adapt and check your project

Edit the exercise in `handbook.md` and the title and footer in `handbook.typ`.
Each build regenerates `body.typ`. The `{=typst}` section before the English
text switches languages. Keep `{#de}` and `{#en}` on the first heading of
each language. Typst calls them `<de>` and `<en>`. The template creates
page 1 with language links and contents based on the first two heading
levels. The exercise starts on page 2 and its translation on page 3.
Check all 14 links in this example.

The template adds navigation below each first-level heading. Plan longer
chapters so each new page starts with a heading. For a lower-level heading
at the top of a page, add `#navigation()` in a Typst block directly below
it. Also import `navigation` from the style file for this purpose.
Check the final layout against the [navigation rules](documentation-style.md#pdf-navigation).

The example includes the finished images. To change the diagrams, edit
the Mermaid sources in [German](../scripts/templates/documentation/package-check.de.mmd)
and [English](../scripts/templates/documentation/package-check.en.mmd).
Rebuild both PNG files with the project's local Mermaid tool and record
its version. Pandoc embeds the finished images here. Check every path in
the images, alternative text and explanations. Also check the fonts,
reading order and copied commands. The `ua-1` option requests the PDF/UA-1
standard for accessible documents. You still need to
[check applicable WCAG criteria](documentation-style.md#check-before-handoff).

## PowerShell 7

```powershell
$options = @{ NoNewWindow = $true; Wait = $true; PassThru = $true; ErrorAction = 'Stop' }
$convert = '--from=markdown --to=typst --wrap=none --output=body.typ handbook.md'
$export = Start-Process @options -FilePath pandoc -ArgumentList $convert
if ($export.ExitCode -ne 0) { throw 'Pandoc' }
$compile = 'compile --ignore-system-fonts --pdf-standard ua-1 handbook.typ handbook.pdf'
$build = Start-Process @options -FilePath typst -ArgumentList $compile
if ($build.ExitCode -ne 0) { throw 'Typst' }
Get-FileHash -LiteralPath ./handbook.pdf -Algorithm SHA256
```

## Bash

```bash
pandoc --from=markdown --to=typst --wrap=none --output=body.typ handbook.md &&
  typst compile --ignore-system-fonts --pdf-standard ua-1 handbook.typ handbook.pdf
```
