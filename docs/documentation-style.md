# Gestaltung von PDF- und Webdokumentation / PDF and web documentation style

[Deutsch](#deutsch) · [English](#english)

## Deutsch

Dieser Standard gilt für **alle Projekte auf Level 0, 1 und 2**, auf jeder
Plattform und in jeder Programmiersprache. Sobald ein Projekt Dokumentation
als PDF oder als Webseite erzeugt oder neu erstellt, gilt die passende Vorlage.
Das Projekt entscheidet weiterhin, welche Formate es anbietet. Die Regeln
betreffen die Dokumentation. Bedienoberflächen der Anwendungen behalten ihre
eigene Gestaltung. Archivierte Ausgaben und Prüfbelege bleiben erhalten.

Für jedes neue oder neu aufgelegte Programmierhandbuch ist der
[Lernteil für macOS, Windows und Linux/Ubuntu](programming-handbooks.md)
verbindlich. Nimm ihn und die Lösungen in das Inhaltsverzeichnis auf.
Verwende die [Übungsvorlage](../scripts/templates/documentation/programming-practice.md).

### Vorlagen auswählen

Die Grundlage ist der persönlich abgenommene Java-Probesatz aus Feldtest B.
Übernimm aus dem Level-0-Quellklon die passende Datei. Halte den Stand der
Vorlage mit der Commit-ID der Quelle oder der Prüfsumme im Projekt fest.
Ändere die gemeinsame Vorlage zuerst in Level 0. Pflege Beispiele, Begriffe
und Arbeitsabläufe im jeweiligen Projekt.

- **PDF** · Verwende die [Typst-Satzvorlage](../scripts/templates/documentation/handbook-style.typ).
  Lege sie neben die Handbuchquelle und folge dem [Beispiel für Import und Prüfung](runbooks/preset-e2e/shell-examples.md#pdf-example).
  Bei anderen Werkzeugen übertrage die Satzvorgaben vollständig in deren Vorlage.
- **Web und HTML** · Binde das [Stylesheet](../scripts/templates/documentation/documentation.css)
  nach den allgemeinen Stilen ein. Setze die Klasse `project-docs` auf den
  Dokumentationsbereich. Das [HTML-Beispiel](../scripts/templates/documentation/example.html)
  zeigt die Einbindung. Bei einem festen Erscheinungsbild des Anbieters wie
  bei GitHub-README-Dateien nutze die verfügbaren Strukturen und halte Grenzen fest.

### Navigation im PDF

Das gilt für jedes neue oder neu gesetzte PDF, auch für kurze Anleitungen.

1. Beginne auf Seite 1 mit dem Dokumenttitel. Direkt darunter stehen die
   unterstrichenen Links **Deutsch** und **English** in dieser Reihenfolge.
   Sie führen zum Anfang der jeweiligen Sprachfassung. Bei getrennten Dateien
   verlinken sie die jeweiligen Ausgaben. Prüfe beide Richtungen.
2. Zeige direkt danach das **Inhaltsverzeichnis / Contents** mit verlinkten
   Überschriften und Seitenzahlen. Erzeuge es aus den Überschriften neu.
   Führe erst die deutschen, danach die englischen Kapitel auf. Bei einer
   kurzen Anleitung genügt ein kompaktes Verzeichnis auf derselben Seite.
3. Setze auf jeder Inhaltsseite die Sprachwahl direkt unter die erste
   Überschrift. Ergänze daneben den Rücksprung zum Inhaltsverzeichnis.
   Die Links gehören in die Lesereihenfolge vor den ersten Absatz. Halte
   bei Seitenumbrüchen Überschrift und Navigation zusammen.
4. Prüfe nach dem letzten Umbruch auf jeder Seite, ob die Links oben stehen.
   Vergleiche die Seitenzahlen und Sprungziele mit dem Inhalt. Prüfe die
   Reihenfolge mit der Tabulatortaste und öffne die Links mit der Eingabetaste.
   Halte automatische und persönliche Prüfungen getrennt fest.

### So sieht die Dokumentation aus

| Element | PDF | Web und HTML |
|---|---|---|
| Fließtext | New Computer Modern, 13,5 pt | New Computer Modern, 1,125 rem, Zeilenhöhe 1,53 |
| Überschriften 1 bis 3 | New Computer Modern fett, 24 / 18 / 15 pt | Dieselbe Familie fett, 2 / 1,5 / 1,25 rem |
| Befehle, Code, Tasten und Ausgaben | DejaVu Sans Mono, 10 pt, ohne Ligaturen | DejaVu Sans Mono, 1 rem, ohne Ligaturen |
| Text und Hintergrund | Dunkelblau `#12304a` auf Weiß | Gleiche Farben im hellen Standarddesign |
| Überschriften und Links | Blau `#084d89`, Links unterstrichen | Ebenso, dazu sichtbarer Tastaturfokus |
| Befehlsblöcke | Hellblau `#edf5ff` mit blauem Rand links | Ebenso, lange Zeilen dürfen sichtbar umbrechen |
| Seitenaufbau | Seitenformat, Ränder und Seitenzählung der Vorlage | Flexible Breite mit höchstens 72 Zeichenbreiten im Textbereich |

Eine Ligatur verbindet mehrere Zeichen optisch. Bei Befehlen müssen alle
Zeichen einzeln erkennbar und kopierbar bleiben. Die Einheit `rem` richtet
sich nach der Grundschriftgröße der Webseite. Respektiere die Einstellungen
der Lesenden für Schriftgröße, Zoom und Kontrast. Übertrage keine festen
Seitenmaße, Fußzeilen oder Seitenumbrüche ins Web.

Bette beide Schriften ins PDF ein. Stelle sie im Web über das Projekt bereit,
wenn die Lizenzen das erlauben. Prüfe dabei auch die fette Variante für
Überschriften. Die CSS-Datei enthält keine Schriftdateien und lädt keine
Drittanbieter nach. Ohne installierte oder bereitgestellte Schrift greift
eine Ersatzschrift. Prüfe die tatsächlich verwendete Schrift im Browser und
halte Abweichungen fest. Eine Ersatzschrift belegt keine optische Übereinstimmung.

Lege die freigegebenen Webschriften im Ordner `fonts` neben der CSS-Datei ab.
Die Vorlage erwartet `NewCM10-Web.otf` für normalen Text, `NewCM10-Bold.otf`
für Fettdruck und `DejaVuSansMono.ttf` für Code. Halte Quelle, Version,
Änderungen und Lizenz je Datei fest. Prüfe vor der Weitergabe die Bedingungen
für die jeweiligen Dateien und liefere die erforderlichen Hinweise mit.

**Browserprobe auf macOS** · Chromium lehnte die unveränderte Datei
`NewCM10-Regular.otf` aus dem [geprüften Typst-Stand](https://github.com/typst/typst-assets/tree/3e4a92a121f9bdb58601f12a96da471b52e37f33/files/fonts)
ab. Eine mit HarfBuzz 15.2.0 erzeugte Teilmenge funktionierte. Eine Teilmenge
enthält nur ausgewählte Zeichen. Für diese Probe verwendeten wir die
Unicode-Bereiche `0000–024F, 0300–036F, 1E00–1EFF, 2000–206F, 20A0–20CF,
2100–22FF`. Prüfe die Zeichen aller Sprachfassungen des Projekts und
erweitere die Auswahl bei Bedarf. Dieser Test ändert die PDF-Schriften nicht.

### Auf welchem Rechner beginne ich?

Diese Regeln gelten für Anleitungen in allen Projekten, auch für README,
Schnellstart und HTML. Schreibe für alle vier IT-Ausbildungsberufe ab dem
ersten Jahr. Dazu gehören Fachinformatikerinnen und Fachinformatiker
(Anwendungsentwicklung, Systemintegration, Daten- und Prozessanalyse,
Digitale Vernetzung), IT-System-Elektronikerinnen und IT-System-Elektroniker
sowie Kaufleute für IT-System-Management und für Digitalisierungsmanagement.

- Nenne bei lokalen Übungen vor dem ersten Start das Betriebssystem, den
  [Rechnernamen und die Prüfung](runbooks/preset-e2e/shell-examples.md#host-check)
  sowie den vollständigen Paketpfad. Ermittle den Namen auf dem Zielgerät.
  Verwende intern in der privaten Ausgabe den geprüften Wert. Nutze öffentlich
  ein klar benanntes Beispiel ohne private Namen und Pfade.
- Kennzeichne für jeden Block das Terminalfenster, die Umgebung und die Shell.
  Erkläre Wechsel zwischen Host, Container und entferntem Rechner. Zeige den
  Rückweg. Der Host ist der Rechner, auf dem die Umgebung gestartet wird.
- Zeige [PowerShell 7 mit ausgeschriebenen Cmdlets](runbooks/preset-e2e/shell-examples.md#ps-01)
  zuerst, Bash gesondert. Erkläre, was als Block oder zeilenweise einzugeben
  ist, was erscheinen soll und wie man bei einer Abweichung vorgeht.
  Ein Namensvergleich hilft bei der Orientierung und ersetzt keine Identitätsprüfung.
- Teste aus dem Benutzerordner. Trenne Paket-, Quell- und Berichtsordner.
  Prüfe Dateinamen, Startrechte und die tatsächliche Zahl der Prüfsummen
  am gelieferten Paket. Gib den ersten Erfolg, einen typischen Fehler,
  die Korrektur und das Beenden an. Prüfe lange Zeilen nach dem Kopieren.

### Grafiken und Erstellung

Wenn eine Entscheidung, ein Ablauf oder eine Abhängigkeit mit einem Bild
leichter zu verstehen ist, liefere eine **gerenderte Mermaid-Grafik** mit.
Mermaid beschreibt Diagramme in Textform. Pflege die Quelle je Sprache im
Projekt, etwa [Paketprüfung auf Deutsch](../scripts/templates/documentation/package-check.de.mmd)
und [auf Englisch](../scripts/templates/documentation/package-check.en.mmd).
Rendere die Grafik lokal. Verwende eine statische SVG- oder gut lesbare
PNG-Datei im PDF und im Web. Erkläre die Aussage im Alternativtext und alle
Entscheidungswege im Fließtext. Beschrifte Pfeile und erkläre die Richtung.
Prüfe Kontrast, Lesereihenfolge, Vergrößerung und Umbrüche. Farbe allein
genügt nicht. Bei einer einfachen Eingabe reicht eine Textanleitung.

Der [optionale Weg mit Markdown, Pandoc und Typst](documentation-build.md)
nutzt dieselbe Satzvorlage wie direkt in Typst verfasste Handbücher.
Ändere die gepflegte Quelle und erzeuge die Ausgaben anschließend neu.

### Vor der Übergabe prüfen

1. Schreibe für Lernende ab dem ersten Ausbildungsjahr auf etwa B2-Niveau.
   Erkläre Fachwörter. Zeige Deutsch zuerst und danach gleichwertiges Englisch.
   Verlinke getrennte Sprachfassungen in beide Richtungen.
2. Vergleiche bei zwei Ausgaben dieselbe Anleitung in beiden Formaten.
   Stimmen Schritte, Befehle, Beispiele, Ergebnisse und Fehlerkorrekturen?
   Prüfe auch Überschriften, Linkziele, Lesereihenfolge und Textalternativen.
3. **PDF** · Prüfe jede Seite, eingebettete Schriften, Sprachwechsel und
   kopierte Befehle. Teste die Navigation mit der Tastatur im PDF-Programm.
4. **Web** · Verwende echte Überschriften, Listen, Tabellenköpfe und
   Sprachangaben. Prüfe Tastatur und Fokus, Kontrast, 200 % Textgröße und
   den [Umbruch bei 320 CSS-Pixeln](https://www.w3.org/TR/WCAG22/#reflow).
   Bei langen Befehlen müssen alle Zeichen beim Kopieren erhalten bleiben.
5. Dokumentiere je Ausgabe, welche anwendbaren Kriterien der
   [WCAG 2.2 AA](https://www.w3.org/TR/WCAG22/) geprüft wurden und was offen
   bleibt. Halte die [Dokumentationsauswirkung](documentation-governance.md)
   fest. Eine passende Schrift allein belegt keine Barrierefreiheit.

## English

This standard applies to **all Level 0, 1 and 2 projects**, platforms and
programming languages. Use the relevant template whenever a project creates
or rebuilds PDF or web documentation. Projects still choose which formats
to offer. Application interfaces keep their own design. Preserve archived
editions and evidence.

Every new or revised programming handbook requires the
[practice section for macOS, Windows and Linux/Ubuntu](programming-handbooks.md#english).
List the practice section and answers in the contents.
Use the [exercise template](../scripts/templates/documentation/programming-practice.md#english).

### Choose the templates

The approved Java proof from field test B is the reference. Copy the relevant
file from the Level 0 source checkout. Record its source commit or checksum
in the project. Make changes to the shared template in Level 0 first.
Keep examples, terms and workflows specific to the project.

- **PDF** · Use the [Typst template](../scripts/templates/documentation/handbook-style.typ).
  Place it beside the handbook source and follow the [import and review example](runbooks/preset-e2e/shell-examples.md#pdf-example).
  Other tools must implement the full typesetting rules in their templates.
- **Web and HTML** · Load the [stylesheet](../scripts/templates/documentation/documentation.css)
  after general styles. Apply `project-docs` to the documentation area.
  See the [HTML example](../scripts/templates/documentation/example.html).
  On platforms with fixed styling such as GitHub READMEs, use the available
  structure and record limitations.

### PDF navigation

Apply these rules to every new or rebuilt PDF, including short guides.

1. Start page 1 with the document title. Directly below it, place the
   underlined links **Deutsch** and **English**, in that order. They lead
   to the start of each edition. For separate files, link to each edition
   and check both directions.
2. Follow with **Inhaltsverzeichnis / Contents**, including linked headings
   and page numbers. Generate it from the headings. List German chapters
   first, then English chapters. Short guides may use a compact list on
   the same page.
3. Place the language links directly under the first heading of every content
   page. Add a link back to the contents beside them. Keep these links in the
   reading order before the first paragraph. Keep the heading and navigation
   together across page breaks.
4. After the final layout, check that the links appear at the top of each page.
   Compare page numbers and link targets with the text. Use Tab to check
   the order and Enter to open links. Record automatic and personal checks
   separately.

### Visual rules

| Element | PDF | Web and HTML |
|---|---|---|
| Body text | New Computer Modern, 13.5 pt | New Computer Modern, 1.125 rem, line height 1.53 |
| Headings 1 to 3 | New Computer Modern bold, 24 / 18 / 15 pt | Same bold family, 2 / 1.5 / 1.25 rem |
| Commands, code, keys and output | DejaVu Sans Mono, 10 pt, no ligatures | DejaVu Sans Mono, 1 rem, no ligatures |
| Text and background | Dark blue `#12304a` on white | Same colours in the default light theme |
| Headings and links | Blue `#084d89`, underlined links | Same style plus visible keyboard focus |
| Command blocks | Pale blue `#edf5ff` with a blue left border | Same style with visual wrapping for long lines |
| Page layout | Template page size, margins and page numbers | Flexible text area up to 72 character widths |

A ligature joins characters visually. Keep every command character distinct
and easy to copy. The `rem` unit scales with the page's base font size.
Respect readers' font size, zoom and contrast settings. Keep fixed page
dimensions, footers and page breaks in the PDF only.

Embed both fonts in the PDF. For the web, serve them from the project where
the licences allow it. Check the bold face for headings too. The stylesheet
contains no font files and makes no third-party requests. Browsers use a
fallback when the font is unavailable. Inspect the fonts actually rendered
and record differences. A fallback does not establish a visual match.

Place approved web fonts in the `fonts` folder next to the CSS file. It
expects `NewCM10-Web.otf` for regular text, `NewCM10-Bold.otf` for bold
and `DejaVuSansMono.ttf` for code. Record the source, version, changes and
licence of each file. Check distribution terms for each file and include
the required notices before sharing.

**Browser check on macOS** · Chromium rejected the original
`NewCM10-Regular.otf` from the [tested Typst revision](https://github.com/typst/typst-assets/tree/3e4a92a121f9bdb58601f12a96da471b52e37f33/files/fonts).
A subset created with HarfBuzz 15.2.0 worked. A subset contains only selected
characters. This test used Unicode ranges `0000–024F, 0300–036F, 1E00–1EFF,
2000–206F, 20A0–20CF, 2100–22FF`. Check the characters in every language
edition of the project and expand the selection as needed. This test
leaves the PDF fonts unchanged.

### Which computer do I start on?

These rules cover instructions in all projects, including READMEs, quick
starts and HTML. Write for first-year apprentices in all four IT occupations.
Include IT specialists in application development, system integration,
data and process analysis and digital networking, IT systems electronics
technicians, IT systems management clerks and digitalisation management clerks.

- Before starting a local exercise, state the operating system, the
  [computer name and check](runbooks/preset-e2e/shell-examples.md#host-check)
  and the full package path. Use the actual name checked on the target
  computer for private copies. Use clearly marked examples without private
  names or paths for public material.
- Label each block with the terminal window, environment and shell.
  Explain how to move between the host, containers and remote computers
  and how to return. The host is the computer running the environment.
- Show [PowerShell 7 with full cmdlet names](runbooks/preset-e2e/shell-examples.md#ps-01)
  first and Bash separately. Say which lines to enter together, what to expect
  and what to do if the result differs. A name check helps readers find their
  way. It cannot verify a machine's identity.
- Start in the home folder. Distinguish the package, source and report folders.
  Check file names, execute permissions and the actual number of checksums
  in the delivered package. Cover first success, a common error, correction
  and exit. Test long lines after copying them.

### Diagrams and publishing

When a picture clarifies a decision, workflow or dependency, include a
**rendered Mermaid diagram**. Mermaid describes diagrams as text.
Keep the source for each language in the project, for example the package
check in [German](../scripts/templates/documentation/package-check.de.mmd)
and [English](../scripts/templates/documentation/package-check.en.mmd).
Render locally. Use a static SVG or readable PNG in both PDF and web editions.
State the main point in alternative text and explain every decision path
in the surrounding text. Label arrows and explain their direction. Check
contrast, reading order, zoom and line breaks. Avoid colour-only meaning.
Plain text is enough for a simple input.

The [optional Markdown, Pandoc and Typst workflow](documentation-build.md#english)
uses the same style as handbooks written directly in Typst.
Edit the maintained source and rebuild the outputs.

### Check before handoff

1. Write at about B2 level for first-year apprentices. Explain technical
   terms. Put German first and equivalent English second. Link separate
   language editions to each other.
2. When both formats exist, compare the same instructions. Check steps,
   commands, examples, results, error recovery, headings, link targets,
   reading order and text alternatives.
3. **PDF** · Check every page, embedded fonts, language changes and copied
   commands. Test keyboard navigation in the PDF viewer.
4. **Web** · Use semantic headings, lists, table headers and language tags.
   Test keyboard use, focus, contrast, 200% text size and
   [reflow at 320 CSS pixels](https://www.w3.org/TR/WCAG22/#reflow).
   Copy long commands and check that all characters remain intact.
5. For each output, record the applicable [WCAG 2.2 AA](https://www.w3.org/TR/WCAG22/)
   checks and any gaps. Record the [documentation impact](documentation-governance.md).
   Typography alone cannot establish accessibility.
