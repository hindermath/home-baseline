# Beispiele mit Bash und PowerShell 7 / Bash and PowerShell 7 examples

## Deutsch

Diese Beispiele ergänzen das [E2E-Runbook](README.md). Wähle pro Schritt **eine** Shell. Bash-Beispiele gelten für macOS und Linux einschließlich WSL2. PowerShell-Beispiele verwenden PowerShell 7 (`pwsh`), nicht Windows PowerShell 5.1. PowerShell auf macOS ist kein Windows-Test. Starte im bereits genehmigten, isolierten Test-HOME. Passe Beispielpfade, Programme und Ports an den Auftrag an; ein leerer oder fehlender Beleg ist kein Pass.

- [Vorbereitung und Bootstrap](#setup-example): Revision und Hash prüfen; die nativen Bootstrap-Anleitungen zeigen Aufbau und Vorschau.
- [Runner und Phasenstatus](#state-example): Eine vorhandene Zustandsdatei lesend prüfen. Das prüft das Datenformat, nicht die fachliche Abnahme oder eine Startfreigabe.
- [CLI, Dialog und TUI](#cli-example) (A/B): Erfolgs- und Fehlerfall ausführen und Exitcodes direkt ablesen. Dialog und TUI getrennt ohne Umleitung in einem interaktiven Terminal starten. Tastensequenz und Wiederherstellung des Terminalmodus im Lernprüfblatt festhalten.
- [HTTP und Browser](#http-example) (C/D): Zuerst den [Dienst prüfen](#service-check), dann die bestätigte Anwendung anfragen. Erwarte nacheinander HTTP 200 mit 0.5, HTTP 400 mit Fehlertext und HTTP 200 mit 3. Danach die lokale Startseite im Browser öffnen und Fehlerkorrektur und Tastaturbedienung selbst prüfen.
- [PDF und Abschlussbeleg](#pdf-example) (A–D): Typst ist ein Beispiel, keine Pflicht. Nur mit lokal freigegebener Quelle und installiertem Werkzeug bauen. Hash der endgültigen Datei erfassen; automatische Strukturprüfung, Sicht- und Tastaturprüfung getrennt berichten. Im Laufbericht Shell, tatsächlichen Befehl und Ergebnis notieren.

## English

These examples supplement the [E2E runbook](README.md#end-to-end-test-of-all-spec-kit-presets). Choose **one** shell per step. Bash examples are for macOS and Linux including WSL2. PowerShell examples use PowerShell 7 (`pwsh`), not Windows PowerShell 5.1. PowerShell on macOS is not a Windows test. Start in the approved, isolated test HOME. Adapt sample paths, binaries and ports to the request; empty or missing evidence is not a pass.

- [Setup and bootstrap](#setup-example): Check revision and digest; the native bootstrap guides cover setup and preview.
- [Runner and phase state](#state-example): Read-only check an existing state file. This checks its format, not substantive acceptance or permission to start.
- [CLI, dialogue and TUI](#cli-example) (A/B): Run one successful and one failing case and read each exit code immediately. Start the dialogue and TUI separately in an interactive terminal without redirection. Record keystrokes and restoration of terminal mode in the learner review sheet.
- [HTTP and browser](#http-example) (C/D): First [check the service](#service-check), then query the verified app. Expect HTTP 200 with 0.5, HTTP 400 with an error message and HTTP 200 with 3. Then open the local home page in a browser and personally check keyboard use and error recovery.
- [PDF and closeout evidence](#pdf-example) (A–D): Typst is an example, not a requirement. Build only from an approved local source with installed tools. Record the final digest and report automated structure, visual and keyboard checks separately. Record the shell, actual command and result in the run report.

<a id="ps-01"></a>

## PS-01 · Nur Cmdlets / Cmdlets only

**DE** · Ein Cmdlet ist ein PowerShell-Befehl wie `Get-Location`. Schreibe
jeden Befehlsnamen vollständig aus. Verwende keine Aliase wie `cd` oder `ls`,
keine direkten Programm- oder Skriptaufrufe und keine versteckten Shell-Befehle.
Variablen, Schleifen und Bedingungen gehören zur PowerShell-Sprache.

- Wechsle mit `Set-Location -LiteralPath` in den angegebenen Ordner.
  Prüfe ihn mit `Get-Location` und die Dateien mit `Test-Path`.
- Vergleiche jede SHA-256-Prüfsumme aus `Get-FileHash` mit dem Sollwert.
  Nutze für HTTP `Invoke-WebRequest`
  oder `Invoke-RestMethod`. Die Beispiele mit `curl` gehören zu Bash.
- Starte notwendige externe Programme mit `Start-Process`. `-NoNewWindow`
  hält den Dialog im selben Terminal. `-Wait` wartet auf das Ende.
  `-PassThru` liefert das Prozessobjekt. Lies daran `ExitCode` ab.
- Trenne die Blöcke für PowerShell und Bash auch bei der Fehlerkorrektur.
  In PowerShell zeigt `Write-Output -InputObject $run.ExitCode` den
  Zahlenwert des beendeten Prozesses `$run`. `$?` meldet hier nur wahr
  oder falsch. In Bash zeigt `printf '%s\n' "$?"` den Rückgabecode in
  einer eigenen Zeile. Frage ihn sofort ab. Ein anderer Befehl ersetzt
  den Wert. Erkläre die Bedeutung am jeweiligen Programm.
- Prüfe jeden Befehlsnamen in einer frischen Sitzung mit `Get-Command`.
  Der Befehlstyp muss `Cmdlet` sein. Kopiere danach die Beispiele beider
  Sprachen aus Schnellstart und PDF und vergleiche die Ergebnisse am Paket.

**EN** · A cmdlet is a PowerShell command such as `Get-Location`. Spell
out each command name. Do not use aliases such as `cd` or `ls`, direct
program or script calls, or hidden shell commands. Variables, loops and
conditions are part of the PowerShell language.

- Enter the stated folder with `Set-Location -LiteralPath`. Check the
  folder with `Get-Location` and the files with `Test-Path`.
- Compare each SHA-256 hash from `Get-FileHash` with its expected value.
  Use `Invoke-WebRequest` or
  `Invoke-RestMethod` for HTTP. Keep `curl` examples in Bash.
- Launch required external programs with `Start-Process`. `-NoNewWindow`
  keeps the dialogue in the same terminal. `-Wait` waits for the program
  to finish. `-PassThru` returns the process object. Read its `ExitCode`.
- Keep PowerShell and Bash blocks separate even during recovery.
  In PowerShell, `Write-Output -InputObject $run.ExitCode` shows the
  numeric code of the finished process `$run`. Here `$?` only indicates
  true or false. In Bash, `printf '%s\n' "$?"` prints the exit code on
  a separate line. Read it immediately. Another command replaces the
  value. Explain its meaning for the specific program.
- Check every command name in a fresh session with `Get-Command`.
  The command type must be `Cmdlet`. Then copy both language versions
  from the quick start and PDF and compare the results on the package.

```powershell
Get-Command Set-Location, Get-Location, Test-Path, Get-FileHash, Start-Process, Invoke-WebRequest |
    Select-Object Name, CommandType
```

<a id="host-check"></a>

## Rechner vor dem Start prüfen / Check the computer before launch

**Deutsch** · Öffne auf deinem Rechner ein Terminal im Benutzerordner.
Wähle eine Shell. Das Programm `hostname` zeigt an, wie der Rechner in
dieser Umgebung heißt. `Start-Process` startet es in PowerShell im selben
Fenster. Vergleiche den vollständigen Namen mit der privaten Anleitung,
einschließlich einer Endung wie `.local`. `lernplatz-07.local` ist ein
erfundenes Beispiel. Bei einem anderen Namen halte vor dem Ordnerwechsel
an und prüfe mit deiner Lehrkraft, welches Gerät gemeint ist.

**English** · Open a terminal on your computer in your home folder.
Choose one shell. The program `hostname` shows the computer name in the
current environment. In PowerShell, `Start-Process` runs it in the same window.
Compare the full name with the private guide, including a suffix such as
`.local`. The name `lernplatz-07.local` is fictional. If the names differ,
stop before changing folders and check the intended device with your instructor.

### Host · PowerShell 7

```powershell
Start-Process -FilePath hostname -NoNewWindow -Wait -ErrorAction Stop
```

### Host · Bash

```bash
hostname
```

**Container** · Wiederhole die Prüfung nach dem Wechsel im Container.
Sein interner Rechnername kann vom Namen auf dem Host und von der
Bezeichnung in Podman abweichen. Vergleiche immer die Werte derselben
Umgebung. Fehlt `hostname` unter Linux, lies den Namen dort mit dem
passenden Block. Stoppe bei fehlender oder leerer Ausgabe.

**Container** · Repeat the check after entering the container. Its internal
name can differ from the host name and the name in Podman. Compare values
from the same environment. If Linux lacks `hostname`, use the matching
block below. Stop if the result is missing or empty.

### Linux · PowerShell 7

```powershell
Get-Content -LiteralPath /proc/sys/kernel/hostname -ErrorAction Stop
```

### Linux · Bash

```bash
cat /proc/sys/kernel/hostname
```

<a id="setup-example"></a>

## Vorbereitung und Bootstrap / Setup and bootstrap

[macOS/Linux mit Bash](../security-baseline-integration-test.md#macos-und-ubuntuwsl2) ·
[Windows mit PowerShell 7](../security-baseline-integration-test.md#windows)

Im Level-0-Quellklon ausführen. Die verlinkten Beispiele erklären die Isolation. Wähle für A–D das Profil `constitution-fifteen-governance-presets`. / Run in the Level 0 source checkout. The linked examples illustrate isolation. Select `constitution-fifteen-governance-presets` for A–D.

```powershell
$git = Start-Process -FilePath git -ArgumentList 'rev-parse HEAD' -NoNewWindow -Wait -PassThru -ErrorAction Stop
if ($git.ExitCode -ne 0) { throw 'Git revision unavailable.' }
$matrix = 'scripts/config/spec-kit-constitution-governance-presets.json'
Get-FileHash -LiteralPath $matrix -Algorithm SHA256 -ErrorAction Stop | Select-Object -ExpandProperty Hash
```

```bash
git rev-parse HEAD || exit
matrix=scripts/config/spec-kit-constitution-governance-presets.json
if command -v sha256sum >/dev/null; then
  sha256sum "$matrix"
else
  shasum -a 256 "$matrix"
fi
```

<a id="state-example"></a>

## Runner und Phasenstatus / Runner and phase state

Ersetze im Testprojekt den Beispielpfad. Setze `$baseCommit` in der gewählten
Shell auf die geprüfte vollständige Git-ID des Ausgangsstands für Schema 1.2.

Replace the sample path in the test project. In your chosen shell set
`$baseCommit` to the verified full starting commit ID for schema 1.2.

```powershell
$state = 'specs/001-calculator/autonomous-run-state.json'
$checks = '.specify/presets/autonomous-run-governance/scripts'
$validator = Join-Path $checks 'validate-autonomous-run-state.ps1'
if ($baseCommit -notmatch '^[0-9a-fA-F]{40}$') { throw 'Check the base commit.' }
$arguments = '-NoProfile -File "{0}" -State "{1}" -BaseCommit {2}' -f $validator, $state, $baseCommit
$check = Start-Process -FilePath pwsh -ArgumentList $arguments -NoNewWindow -Wait -PassThru -ErrorAction Stop
if ($check.ExitCode -ne 0) { throw 'State validation did not pass.' }
```

```bash
state='specs/001-calculator/autonomous-run-state.json'
checks='.specify/presets/autonomous-run-governance/scripts'
bash "$checks/validate-autonomous-run-state.sh" --state "$state" --base-commit "$baseCommit"
```

<a id="cli-example"></a>

## CLI, Dialog und TUI / CLI, dialogue and TUI

Beispiel für das macOS-Paket aus B. Ersetze den Beispielpfad durch den
absoluten Paketordner aus deinem Schnellstart. Wechsle zuerst dorthin.
Prüfe in PowerShell den Pfad und dreimal `True` für die drei Startdateien.
Halte bei einer Abweichung an. Übernimm für andere Pakete die geprüften
Startdateien. Bei älteren Paketen ohne Formular entfällt der TUI-Test.

Example for the macOS package from B. Replace the sample path with the
absolute package folder from your quick start. Enter that folder first.
In PowerShell, check the path and look for `True` for each of the three
launchers. Stop on any mismatch. Use the verified launchers for other
packages. Skip the TUI test for older packages without a form.

Wähle eine Shell. Prüfe zuerst Hilfe, `0.5`, Division durch null ohne Ergebnis
und nach Korrektur `3`. Nur der Fehler hat einen Rückgabewert ungleich 0.
Folge dann der [geführten Übung](intakes/cli-05-handbuch.md#geführte-übung).
In Bash prüfe den Pfad und die Ausgabe `OK`. Beende den Dialog mit `q` vor dem Formularstart. Vergleiche die sichtbaren
Tastenhinweise mit der Wirkung jeder Taste und mit dem PDF.

Choose one shell. Check help, `0.5`, division by zero without a result and
`3` after correction. Only the error returns a nonzero exit code. Then follow
the [guided exercise](intakes/cli-05-handbuch.md#guided-exercise).
In Bash, check the path and the output `OK`. Exit the dialogue with `q` before starting the form. Compare the visible
hints with the effect of each key and the PDF.

### PowerShell 7

```powershell
Set-Location -LiteralPath '/Users/name/CalcCSharp/artifacts/manual' -ErrorAction Stop
(Get-Location).Path
Test-Path -LiteralPath './calc', './calc-dlg', './calc-tui' -PathType Leaf
```

```powershell
$run = Start-Process -FilePath ./calc -ArgumentList '--help' -NoNewWindow -Wait -PassThru -ErrorAction Stop
Write-Output "exit=$($run.ExitCode)"
$run = Start-Process -FilePath ./calc -ArgumentList '1 divide 2' -NoNewWindow -Wait -PassThru -ErrorAction Stop
Write-Output "exit=$($run.ExitCode)"
$run = Start-Process -FilePath ./calc -ArgumentList '6 divide 0' -NoNewWindow -Wait -PassThru -ErrorAction Stop
Write-Output "exit=$($run.ExitCode)"
$run = Start-Process -FilePath ./calc -ArgumentList '6 divide 2' -NoNewWindow -Wait -PassThru -ErrorAction Stop
Write-Output "exit=$($run.ExitCode)"
```

```powershell
Start-Process -FilePath ./calc-dlg -NoNewWindow -Wait -ErrorAction Stop
```

```powershell
Start-Process -FilePath ./calc-tui -NoNewWindow -Wait -ErrorAction Stop
```

### Bash

```bash
cd '/Users/name/CalcCSharp/artifacts/manual' && pwd
test -x ./calc && test -x ./calc-dlg && test -x ./calc-tui && echo OK
```

```bash
if ./calc --help; then echo 'exit=0'; else echo "exit=$?"; fi
if ./calc 1 divide 2; then echo 'exit=0'; else echo "exit=$?"; fi
if ./calc 6 divide 0; then echo 'exit=0'; else echo "exit=$?"; fi
if ./calc 6 divide 2; then echo 'exit=0'; else echo "exit=$?"; fi
```

```bash
./calc-dlg
```

```bash
./calc-tui
```

<a id="service-check"></a>

## HTTP-01 · Läuft der richtige Dienst? / Is the right service running?

### Deutsch

Zeige in Schnellstart und PDF für C und D ausführbare Befehle mit Sollausgaben.
Benenne bei jedem Schritt Fenster und Rechner. Prüfe auch nach einer Pause.

1. Ermittle auf dem Host, also deinem Rechner, die freigegebene lokale Adresse
   für genau diesen Lauf. Prüfe bei Containern die Zuordnung des internen
   Ports zu `127.0.0.1` und dem Host-Port. Bei einem direkten Start auf dem
   Rechner gilt dessen zugewiesener lokaler Port. Fehlt die Zuordnung oder
   weicht sie ab, halte an. In D hat jeder parallele Lauf sein eigenes Ziel.
2. Rufe vom Host die Startseite mit `GET /` ab. Verwende eine kurze Wartezeit
   und folge keiner Umleitung. Prüfe HTTP 200 und ein Merkmal wie den
   Seitentitel. Die Portzuordnung allein sagt nur, wohin Anfragen gehen.
3. Prüfe im Zielsystem, welcher Prozess auf dem Port wartet. Vergleiche
   Programm und vollständigen Paketpfad mit dem Auftrag. Auch zwei Rechner
   mit gleichem Seitentitel können zu verschiedenen Sprachpfaden gehören.

| Beobachtung | Dein nächster Schritt |
| --- | --- |
| HTTP 200, Merkmal und Paket stimmen überein | Überspringe den Start. Öffne die bestätigte Adresse. Lass den Dienst nach der Übung laufen. |
| Verbindung abgelehnt und Port im Ziel nachweislich frei | Prüfe direkt vor dem Start nochmals den Port. Starte das geprüfte Paket einmal. Prüfe nach der Startmeldung erneut Adresse, Antwort und Paket. Beende nur diesen eigenen Start im selben Fenster. |
| Andere Antwort, Zeitüberschreitung, fremder Prozess oder unklare Prüfung | Halte an. Notiere Fenster, Adresse und Meldung. Kläre die Ursache. Wechsle keinen Port und beende keinen fremden Prozess. |

Meldet der Start `Address already in use`, kann inzwischen jemand den Port
belegt haben. Wiederhole die Prüfung ab Schritt 1. Sende Rechenaufgaben erst
an den bestätigten Dienst. Prüfe den freien und den belegten Port in getrennten
Testumgebungen, damit die laufende Abnahme ungestört bleibt.

### English

Both the quick start and PDF for C and D must give runnable commands and
expected output. Name the window and computer at each step. Repeat after a break.

1. On the host, your computer, find the approved local address for this run.
   For a container, verify the mapping from its internal port to `127.0.0.1`
   and the host port. For a native app use the assigned local port. Stop if
   the mapping is missing or different. Each parallel run in D has its own target.
2. Request the home page from the host with `GET /`. Use a short timeout
   and follow no redirects. Check HTTP 200 and a marker such as the page
   title. The port mapping alone only tells you where requests go.
3. In the target environment, check which process listens on that port.
   Compare the program and full package path with the task. Two calculators
   with the same page title may belong to different language tracks.

| Observation | Your next step |
| --- | --- |
| HTTP 200, marker and package match | Skip startup. Open the confirmed address. Leave this service running after the exercise. |
| Connection refused and target port confirmed free | Recheck the port immediately before starting. Start the checked package once. After startup, verify address, response and package again. Stop only your own instance in its original window. |
| Other response, timeout, another process or unclear results | Pause. Record the window, address and message. Ask for help. Do not change ports or stop another process. |

If startup reports `Address already in use`, someone may have taken the port.
Repeat from step 1. Send calculations only to the verified service. Test free
and occupied ports in separate environments to avoid interrupting acceptance.

<a id="http-example"></a>

## HTTP und Browser / HTTP and browser

Die folgenden Beispiele verwenden `1 ÷ 2`, `6 ÷ 0` und `6 ÷ 2`. Für die
[Formularprüfung in C](scenario-c-webcalc.md) nutze zusätzlich `1 ÷ 2`,
`1 ÷ 0` und `1 ÷ 2`. Setze dazu in den letzten beiden Anfragen `left` auf `1`.
Erwarte `0.5`, eine Fehlermeldung und erneut `0.5`.

The examples below use `1 ÷ 2`, `6 ÷ 0` and `6 ÷ 2`. For the
[form check in C](scenario-c-webcalc.md), also try `1 ÷ 2`, `1 ÷ 0` and
`1 ÷ 2`. Set `left` to `1` in the last two requests. Expect `0.5`, an error
and `0.5` again.

Führe zuerst [HTTP-01](#service-check) durch. Lass den bestätigten Dienst laufen. Öffne ein zweites Terminal in einem beliebigen Ordner. Wähle einen Block und ersetze in der ersten Zeile `5100` durch den aktuellen Port des lokalen Dienstes. Verwende nur die freigegebene Loopback-Adresse. Die Beispiele prüfen das Rechnen über `POST /calculate`. Browserbedienung wird getrennt geprüft.

Complete [HTTP-01](#service-check) first. Leave the confirmed service running. Open a second terminal in any folder. Choose one block and replace `5100` on its first line with the current local port. Use only the approved loopback address. The examples exercise `POST /calculate`. Check browser interaction separately.

### PowerShell 7 (pwsh)

```powershell
$url = 'http://127.0.0.1:5100/calculate'
$req = @{
  Uri = $url
  Method = 'Post'
  ContentType = 'application/json'
  NoProxy = $true
  SkipHttpErrorCheck = $true
  MaximumRedirection = 0
  TimeoutSec = 5
}
foreach ($body in @(
  '{"left":1,"operation":"divide","right":2}'
  '{"left":6,"operation":"divide","right":0}'
  '{"left":6,"operation":"divide","right":2}'
)) {
  $r = Invoke-WebRequest @req -Body $body -ErrorAction Stop
  Write-Output "HTTP $($r.StatusCode) $($r.Content)"
}
```

### Bash mit curl / Bash with curl

```bash
url='http://127.0.0.1:5100/calculate'
opts=(--noproxy '*' -sS -m 5 -w '\nHTTP %{http_code}\n')
curl -q "${opts[@]}" "$url" --json '{"left":1,"operation":"divide","right":2}'
curl -q "${opts[@]}" "$url" --json '{"left":6,"operation":"divide","right":0}'
curl -q "${opts[@]}" "$url" --json '{"left":6,"operation":"divide","right":2}'
```

Prüfe in beiden Shells die Folge 200 mit `{"result":0.5}`, 400 mit `error` zum Nullteiler und 200 mit `{"result":3}`. PowerShell zeigt den Status vor der Antwort, curl danach. Ein erfolgreicher Prozessabschluss allein belegt keinen bestandenen Test.

In both shells check for 200 with `{"result":0.5}`, 400 with a zero-divisor `error`, then 200 with `{"result":3}`. PowerShell shows the status before the response, curl after it. A successful process exit by itself cannot establish a passing test.

<a id="pdf-example"></a>

## PDF und Abschlussbeleg / PDF and closeout evidence

**PDF-01 · Verbindlicher Schriftsatz für A–D**. Der abgenommene
Java-Probesatz aus B ist die Vorlage für alle künftigen Handbücher.
Verwende in beiden Sprachen New Computer Modern für Text und Überschriften.
Setze Befehle, Code und Tastenfolgen in DejaVu Sans Mono. Schalte dort
Ligaturen aus, damit Zeichen wie `-` und `>` einzeln sichtbar bleiben.

Die [Typst-Vorlage](../../../scripts/templates/documentation/handbook-style.typ) enthält die Schriftgrößen, Abstände,
Farben, unterstrichenen Links und hellblauen Befehlsblöcke des Probesatzes.
Kopiere sie neben `docs/handbook.typ` und versioniere beide Dateien.
Übernimm den folgenden Einstieg in die Handbuchquelle. Passe Titel und
Fußzeile an das Projekt an. Ergänze nach dem deutschen Teil die englische
Fassung mit `#set text(lang: "en")`. Auch für andere Werkzeuge gilt der
[projektübergreifende Standard](../../documentation-style.md). Fehlt eine Schrift, halte die Übergabe bis zur Korrektur an.

**PDF-01 · Required typesetting for A–D**. Use the approved Java proof from B
as the model for all future handbooks. In both languages use New Computer
Modern for text and headings. Set commands, code and key sequences in
DejaVu Sans Mono. Disable ligatures there to keep characters such as `-`
and `>` separate.

The [Typst template](../../../scripts/templates/documentation/handbook-style.typ) includes the font sizes, spacing,
colours, underlined links and pale blue command blocks from the proof.
Copy it next to `docs/handbook.typ` and keep both files under version control.
Start the handbook source with the following lines. Adapt the title and
footer to the project. After the German part, start the English version
with `#set text(lang: "en")`. The [shared standard](../../documentation-style.md#english) applies to other tools too.
If a font is missing, pause handoff until the issue is fixed.

```typst
#import "handbook-style.typ": handbook, navigation
#show: handbook.with(
  title: "Rechner / Calculator",
  caption: "Rechner / Calculator · 005",
)
= Prüfweg vor dem Start <de>
Prüfe Rechner, Ordner, Laufzeit und Dateien. Halte bei Abweichungen an.
#pagebreak()
#set text(lang: "en")
= Checks before starting <en>
Check the computer, folder, runtime and files. Stop on any mismatch.
```

Die Marken `<de>` und `<en>` setzen die Ziele der Sprachwahl. Die Vorlage
erzeugt das Inhaltsverzeichnis auf Seite 1. Prüfe die [Navigation oben](../../documentation-style.md#navigation-im-pdf)
auch nach einem Umbruch. Beginnt eine Folgeseite mit einer Überschrift
der zweiten Ebene, ergänze dort direkt darunter `#navigation()`.

The labels `<de>` and `<en>` set the language destinations. The template
builds the contents on page 1. Check the [top navigation](../../documentation-style.md#pdf-navigation)
again after pagination. If a new page starts with a second-level heading,
add `#navigation()` directly below it.

Prüfe mit dem ersten Block der gewählten Shell, ob beide Schriften im
verwendeten Typst verfügbar sind. Prüfe nach dem Export die eingebetteten
Schriften, Umlaute, Rechenzeichen, Überschriften und Zeilenumbrüche in
beiden Sprachen. Kopiere die Befehle aus dem PDF und teste sie am Paket.

Use the first block for your shell to check that your Typst installation
includes both fonts. After export, check embedded fonts, accented letters,
math symbols, headings and line breaks in both languages. Copy the commands
from the PDF and test them against the package.

`./output` muss bereits im isolierten Lauf existieren; die Beispiele ändern weder die Handbuchquelle noch veröffentlichen sie etwas. / `./output` must already exist within the isolated run; the examples neither change the source nor publish anything.

```powershell
$fonts = Start-Process -FilePath typst -ArgumentList 'fonts --ignore-system-fonts' -NoNewWindow -Wait -PassThru -ErrorAction Stop
if ($fonts.ExitCode -ne 0) { throw 'Font check failed.' }
```

```powershell
$options = '--pdf-standard ua-1 --ignore-system-fonts'
$arguments = "compile $options ./docs/handbook.typ ./output/handbook.pdf"
$build = Start-Process -FilePath typst -ArgumentList $arguments -NoNewWindow -Wait -PassThru -ErrorAction Stop
if ($build.ExitCode -ne 0) { throw 'PDF build failed.' }
Get-FileHash -LiteralPath './output/handbook.pdf' -Algorithm SHA256 -ErrorAction Stop | Select-Object -ExpandProperty Hash
```

```bash
typst fonts --ignore-system-fonts
```

```bash
typst compile --pdf-standard ua-1 --ignore-system-fonts ./docs/handbook.typ ./output/handbook.pdf || exit
if command -v sha256sum >/dev/null; then
  sha256sum ./output/handbook.pdf
else
  shasum -a 256 ./output/handbook.pdf
fi
```
