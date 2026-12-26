# Beispiele mit Bash und PowerShell 7 / Bash and PowerShell 7 examples

## Deutsch

Diese Beispiele ergänzen das [E2E-Runbook](README.md). Wähle pro Schritt **eine** Shell. Bash-Beispiele gelten für macOS und Linux einschließlich WSL2. PowerShell-Beispiele verwenden PowerShell 7 (`pwsh`), nicht Windows PowerShell 5.1. PowerShell auf macOS ist kein Windows-Test. Starte im bereits genehmigten, isolierten Test-HOME. Passe Beispielpfade, Programme und Ports an den Auftrag an; ein leerer oder fehlender Beleg ist kein Pass.

- [Vorbereitung und Bootstrap](#setup-example): Revision und Hash prüfen; die nativen Bootstrap-Anleitungen zeigen Aufbau und Vorschau.
- [Runner und Phasenstatus](#state-example): Eine vorhandene Zustandsdatei lesend prüfen. Das prüft das Datenformat, nicht die fachliche Abnahme oder eine Startfreigabe.
- [CLI, Dialog und TUI](#cli-example) (A/B): Erfolgs- und Fehlerfall ausführen und Exitcodes direkt ablesen. Dialog und TUI getrennt ohne Umleitung in einem interaktiven Terminal starten. Tastensequenz und Wiederherstellung des Terminalmodus im Lernprüfblatt festhalten.
- [HTTP und Browser](#http-example) (C/D): Eine bereits gestartete, freigegebene lokale Anwendung anfragen. Erwarte nacheinander HTTP 200 mit 0.5, HTTP 400 mit Fehlertext und HTTP 200 mit 3. Danach die lokale Startseite im Browser öffnen und Fehlerkorrektur und Tastaturbedienung selbst prüfen.
- [PDF und Abschlussbeleg](#pdf-example) (A–D): Typst ist ein Beispiel, keine Pflicht. Nur mit lokal freigegebener Quelle und installiertem Werkzeug bauen. Hash der endgültigen Datei erfassen; automatische Strukturprüfung, Sicht- und Tastaturprüfung getrennt berichten. Im Laufbericht Shell, tatsächlichen Befehl und Ergebnis notieren.

## English

These examples supplement the [E2E runbook](README.md#end-to-end-test-of-all-spec-kit-presets). Choose **one** shell per step. Bash examples are for macOS and Linux including WSL2. PowerShell examples use PowerShell 7 (`pwsh`), not Windows PowerShell 5.1. PowerShell on macOS is not a Windows test. Start in the approved, isolated test HOME. Adapt sample paths, binaries and ports to the request; empty or missing evidence is not a pass.

- [Setup and bootstrap](#setup-example): Check revision and digest; the native bootstrap guides cover setup and preview.
- [Runner and phase state](#state-example): Read-only check an existing state file. This checks its format, not substantive acceptance or permission to start.
- [CLI, dialogue and TUI](#cli-example) (A/B): Run one successful and one failing case and read each exit code immediately. Start the dialogue and TUI separately in an interactive terminal without redirection. Record keystrokes and restoration of terminal mode in the learner review sheet.
- [HTTP and browser](#http-example) (C/D): Query an approved local app that is already running. Expect HTTP 200 with 0.5, HTTP 400 with an error message and HTTP 200 with 3. Then open the local home page in a browser and personally check keyboard use and error recovery.
- [PDF and closeout evidence](#pdf-example) (A–D): Typst is an example, not a requirement. Build only from an approved local source with installed tools. Record the final digest and report automated structure, visual and keyboard checks separately. Record the shell, actual command and result in the run report.

<a id="setup-example"></a>

## Vorbereitung und Bootstrap / Setup and bootstrap

[macOS/Linux mit Bash](../security-baseline-integration-test.md#macos-und-ubuntuwsl2) ·
[Windows mit PowerShell 7](../security-baseline-integration-test.md#windows)

Im Level-0-Quellklon ausführen. Die verlinkten Beispiele erklären die Isolation. Wähle für A–D das Profil `constitution-fifteen-governance-presets`. / Run in the Level 0 source checkout. The linked examples illustrate isolation. Select `constitution-fifteen-governance-presets` for A–D.

```bash
git rev-parse HEAD || exit
matrix=scripts/config/spec-kit-constitution-governance-presets.json
if command -v sha256sum >/dev/null; then
  sha256sum "$matrix"
else
  shasum -a 256 "$matrix"
fi
```

```powershell
git rev-parse HEAD
if ($LASTEXITCODE -ne 0) { throw 'Git revision unavailable.' }
$matrix = 'scripts/config/spec-kit-constitution-governance-presets.json'
(Get-FileHash -LiteralPath $matrix -Algorithm SHA256 -ErrorAction Stop).Hash.ToLowerInvariant()
```

<a id="state-example"></a>

## Runner und Phasenstatus / Runner and phase state

Im Test-Repository mit installiertem Preset; den Beispielpfad ersetzen. / In the test repository with the installed preset; replace the example path.

```bash
state='specs/001-calculator/autonomous-run-state.json'
checks='.specify/presets/autonomous-run-governance/scripts'
bash "$checks/validate-autonomous-run-state.sh" --state "$state"
```

```powershell
$state = 'specs/001-calculator/autonomous-run-state.json'
$checks = '.specify/presets/autonomous-run-governance/scripts'
pwsh -NoProfile -File "$checks/validate-autonomous-run-state.ps1" -State $state
if ($LASTEXITCODE -ne 0) { throw 'State validation did not pass.' }
```

<a id="cli-example"></a>

## CLI, Dialog und TUI / CLI, dialogue and TUI

Beispiel für das künftige .NET-Paket nach Feature 4. Wechsle mit dem konkreten Befehl aus deinem Schnellstart in den Paketordner. Die älteren A-Pakete enthalten nur CLI und Dialog. Den TUI-Aufruf dort auslassen und keine Abdeckung dafür angeben. Für andere Sprachen die tatsächlichen Startbefehle der drei Programme einsetzen.

Example for the future .NET package after feature 4. Use the exact command from your quick start to enter the package folder. Older A packages contain only the CLI and dialogue. Omit the TUI command there and record no TUI coverage. For other languages use the actual launch commands for all three programs.

Starte die Programme nacheinander. Erwarte zuerst 8 und Exitcode 0, dann einen Fehler mit einem anderen Code. Beende den Dialog mit `q` vor dem Formularstart. Prüfe im Formular Fokus und Fehlerkorrektur. / Run the programs in sequence. Expect 8 and exit code 0 first, then an error and a nonzero exit code. Quit the dialogue with `q` before starting the form. Check focus and error recovery in the form.

```powershell
dotnet ./app/calc.dll 6 add 2
"exit=$LASTEXITCODE"
dotnet ./app/calc.dll 1 divide 0
"exit=$LASTEXITCODE"
dotnet ./dlg/calc-dlg.dll
```

```powershell
dotnet ./tui/calc-tui.dll
```

```bash
if dotnet ./app/calc.dll 6 add 2; then echo 'exit=0'; else echo "exit=$?"; fi
if dotnet ./app/calc.dll 1 divide 0; then echo 'exit=0'; else echo "exit=$?"; fi
dotnet ./dlg/calc-dlg.dll
```

```bash
dotnet ./tui/calc-tui.dll
```

<a id="http-example"></a>

## HTTP und Browser / HTTP and browser

Lass den Dienst im ersten Fenster laufen. Öffne ein zweites Terminal in einem beliebigen Ordner. Wähle einen Block und ersetze in der ersten Zeile `5100` durch den aktuellen Port des lokalen Dienstes. Verwende nur die freigegebene Loopback-Adresse. Die Beispiele prüfen das Rechnen über `POST /calculate`. Browserbedienung wird getrennt geprüft.

Keep the service running in window one. Open a second terminal in any folder. Choose one block and replace `5100` on its first line with the current local port. Use only the approved loopback address. The examples exercise `POST /calculate`. Check browser interaction separately.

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
  "HTTP $($r.StatusCode) $($r.Content)"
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

`./output` muss bereits im isolierten Lauf existieren; die Beispiele ändern weder die Handbuchquelle noch veröffentlichen sie etwas. / `./output` must already exist within the isolated run; the examples neither change the source nor publish anything.

```bash
typst compile --pdf-standard ua-1 --ignore-system-fonts ./docs/handbook.typ ./output/handbook.pdf || exit
if command -v sha256sum >/dev/null; then
  sha256sum ./output/handbook.pdf
else
  shasum -a 256 ./output/handbook.pdf
fi
```

```powershell
typst compile --pdf-standard ua-1 --ignore-system-fonts ./docs/handbook.typ ./output/handbook.pdf
if ($LASTEXITCODE -ne 0) { throw 'PDF build failed.' }
(Get-FileHash -LiteralPath './output/handbook.pdf' -Algorithm SHA256 -ErrorAction Stop).Hash.ToLowerInvariant()
```
