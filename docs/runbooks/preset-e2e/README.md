# Praxistest aller Spec-Kit-Presets / End-to-end test of all Spec Kit presets

## Zweck und Freigabe

Dieses Runbook ergänzt den [Integrationstest der Sicherheitsbasis](../security-baseline-integration-test.md). Es beschreibt vier wiederholbare **lokale** Tests des Standardprofils mit 15 Presets oder des freigegebenen 16er-Piloten. Das Lesen und Vorbereiten dieser Dokumentation startet keinen Test. Ein Maintainer beauftragt jeden Szenariolauf, eine spätere Veröffentlichung des Berichts und eine mögliche Bereinigung jeweils gesondert.

**Lastenheft** bedeutet hier ein prüfbarer Arbeitsauftrag. **Serie** bedeutet eine fest geordnete Folge von Lastenheften. **Preset** bedeutet eine versionierte Spec-Kit-Erweiterung. Ein **Hash** ist der digitale Fingerabdruck einer konkreten Dateifassung. Für die Lernprüfung gilt die [Lernenden- und A11Y-Basis](../../learning-units/LERNENDEN-UND-A11Y-BASIS.md). Die Dateien in [intakes/](intakes/) sind nur Vorlagen: Sie sind keine aktiven Intakes, keine Serienmitglieder und keine Startberechtigung.

| Szenario | Produkt | Sprachen | Level-2-Repositories |
|---|---|---|---|
| A | CLI-Rechner mit Dialog und TUI | Eine ausdrücklich gewählte MSL | 1 |
| B | CLI-Rechner mit Dialog und TUI | C#, Go, Java, Python, Rust, Swift | 6 |
| C | Web-Rechner | Eine ausdrücklich gewählte MSL | 1 |
| D | Web-Rechner | C#, Go, Java, Python, Rust, Swift | 6 |

MSL heißt speichersichere Sprache. B und D koordinieren höchstens drei gleichzeitige Sprachpfade. Je Sprache laufen die Features seriell. A hat fünf Features, B hat sechs Serien mit je fünf Features (30 insgesamt). C behält vier Features und D sechs Serien mit je vier Features (24 insgesamt).

## Gemeinsamer Produktvertrag

- Addition, Subtraktion, Multiplikation und Division benutzen dieselbe fachliche Rechenlogik in der Befehlszeile (CLI), im Dialog und im Terminalformular beziehungsweise in HTTP-Dienst und Weboberfläche. Mindestens die Beispiele `6 + 2 = 8`, `6 - 2 = 4`, `6 * 2 = 12`, `6 / 2 = 3` und `1 / 2 = 0.5` werden geprüft. Die Operatortokens lauten `add`, `subtract`, `multiply` und `divide`.
- Ungültige Eingaben und Division durch null liefern eine verständliche Fehlermeldung und keinen scheinbar gültigen Zahlenwert. Kein dynamisches Auswerten eingegebener Ausdrücke.
- Der vergleichbare CLI-Aufruf lautet `calc <left> <operation> <right>`. Erfolg schreibt nur die Zahl und endet mit Exit-Code 0; Fehler schreiben Text nach stderr und enden ungleich 0. Der Dialog fragt Werte zeilenweise ab. Die bildschirmorientierte Terminaloberfläche (TUI) zeigt mehrere Bedienelemente gleichzeitig. Alle drei Programme bleiben separat nutzbar.
- Der vergleichbare Web-Vertrag nutzt `POST /calculate` mit JSON-Feldern `left`, `operation` und `right`. Erfolg liefert HTTP 200 und `{"result": <number>}`; ungültige Eingaben und Division durch null liefern HTTP 400 und `{"error": "<text>"}`. `GET /` zeigt die per Tastatur bedienbare Oberfläche. Eingaben werden validiert und Ausgaben sicher dargestellt.
- Das Handbuch entsteht aus einer versionierten textorientierten Quelle. Vollständiges Deutsch steht vor gleichwertigem Englisch, ungefähr auf CEFR-B2-Niveau. Anwendbare WCAG-2.2-AA-Kriterien werden für CLI, Dialog, TUI, Web und PDF getrennt geprüft. Beim PDF gehören Struktur, Dokumentsprache, Überschriften, Lesereihenfolge, Links und Textalternativen zum Prüfpfad; ein automatischer Check allein belegt keine Konformität.

### Pflicht für künftige Feldtests

Übernimm diese Regeln vor der Serienfreigabe in die jeweiligen Lastenhefte.
Sie gelten für jede Programmiersprache und jede beauftragte Plattform.

- **Startort** · Prüfe den [Rechnernamen](shell-examples.md#host-check)
  vor dem Ordnerwechsel und nach jedem Umgebungswechsel. Nenne in privaten
  Anleitungen den geprüften Namen. Zeige bei hilfreichen Abläufen eine
  [Mermaid-Grafik mit Textalternative](../../documentation-style.md#grafiken-und-erstellung).
- **[Prüfweg vor dem Start](../../programming-handbooks.md#prüfweg-vor-dem-start) (A–D)** · Stelle in jeder Sprache die Prüfungen mit Sollwerten und Abbruch vor den ersten Programmaufruf. Prüfe PDF und QuickStart jeweils für sich, auch über direkte Einstiege.
- **PS-01 (A–D)**. Zeige PowerShell 7 zuerst. In jedem PowerShell-Beispiel
  sind ausschließlich vollständig ausgeschriebene [Cmdlets](shell-examples.md#ps-01)
  erlaubt. Das gilt für Runbook, Schnellstart, Handbuchquelle, PDF und Bericht.
  Prüfe beide Sprachen am gelieferten Paket. Trenne Bash-Beispiele klar ab.
- **HTTP-01 (C/D)**. Schnellstart und PDF müssen vor jedem Start und nach
  einer Pause zur [Dienstprüfung](shell-examples.md#service-check) führen.
  Prüfe vom Host aus die lokale Adresse, die Antwort und im Ziel das Paket
  am Port. Nutze eine passende Instanz weiter. Starte nur bei bestätigtem
  freien Port und fehlender Verbindung einmal und prüfe erneut. Halte bei
  Unklarheit an. Beende nur den eigenen Start. Prüfe D je Sprachpfad getrennt.
- **TUI-01 (A/B)**. Jedes [Terminalformular](intakes/cli-04-tui.md#bedienung)
  zeigt die Tasten für Feldwechsel in beide Richtungen, Auswahl, Berechnen,
  Zurücksetzen und Beenden direkt im Formular. Prüfe jede Funktion am Paket.
  Für B2 gilt zusätzlich der [Swift-Prüfablauf](tui-frameworks.md#swift-b2-de)
  für automatisierte Eingaben, Lesereihenfolge und Bedienung im Terminal.
  Die [Merkliste für Presets](preset-review-candidates.md) dient der späteren Auswertung.
- **PDF-01 (A–D)**. Jedes Handbuch führt in beiden Sprachfassungen durch
  Erfolg, Fehler, Korrektur und Beenden. Gib für jeden Schritt die Eingabe
  und das erwartete Ergebnis an. Prüfe die Anleitung aus dem fertigen PDF
  für [alle drei Programme](intakes/cli-05-handbuch.md#geführte-übung)
  oder für [Browser und HTTP](intakes/web-04-handbuch.md#geführte-übung).
  Beginne auf Seite 1 mit Titel, Sprachwahl und [verlinktem Inhaltsverzeichnis](../../documentation-style.md#navigation-im-pdf).
  Zeige auf jeder Inhaltsseite direkt unter der ersten Überschrift
  „Deutsch“, „English“ und den Rücksprung zum Verzeichnis.
  Ergänze in jedem Programmierhandbuch den [verbindlichen Lernteil](../../programming-handbooks.md).
  Stelle die Übungskopie mit bereit und verlinke sie im Schnellstart.
  Prüfe die Wege für macOS, Windows und Linux/Ubuntu getrennt.
  Für alle Plattformen gilt der [abgenommene Java-Probesatz aus B](shell-examples.md#pdf-example).
  Setze Text und Überschriften in **New Computer Modern**, Befehle, Code
  und Tastenfolgen in **DejaVu Sans Mono** ohne Ligaturen. Prüfe beide
  eingebetteten Schriftfamilien in der endgültigen PDF-Datei.

Halte Soll und Ist je Bedienweg im [Laufbericht](run-report-template.md#deutsch-menschliche-prüfung-und-a11y)
fest. Fehlt ein Pflichtschritt oder weicht das Paket ab, bleibt das betroffene
Feature offen. Korrigiere und wiederhole die Prüfung vor der Übergabe.
Frühere Abnahmen bleiben gültig.

## Vorlagen und bindende Reihenfolge

| Position | CLI-Serie A/B | Web-Serie C/D |
|---|---|---|
| 1 | [CLI-Rechner](intakes/cli-01-rechner.md) | [HTTP-Rechner](intakes/web-01-rechner.md) |
| 2 | [Unit- und Integrationstests](intakes/cli-02-tests.md) | [Unit- und HTTP-Integrationstests](intakes/web-02-tests.md) |
| 3 | [Terminaldialog](intakes/cli-03-dialog.md) | [Weboberfläche](intakes/web-03-oberflaeche.md) |
| 4 | [TUI mit Framework](intakes/cli-04-tui.md) | [Dokumentation und PDF-Handbuch](intakes/web-04-handbuch.md) |
| 5 | [Dokumentation und PDF-Handbuch](intakes/cli-05-handbuch.md) | entfällt |

Für neue Serien gilt in A/B `1 → 2 → 3 → 4 → 5` und in C/D `1 → 2 → 3 → 4`. Für C# in A/B ist **Terminal.Gui v2** vorgeschrieben. Die [Framework-Übersicht](tui-frameworks.md) erläutert die Wahl je Sprache. Abgeschlossene Serien behalten ihre ursprüngliche Reihenfolge und ihre Nachweise. Ein früherer Dialoglauf belegt keine Framework-TUI.

Für C3 beschreibt die [WebCalc-Referenz](scenario-c-webcalc.md) das Formular, die Darstellung auf kleinen Bildschirmen und die Prüfung von Ergebnis, Fehler und Korrektur.

Ein Nachfolger beginnt erst, wenn der Vorgänger mit seinen tatsächlichen Tests und Nachweisen abgeschlossen ist. Beim späteren Auftrag werden die Vorlagen je Sprach-Repository mit dessen Sprache und Versionen zu echten Lastenheften ausgearbeitet, semantisch geprüft und erst dann mit den vorhandenen Intake-Authoring-, Review- und Sequencing-Verfahren zu einer aktiven Serie verbunden. Kein Dokument in diesem Paket führt das automatisch aus.

## Auftrag und isolierter Aufbau

Für jeden Feldtest ab dem ersten belegten Feature-Start die
[Laufstatistik](../../spec-kit-runs/README.md#field-runs) im Gesamtbericht führen.
Je Sprachpfad eine eigene Serien-ID verwenden. Bei einer Kampagne die tatsächliche
Zuordnung jedes Features zu Kampagne und Worker sichern. Vor der Bereinigung
nach persönlicher Abnahme einmal zentral auswerten, auch bei Teilergebnissen.

Die [leere Auftragsvorlage](maintainer-order-template.md) nennt Szenario, Ausführungsort `Host` oder `Sandbox`, Plattform, Sprache für A/C, Test-HOME, vorhandenes Modell-/Runner-Profil, Laufzeit- und Abbruchgrenze sowie den verantwortlichen Maintainer. Fehlt ein Pflichtwert, bleibt der Lauf blockiert. Der DeliveryMode der Test-Repositories ist fest `LocalImplementation`; es gibt keine Pushes, PRs oder Merges für sie.

Lege zuerst den [Dokumente-Ordner und den Halt zur persönlichen Abnahme](acceptance.md) für A–D fest.

1. Die aktuelle Level-0-Revision, [15-Preset-Matrix](../../../scripts/config/spec-kit-constitution-governance-presets.json), Toolversionen und lokalen Repository-Regeln schreibfrei prüfen. Hilfe, Syntaxprüfung und Vorschau der Bootstrap- und Installationsskripte vor jedem schreibenden Lauf ansehen. Eine heute dokumentierte Version ersetzt den Live-Abgleich nicht.
2. Pro Lauf eine eindeutige ID und ein neues, restriktiv berechtigtes Test-HOME wählen. Den echten Home-README- und Registry-Stand vorher per Hash festhalten. `--no-remote` allein isoliert die lokale Registry **nicht**; daher auch Git-Konfiguration, HOME und Registry im Test-HOME halten. Das [bestehende Bootstrap-Beispiel](../security-baseline-integration-test.md#lernübung-lokaler-bootstrap-ohne-registrierung-im-echten-workspace) zeigt die macOS-/Linux- und Windows-Varianten.
3. **Genau ein** lokales Level-1-Git-Repository für diesen Lauf bootstrappen. Darin pro Sprache ein Level-2-Git-Repository anlegen; weder ein existierendes Projekt noch ein anderes Szenario wiederverwenden. Im Level 1 die für Serien und Kampagnen benötigten Presets prüfen; in jedem Level 2 das gewählte vollständige Profil mit Versionen und Hashes nachweisen.
4. Aus den fünf (A/B) oder vier (C/D) Vorlagen je Level 2 die tatsächlichen Lastenhefte und die Serie erstellen. Jeder Featurelauf benutzt das geprüfte Autonomous-Run-Preset. B und D benutzen zusätzlich das Parallel-Autonomous-Run-Preset für höchstens drei Sprach-Worker gleichzeitig; die Features jedes Workers bleiben seriell. Fehlende oder falsche Modellbindung blockiert den Start.
5. Tests, Preset-Wirkungen und menschliche Prüfung im [Abdeckungsblatt](preset-coverage-template.md), [Bericht](run-report-template.md) und [Lernprüfblatt](learner-review-template.md) dokumentieren. Alte Zähler oder Ergebnisse nicht übernehmen.

**Vor dem Start (A–D):** Trage die für diesen Lauf relevanten [Feldlehren](#feldlehren-aus-szenario-a) in die Auftragsvorlage ein. Prüfe den tatsächlich aufgelösten Programm- und Prüfpfad, Version, Architektur und die beim Start geladene Laufzeit. Halte Caches und temporäre Dateien im Test-HOME; unterbinde für den Test unnötige Erstlaufaktionen wie Telemetrie oder Zertifikatserzeugung, soweit das Werkzeug dies unterstützt. Ein Startfehler ist kein Produkttest. Korrigiere nur die Prozessumgebung, nicht das Host-Profil. Prüfe Zielgruppe, Abnahme und Reihenfolge der vollständigen Intakes fachlich, bevor ihre genaue Fassung per Hash zur Freigabe vorgelegt wird.

### Start und sichere Wiederaufnahme

1. Standard ist `constitution-fifteen-governance-presets`. Nur bei ausdrücklichem
   Pilotauftrag die [16er-Matrix](../../../scripts/config/spec-kit-security-scan-governance-presets.json)
   für `security-scan-sixteen-governance-presets` verwenden. Prüfe alle IDs,
   Prioritäten, Versionen, Paket- und Installationshashes sowie erzeugte Befehle
   gegen die gewählte Matrix. Zusätzlich vor jeder Übergabe im Piloten nach
   Funktionstests eine unabhängige aktuelle `Pass`-Quittung mit Quellen,
   Vorgängerbindung und frühester Ablaufzeit verlangen. Ein Profilwechsel
   braucht eine neue Entscheidung nach erneuter Erprobung.
2. Prüfe den [Rechnervertrag](calculator-contract.md#deutsch) in allen Vorlagen.
   Bestimme vor dem Start alle Schreibpfade einschließlich der fünf Agentendateien,
   Vorlagen, Statistik, Architektur, README, Handbuchquellen und Ausgaben.
   Erprobe Modellzugriff, Berechtigungen und einen Build samt Paketstart mit
   PowerShell 7 und Bash. Halte Toolversionen, Frameworks, geladene Bibliotheken,
   Umgebungsvariablen ohne Geheimnisse und reale Ausgabepfade fest. Bei Sandbox
   den dokumentierten Standardcontainer mit Internet, beschreibbarem persistentem
   Home, geprüfter Codex-Anmeldung und freigegebenem Arbeitsvolume verwenden.
3. Arbeitskopien und Kampagne privat und dauerhaft außerhalb temporärer Ordner
   anlegen. Nur Caches und Wegwerfproben sind temporär. Berichte und freigegebene
   Pakete separat im [Dokumente-Ordner](acceptance.md) halten. Erprobe vorab
   die Wiederaufnahme einer Kopie nach Neustart. Keine Anmeldedaten sichern.
4. Bei geplantem Stopp automatisch neue Starts sperren, laufende Schritte bis
   zur sicheren Grenze führen und Stoppmarker, Manifest, Aufgaben, Versionen,
   Arbeitskopien einschließlich uncommittierter Änderungen und Belege gesichert
   ablegen. SHA-256 und Wiederherstellung in getrennter Kopie prüfen. Bei
   Freigabe zur Wiederaufnahme Bindungen, Ablaufzeiten und Dienste erneut prüfen.
   Nur gültige Ergebnisse übernehmen. Frühere Versuche unverändert erhalten.

### Nachprüfung vor Feature 1

Prüfe vor Feature 1 die Verfassungen auf Level 1 und 2, ihre Elternbindung und die Dateigleichheit. Eine erforderliche Erstellungsfreigabe bleibt ein eigener Schritt außerhalb der Featurefolge.

Für das 15er-Profil den [Integrationsablauf](scenario-a-integration.md)
verwenden. Vor dem Start den gesamten Katalog, vier externe Nachprüfungen,
den getrennten Statistikstand und den Assurance-Kontext prüfen.

### Ausführungsort

[Bash- und PowerShell-7-Beispiele](shell-examples.md) zeigen Vorbereitung, lesende Prüfungen, CLI/Dialog/TUI, HTTP und PDF-Abnahme. Für Bootstrap und Wartung gilt weiterhin die native Skriptvariante der Plattform.

| Modus | Vorabprüfung | Was das Ergebnis belegt |
|---|---|---|
| Host | Native MSL-Toolchain, Spec Kit, Agent, Dateirechte und isoliertes Test-HOME auf der tatsächlichen Plattform | Nur diese Host-Plattform und ihre Revisionen |
| Sandbox | Freigegebenes Image, native Architektur, benötigte Toolchains (für B/D alle sechs), isoliertes Test-HOME, Mounts, nicht-root Benutzer und erlaubte Ports | Host/Container-Kombination und die Linux-Umgebung im Container |

Der erste geplante Host-Lauf ist macOS; Windows und WSL2/Ubuntu sind optionale spätere Wiederholungen. Im Sandbox-Modus gelten die [Sandbox-Betriebsregeln](https://github.com/hindermath/absdd-image-sandbox/blob/main/docs/betrieb/README.md); Host-Anmeldedaten bleiben außerhalb des Containers. TUI-Prüfungen brauchen eine echte interaktive Terminalsitzung. Die Web-Anwendung bindet im Host-Modus an `127.0.0.1`; im Container darf sie intern `0.0.0.0` verwenden, während nur der vorhandene Host-Loopback-App-Bereich `5100–5198` veröffentlicht ist. Fehlende Toolchains, Ports oder Hilfsmittel werden als `blockiert` berichtet; ein Image-Neubau oder ein zusätzlicher Container ist kein stiller Ersatz. Ein Vergleich von Host und Sandbox verlangt zwei getrennte Läufe mit eigenen IDs und möglichst gleichen Quellenständen.

### Codex-Anmeldung auf macOS: Safari ausdrücklich öffnen

Wähle einen der beiden Blöcke und führe ihn in Terminal.app auf dem Host aus. Setze `$testHome` oder `test_home` auf das bereits für den Lauf angelegte, isolierte Test-HOME. Für `--device-auth` muss die Gerätecode-Anmeldung für dein ChatGPT-Konto oder deinen Workspace erlaubt sein ([Codex-Anmeldung](https://developers.openai.com/codex/auth)). Auf Mac B funktionierte der vorherige Ablauf mit Edge als Standardbrowser nicht. Dieser Block öffnet Safari ausdrücklich, ohne den Standardbrowser umzustellen.

<a id="safari-powershell"></a>

**PowerShell 7.3+** · Die Umgebung gilt nur für die Codex-Kindprozesse. Dieselben Grenzen für Anmeldung und Nachweis gelten.

```powershell
if (-not $IsMacOS) { throw 'This Safari example is macOS-only.' }
$testHome = '/absoluter/pfad/zum/isolierten/test-home'
foreach ($dir in '.codex', 'tmp') {
    if (-not (Test-Path -LiteralPath (Join-Path $testHome $dir) -PathType Container)) {
        throw "Missing test HOME directory: $dir"
    }
}
$loginName = $env:LOGNAME ?? $env:USER
foreach ($value in $testHome, $env:USER, $loginName) {
    if ($value -match '["\\\r\n]') { throw 'Unsupported path or user name.' }
}
$environmentArgs = @(
    '-i'
    ('"HOME={0}"' -f $testHome)
    ('"CODEX_HOME={0}/.codex"' -f $testHome)
    ('"XDG_CONFIG_HOME={0}/.config"' -f $testHome)
    ('"TMPDIR={0}/tmp"' -f $testHome)
    ('"USER={0}"' -f $env:USER)
    ('"LOGNAME={0}"' -f $loginName)
    'PATH=/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin'
    'codex -c cli_auth_credentials_store=\"file\" login'
)
$options = @{
    WorkingDirectory = $testHome
    NoNewWindow = $true
    Wait = $true
    PassThru = $true
    ErrorAction = 'Stop'
}
$openArgs = '-a Safari https://auth.openai.com/codex/device'
$browser = Start-Process @options -FilePath /usr/bin/open -ArgumentList $openArgs
if ($browser.ExitCode -ne 0) { throw 'Safari did not open.' }
foreach ($step in '--device-auth', 'status') {
    $arguments = ($environmentArgs + $step) -join ' '
    $login = Start-Process @options -FilePath /usr/bin/env -ArgumentList $arguments
    if ($login.ExitCode -ne 0) { throw "Codex login failed at $step" }
}
```

**Bash**

```bash
(
  set -e
  test_home='/absoluter/pfad/zum/isolierten/test-home'
  test -d "$test_home/.codex" && test -d "$test_home/tmp" || exit 1
  cd "$test_home"

  codex_test() {
    env -i HOME="$test_home" CODEX_HOME="$test_home/.codex" \
      XDG_CONFIG_HOME="$test_home/.config" TMPDIR="$test_home/tmp" \
      USER="$USER" LOGNAME="${LOGNAME:-$USER}" \
      PATH=/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin \
      codex -c 'cli_auth_credentials_store="file"' "$@"
  }

  /usr/bin/open -a Safari 'https://auth.openai.com/codex/device'
  codex_test login --device-auth
  codex_test login status
)
```

Gib den Einmalcode nur auf der von Codex angegebenen OpenAI-Seite in Safari ein. Erwartet wird `Logged in using ChatGPT`. Falls Safari nicht startet oder die Gerätecode-Anmeldung gesperrt ist, halte an. Kopiere keine Host-Zugangsdaten. Die Anmeldedatei im Test-HOME ist vertraulich und gehört weder in Git noch in den Bericht. Der Anmeldestatus ersetzt nicht die Modellprüfung des Runners.

## Alle 15 Presets funktional belegen

Vor dem ersten Featurelauf die tatsächlich installierten Versionen und Hashes
aus dem Installationsmanifest oder Preset-Lock sichern. In A und C gilt das je
Lauf, in B und D je Sprachpfad. Für gemeinsam ausgeführte Prüfungen der
Level-1-Kampagnensteuerung auch deren Paketstand sichern und den Beleg einmal
erfassen. Die betroffenen Sprachpfade verweisen darauf.

Jede Funktionsprüfung erhält einen Verweis auf den zugehörigen Paketstand.
Die [Abdeckungsmatrix](preset-coverage-template.md#preset-evidence-fields)
definiert die Pflichtfelder. Die heutige Soll-Matrix ersetzt keine fehlende
historische Versionsbindung. Bloße Installation zählt nicht als Test.
Die folgende Tabelle legt die Mindestwirkung fest:

| Preset | Mindestnachweis im Szenarienpaket |
|---|---|
| Constitution Governance | Vor Feature 1 Verfassungen, Elternbindung und Dateigleichheit prüfen und belegen |
| Security Governance | Eingabe-, Datei- und Ausführungsgrenzen im Feature geprüft |
| Secure Development Assurance Governance | Prüfergebnis mit nachvollziehbarer Evidence und offenen Punkten |
| Architecture Governance | Architekturentscheidung und Vertrauensgrenzen |
| iSAQB Architecture Governance | überprüfbares Qualitäts- oder Architekturszenario |
| A11Y Governance | CLI/Dialog/TUI- oder Web-/PDF-Prüfpfad samt textorientiertem Ergebnis |
| Cross Platform Governance | Plattformannahmen und passende Build-/Testbefehle |
| Agent Parity Governance | konsistente installierte Agentenflächen |
| Model Routing Governance | erfolgreiche, exakt gebundene Runner-Vorprüfung |
| Intake Authoring Governance | fünf Lastenhefte je A/B-Pfad, vier je C/D-Pfad |
| Intake Review Governance | semantische Prüfung der Lastenhefte |
| Intake Sequencing Governance | validierte bindende Reihenfolge und Eligibility |
| Autonomous Run Governance | Featurezustand und abgeschlossener Einzellauf |
| Parallel Autonomous Run Governance | begrenzte Kampagne B oder D mit getrennten Workern |
| Project Statistics Governance | reproduzierbarer Statistikstand aus tatsächlichen Commits |

Über A und B zusammen braucht jedes Preset mindestens einen positiven Funktionsnachweis; C und D prüfen die anwendbaren Wirkungen erneut an Web-Grenzen. Das Parallel-Preset wird in B und D geprüft und ist in A/C begründet `nicht anwendbar`. Schutz-Gates erhalten ungefährliche Negativ-Fälle in getrennten Fixtures, niemals durch Beschädigung eines aktiven Laufs. Ein offener oder blockierter Preset-Nachweis verhindert die Aussage „alle 15 bestanden“.

<a id="community-submission-evidence"></a>

### Wiederverwendbarer Nachweis fuer Community-Einreichungen

Bereite Einreichungen nur in Level 0 vor. Jede Einreichung braucht eine eigene
Freigabe. Halte die folgenden vier Angaben im Produkt-README und im GitHub-Issue
inhaltlich gleich. Prüfe vor dem Absenden alle Links aus Sicht einer Person ohne
Zugriff auf private Repositories. Veröffentliche nur freigegebene, bereinigte Belege.

1. **Praktischer Einsatz.** Verlinke konkrete öffentliche Level-2-Projekte mit
   dem Eintrag für dieses Preset an einem festen Commit. Gib die dort aktivierte
   Version an. Für tatsächlich ausgeführte Befehle verlinke zusätzlich den
   Laufnachweis. Ein Registereintrag allein belegt nur die Installation.
2. **Feldtest.** Verlinke den passenden Abschnitt des öffentlichen Berichts an
   einer festen Commit-ID oder einem unveränderlichen Tag. Nenne Szenario,
   Plattform, Sprache, Laufzeit, Modus, beobachtetes Ergebnis und getestete
   Preset-Version. Vergleiche diese mit der eingereichten Version
   (`ExactVersion`, `Historical` oder `LaterVersion`). Fehlt die Versionsbindung,
   benenne die Lücke und lasse die Zuordnung offen.
3. **Kontinuierliche Verbesserung.** Verknüpfe eine konkrete Beobachtung aus
   Projekt oder Feldtest mit einer belegten Änderung oder einer geplanten
   Gegenprobe. Unterscheide Vorschlag, Umsetzung und erfolgreich geprüfte
   Änderung. Fehlt ein öffentlicher Beleg, sage das ausdrücklich.
4. **Aussagegrenzen.** Ordne den Feldtest als `Positive`, `Partial` oder
   `NotCovered` ein und nenne offene Prüfungen. Nur `Positive` belegt die
   beobachtete Funktion im genannten Umfang. Installation, grüne CI, Reviews
   und Nutzungszahlen reichen dafür nicht. Setze das Häkchen für einen
   realen Projekttest nur mit einem passenden versionsgebundenen Nachweis.

Die [Zuordnung für Szenario A](evidence/scenario-a-mac-b-csharp.md#preset-submission-links)
zeigt die passenden Abschnitte und Grenzen. Ergänze diese Zuordnung in jedem
neuen öffentlichen Bericht. Prüfe die Angaben bei jedem Versionswechsel.
Level-2-Projekte liefern Belege. Verwende für GitHub die
[englische Vorlage mit vier Punkten](#evidence-for-community-submissions)
in Level 0.

### Phasenübergang und Abnahme

1. **Anwendung und Tests (A–D):** Zeige zuerst einen ausführbaren Test, der aus dem erwarteten fachlichen Grund fehlschlägt, dann denselben Test erfolgreich. Leite eindeutige Pflichtfall-IDs aus dem aktuellen Vertrag ab. Prüfe an separaten Testdaten, dass fehlende, doppelte oder übersprungene Pflichtfälle erkannt werden. Bei CLI: Argumente direkt übergeben, beide Ausgabeströme und Exitcode getrennt vergleichen. Bei HTTP: Statuscode und Antwortinhalt getrennt prüfen. Baue in einem frischen isolierten Verzeichnis. Zähle Runner-Selbsttests, Produktfälle und unabhängige Abnahme getrennt.
2. **Phasenübergang (A–D):** Eine lesende Analyse gibt ihr Ergebnis aus; der Runner speichert die Antwort außerhalb der Schreibrechte der Analyse. Warte auf das endgültige strukturierte Ergebnis des Versuchs. Prüfe Phase, Versuch, Ergebnis und Hash der zugehörigen Nutzdatei, bevor eine unabhängige Abnahmeentscheidung gebunden wird. Bei Abweichung nicht weitergehen: Fehlnachweis behalten, nur die betroffene Prüfung mit erneut bestätigten Eingaben wiederholen. Falls eine Regression alte Eingaben braucht, nutze nur eine belegte, freigegebene isolierte Archivkopie mit abgeglichenen Produktquellen. Verändere für diese Gegenprobe weder aktive Manifeste noch den echten Git-Index.
3. **Oberfläche:** Bei A/B Dialog (Feature 3) und TUI (Feature 4) getrennt mit echter Terminaleingabe prüfen. Für beide Tastatur, Fokus, Fehlerkorrektur, Exit und Wiederherstellung des Terminalmodus beobachten. Keine Abweichungen aus dem Modusvergleich ausblenden. Ein Pseudoterminal (PTY) erlaubt automatisierte Terminaleingaben, belegt aber weder die Terminal-GUI noch Assistenztechnik. Bei C/D dieselben Bedienziele im Browser und den HTTP-Vertrag separat prüfen; keine TUI-Evidenz übernehmen.
4. **Handbuch (A/B Feature 5, C/D Feature 4)** · Probiere einen Sprachwechsel per Tastatur an einer kleinen getaggten PDF aus. Prüfe danach Struktur, Sprache, Lesereihenfolge, Tabellenbezüge und Links automatisch und öffne alle Seiten der endgültigen PDF zur Sichtprüfung. Teste die Navigation im Viewer praktisch. Beziehe beide Nachweise auf denselben PDF-Hash. Tabellenzellen müssen auf die richtigen Überschriften derselben Tabelle verweisen; Codezellen können einen anderen Sprach-Tag haben. Beschrifte Links eindeutig und mache sie auch ohne Farbe erkennbar. Halte persönliche Prüfung, Screenreader und Braille getrennt fest.

5. **Start aus dem Abnahmepaket (A–D)**. Verwende in Handbuch, Schnellstart und Bericht denselben Einstieg. Zeige zuerst PowerShell 7 (`pwsh`) mit `Set-Location`, `(Get-Location).Path` und `Test-Path`. Erkläre das erwartete Verzeichnis und die Ausgabe `True`. Trenne Bash auf macOS und Linux als Alternative ab. Setze die konkreten Paketpfade des Laufs ein. Prüfe in frischen Shells vom Benutzerordner aus die sichtbaren Befehle beider Sprachfassungen bis zum Ergebnis und zum Beenden. Fehlt im Paket eine benötigte Datei oder setzt die Anleitung einen Entwicklungsordner voraus, korrigiere die Anleitung oder das Paket und wiederhole die Prüfung vor der Übergabe. Halte den Nachweis im [Laufbericht](run-report-template.md) fest.

6. **Bedienwege vergleichen.** Erkläre in A/B den Unterschied zwischen dem direkten Befehl (`calc`), dem zeilenweisen Terminaldialog (`calc-dlg`) und dem Formular (`calc-tui`). Zeige in C/D [die API-Aufrufe](shell-examples.md#http-example) im zweiten Terminal mit dem aktuellen lokalen Port. Prüfe mit PowerShell 7 und danach mit curl in Bash jeweils Erfolg, Eingabefehler und Korrektur. Vergleiche Status und Antwortinhalt mit dem Vertrag.

## Aus dem Lauf lernen

Für alle aktuellen und künftigen Feldtests gilt dieselbe Zuordnung. Prüfe für jede Erkenntnis, ob die Regel auch in anderen Projekten ohne Kenntnis des Tests sinnvoll ist. Ordne solche Regeln dem zuständigen Preset als Verbesserungsvorschlag zu. Halte Vorgaben zu Szenarien, konkreten Werkzeugen, Ablageorten und persönlichen Abnahmeschritten im Level-0-Runbook oder seinen Vorlagen fest. Trenne bei gemischten Beobachtungen die allgemeine Regel vom konkreten Beispiel und benenne beide Ziele im Laufbericht.

- **Nach jedem technisch abgeschlossenen Feature:** Eine Zeile pro relevanter Beobachtung in den bestehenden Rückblick schreiben. Benenne Problem, nachvollziehbaren Beleg, übertragbare Regel, Geltungsbereich, Entscheidung und nächste Gegenprobe. „Keine neue Beobachtung“ genügt, wenn nichts hinzugekommen ist. Mache bei einer Wiederaufnahme den kleinsten betroffenen Prüfbereich kenntlich. Ein Rückblick ersetzt keinen Pflichtnachweis.
- **Beim Szenarioabschluss nach persönlicher Abnahme:** Der Maintainer führt alle Sprachpfade im [Laufbericht](run-report-template.md#deutsch-verbesserungen-für-den-nächsten-lauf) zusammen, entfernt Doppelungen und entscheidet, was für welchen Folgelauf übernommen wird. Ein einmalig reproduzierbarer Korrektheits-, Sicherheits-, Berechtigungs- oder Nachweisfehler kann für `Promote` genügen. Effizienzvorschläge bleiben `ObserveAgain`, bis zwei unabhängige Feldbeobachtungen vorliegen; mehrere Features desselben Laufs zählen nicht als unabhängig. Für offene Punkte Verantwortliche und Auslöser für die nächste Prüfung nennen. Blockierte Pflichtnachweise bleiben blockiert, auch wenn andere Sprachpfade fertig sind.
- **Vor dem nächsten Start:** Die [Auftragsvorlage](maintainer-order-template.md) bindet die übernommenen Regeln an Szenario und Sprache. Rückmeldungen aus dem [Lernprüfblatt](learner-review-template.md) werden als eigene Beobachtungen ergänzt, nicht als automatische Ergebnisse. Ausstehende persönliche Prüfungen ausdrücklich so markieren. Das Verfahren startet keinen weiteren Lauf und erlaubt keine Änderung zentraler Regeln, Veröffentlichung oder Bereinigung ohne den jeweiligen Auftrag.

### Beobachtung zu den Handbüchern aus A und B

Der Maintainer bewertet die Handbücher für Java und C# aus B für das
erste Ausbildungsjahr als didaktisch stärker als das Handbuch aus A.
An Java hob er die Seiten 2 und 3 hervor. Seite 2 ordnet die Bedienung nach Programmnamen.
So lässt sich direkt nachschlagen, welche Eingabe erwartet wird und wie
man einen Fehler behebt. Seite 3 erklärt zuerst Eingabe und Rundung.
Danach stehen Beispiele mit Sollwerten (Z01–Z13) und gezielte Korrekturen
(E01–E17). Hinweise für die Entwicklung stehen getrennt am Ende.

Alle sechs Handbücher aus B folgen je Sprache einem ähnlichen Aufbau.
Auf den Schnellstart mit Übung folgen Bedienung und Korrektur, dann
Selbsttests. Alle sechs Sprachpfade sind persönlich abgenommen. Die
Swift-Navigation und der Swift-Lernteil sind die abgenommenen Vorbilder
für diese beiden Bestandteile. Prüfe jede neue Ausgabe eigenständig.
Für PDF-01 sind die geführten Schritte und der Lernteil verbindlich.
Seitenzahlen und Anzahl der Beispiele dürfen variieren.
Prüfe mit dem [Lernprüfblatt](learner-review-template.md),
ob Lernende im ersten Jahr den nächsten Schritt und das richtige Ergebnis
selbst finden. Die Rückmeldung ist eine persönliche Einschätzung.

### Startanleitung für neue Handbücher aus A, B und C

In den acht Handbüchern fehlte eine Prüfung des Rechnernamens. Angaben zum
Startordner und zu Prüfsummen waren unterschiedlich genau. Für neue Ausgaben
gelten die [gemeinsamen Regeln](../../documentation-style.md) und folgende Proben.

- **A und C** · Nenne vor jedem Wechsel Fenster und Umgebung. Prüfe den Namen
  vor und nach dem Wechsel. Zeige den Rückweg auf den Host.
- **B** · Ersetze interne Kürzel wie „B-Mac“ in der privaten Anleitung durch
  die tatsächliche Ausgabe der [Namensprüfung](shell-examples.md#host-check).
  Verwende im öffentlichen Beispiel erfundene Werte.
- **C und D** · Ein Port ist die Nummer, über die du die Anwendung erreichst.
  Zeige die zugewiesene Browseradresse auch ohne neue Startmeldung. Erkläre
  im Container den Unterschied zwischen internem Port und Host-Port.
  Prüfe in beiden Anleitungen alle drei Fälle aus HTTP-01.
- **Alle** · Kopiere die Befehle aus beiden Sprachfassungen in frische
  Terminals. Prüfe PowerShell und Bash getrennt, ausgehend vom Benutzerordner.
  Vergleiche Pfad, Dateinamen und Zahl der geprüften Dateien mit der Liste
  im aktuellen Paket. Halte bei fehlenden oder abweichenden Werten an.

### Gegenproben aus dem gemeinsamen A/C-Lauf

Der E2E-Maintainer übernimmt die folgenden Gegenproben bei der nächsten passenden Ausführung. Grundlage ist ein persönlich abgenommener C#-Lauf auf macOS. Die Hinweise sind Vorschläge für die jeweiligen Presets. Eine Änderung am Preset braucht einen eigenen Auftrag.

| Preset | Beobachtung und nächste Prüfung |
|---|---|
| Autonomous Run | Externe Ergebnisse erforderten lokale Adapter. Prüfe, dass der Runner das Ergebnis einer lesenden Phase unverändert ins Projekt übernimmt und beide Shells dieselbe Bindung validieren. |
| Constitution und Secure Development Assurance | Die Verfassungsprüfung brauchte lokale Origins. Bei manueller Registrierung in C fehlten zunächst 37 Basisdateien. Prüfe isolierte Elternbindung und Vollständigkeit vor Feature 1 getrennt. |
| Agent Parity und Model Routing | Nach Installation waren Befehle unvollständig. Prüfe die erzeugten Befehle und die Erreichbarkeit der Modelle vor dem Start in jedem Test-HOME. |
| Intake und Cross-Platform | A rundete `0.000001 ÷ 2` auf 0, C lieferte `0.0000005`. Lege Präzision und Rundung vorab im Lastenheft fest. Vergleiche Paketstart und geladene Bibliotheken je Plattform. |
| A11Y | Die geschlossene Auswahlliste sendete trotz Pfeiltasten Plus. Prüfe in C/D die Kette von der Auswahl bis zum gesendeten Wert, sichtbaren Ergebnis und der tatsächlichen Ansage. |
| Parallel Autonomous Run | Zwei gleichzeitige Einzelserien prüfen keine Kampagnensteuerung. Diese bleibt B/D vorbehalten. Zeitgewinn erst nach unabhängigem Vergleich bewerten. |

### Feldlehren aus Szenario A

Die [Belegliste](#field-evidence-refs) bindet die vier nur lokal abgeschlossenen Features an ihre Rückblicke. Die Kurzbelege unten bleiben ohne Test-HOME verständlich. `Promote` gilt hier **nur im E2E-Runbook**; neue Plattformen und Sprachen brauchen eigene Nachweise.

| Quelle | Kurzbeleg, Reichweite und Entscheidung | Nächste Gegenprobe |
|---|---|---|
| A-F1 | Falsches SDK und falsche Startlaufzeit lieferten keine Produktbeobachtung; eine früh gebundene Entscheidung passte nicht zu den Endbytes. `Promote`, Start und Phasenübergang A–D; kein fester .NET-Pfad. | Falsche Laufzeit bzw. geänderte Nutzdatei in separater Testkopie: kein Produkt-Pass bzw. keine alte Abnahme übernehmen. |
| A-F2 | Ein Prüfpfad war auf dem Mac ungültig. Die unabhängige Abnahme verglich eine feste Fallliste mit den tatsächlichen Ergebnissen. `Promote`, Prüfpfad, Fallinventar und gezielte Wiederaufnahme A–D; weder `/bin/test` noch die Fallzahl vorgeben. | Einen Pflichtfall weglassen, doppeln oder überspringen; der Prüflauf muss dies jeweils erkennen. |
| A-F3 | Die ältere Regression brauchte frühere Manifestbytes. Die isolierte Archivprobe und der exakte native Modusvergleich lieferten getrennte Nachweise. `Promote`, Archivierung A–D, Terminalprüfung A/B; Darwin-Eigenheiten nicht übertragen. | Geschützte Eingaben vor/nach der Archivprobe vergleichen; bei A/B den Terminalmodus auch nach einem Fehler-Exit vergleichen. |
| A-F4 | Der lesende Prüfer hielt die eigene Schreibsperre zunächst für einen Blocker. Der Runner speicherte die Antwort beim erneuten Versuch ohne Rechteänderung. Beim PDF wurden Tastatursprünge und Struktur am selben Endstand geprüft. `Promote`, Phasenübergang und PDF A–D; konkrete Werkzeuge und Versionen bleiben Beispiele. | Einen Nur-Lese-Versuch ohne Worker-Schreibzugriff und einen kleinen PDF-Sprachwechsel prüfen; danach Enddatei separat abnehmen. |
| A-F1/F2 | Prüfungen zu bündeln könnte Zeit sparen. `ObserveAgain`, nur ein unabhängiger Lauf belegt; keine Messung aktiver Arbeitszeit. | E2E-Maintainer vergleicht beim nächsten unabhängigen Lauf belegte Warte- und Wiederholzeiten, ohne Pflichtprüfungen zu streichen. |

## Lernprüfung, Bericht und spätere Bereinigung

Auszubildende und Entwickler ohne Spezialkenntnisse prüfen **vor** einer Bereinigung, ob sie Lastenheft, Feature, Quellcode, Test und Handbuch miteinander verbinden und Beispiele selbst ausführen können. Sie dokumentieren eigene Beobachtungen statt CI-Ergebnisse nur zu übernehmen. Private Daten, echte Zugangsdaten und ungeprüfte Testeingaben sind ausgeschlossen.

Der zweisprachige Bericht wird als **eine selbstständig lesbare Markdown-Datei** außerhalb des Test-HOME gesichert. Er enthält Run-ID, Auftrag, Plattform, Level-0- und Preset-Stände, Level-1/2-Struktur, Feature-Commits oder Basis plus geprüften lokalen Stand, Befehle, aktuelle und historische Testzahlen getrennt, wichtige Belegauszüge, Artefakt-Hashes, menschliche Prüfung, Fehler und Aussagegrenzen. Git-Statistik ist keine gemessene Arbeitszeit. Der Bericht darf sich nicht ausschließlich auf später gelöschte Pfade stützen. Eine bereinigte öffentliche Fassung erfordert eine gesonderte menschliche Sichtung und Veröffentlichung.

Nach der Übergabe **auf die ausdrückliche persönliche Abnahme warten**. Erst danach die Restarbeiten beginnen. Der [Ablauf für A–D](acceptance.md) trennt diese Entscheidung vom späteren gezielten Löschauftrag. Ohne Löschauftrag alles erhalten. Echte Repositories, Registries, Sandbox-Volumes und fremde Nutzerdaten bleiben geschützt.

---

# End-to-end test of all Spec Kit presets

## Purpose and authority

This runbook extends the [security baseline integration test](../security-baseline-integration-test.md). It describes four repeatable **local** tests of the 15-preset default or approved 16-preset pilot. Reading or preparing these documents starts no test. A maintainer separately requests each scenario run, later report publication and optional cleanup.

An **intake** is a reviewable work request. A **series** is an ordered set of intakes with binding dependencies. A **preset** is a versioned Spec Kit extension. A **hash** is a digital fingerprint of one exact file version. The [learner and accessibility baseline](../../learning-units/LERNENDEN-UND-A11Y-BASIS.md) applies to human review. Files in [intakes/](intakes/) are templates only: no active intake, series membership or start authority.

| Scenario | Product | Languages | Level 2 repositories |
|---|---|---|---|
| A | CLI calculator with dialogue and TUI | One explicitly chosen MSL | 1 |
| B | CLI calculator with dialogue and TUI | C#, Go, Java, Python, Rust, Swift | 6 |
| C | Web calculator | One explicitly chosen MSL | 1 |
| D | Web calculator | C#, Go, Java, Python, Rust, Swift | 6 |

MSL means memory-safe language. B and D coordinate at most three language paths at once. Features run serially within each track. A has five features and B has six series of five features (30 total). C keeps four features and D six series of four (24 total).

## Shared product contract

- Addition, subtraction, multiplication and division share the same domain logic across the command line (CLI), dialogue and terminal form or across the HTTP service and web UI. Test at least `6 + 2 = 8`, `6 - 2 = 4`, `6 * 2 = 12`, `6 / 2 = 3` and `1 / 2 = 0.5`. Operation tokens are `add`, `subtract`, `multiply` and `divide`.
- Invalid input and division by zero return a clear error, never a plausible numeric result. Do not evaluate supplied expressions dynamically.
- The comparable CLI invocation is `calc <left> <operation> <right>`. Success prints only the number and exits 0; errors print text to stderr and exit non-zero. The dialogue prompts one line at a time. The screen-oriented terminal user interface (TUI) shows multiple controls at once. All three applications remain independently usable.
- The comparable web contract uses `POST /calculate` with JSON fields `left`, `operation` and `right`. Success returns HTTP 200 and `{"result": <number>}`; invalid input and division by zero return HTTP 400 and `{"error": "<text>"}`. `GET /` serves the keyboard-usable page. Validate input and render output safely.
- Produce the handbook from versioned text-first source. Complete German comes before equivalent English at about CEFR B2. Review applicable WCAG 2.2 AA criteria for CLI, dialogue, TUI, web and PDF separately. PDF review includes structure, language, headings, reading order, links and text alternatives; an automated check alone does not establish conformance.

### Required for future field tests

Include these rules in the relevant intakes before series approval.
They apply to every programming language and each requested platform.

- **Where to start** · Check the [computer name](shell-examples.md#host-check)
  before changing folders and after switching environments. Include the
  verified name in private guides. When it clarifies a workflow, include a
  [Mermaid diagram with equivalent text](../../documentation-style.md#diagrams-and-publishing).
- **[Checks before starting](../../programming-handbooks.md#checks-before-starting) (A–D)** · In each language, place checks with expected values and stop conditions before the first program call. Test the PDF and QuickStart separately, including direct entry points.
- **PS-01 (A–D)**. Show PowerShell 7 first. Use only fully spelled out
  [cmdlets](shell-examples.md#ps-01) in every PowerShell example in the runbook,
  quick start, handbook source, PDF and report. Check both languages against
  the delivered package. Keep Bash examples separate.
- **HTTP-01 (C/D)**. The quick start and PDF must include the
  [service check](shell-examples.md#service-check) before startup and after
  a break. Check the local address and response on the host and the package
  using the port in the target environment. Reuse a matching instance. Start
  once only if the connection failed and the port is confirmed free. Check
  again. Stop if unsure. Shut down only your own instance. In D check each
  language track separately.
- **TUI-01 (A/B)**. Each [terminal form](intakes/cli-04-tui.md#interaction)
  shows the keys for moving between fields in both directions, selecting an
  operation, calculating, resetting and exiting. Check each action in the package.
  B2 also requires the [Swift checks](tui-frameworks.md#swift-b2-en) for
  automated input, reading order and terminal use. Keep the
  [preset review candidates](preset-review-candidates.md#english) for later evaluation.
- **PDF-01 (A–D)**. In both languages, every handbook guides readers through
  success, error, correction and exit. Give the input and expected outcome
  for every step. Follow the final PDF for [all three programs](intakes/cli-05-handbuch.md#guided-exercise)
  or for [browser and HTTP](intakes/web-04-handbuch.md#guided-exercise).
  Start page 1 with the title, language links and [linked contents](../../documentation-style.md#pdf-navigation).
  On every content page put “Deutsch”, “English” and a link back to
  the contents directly under the first heading.
  Include the [required practice section](../../programming-handbooks.md#english)
  in every programming handbook. Deliver the practice copy and link to it
  from the quick start. Check macOS, Windows and Linux/Ubuntu separately.
  Use the [approved Java proof from B](shell-examples.md#pdf-example) on every
  platform. Set body text and headings in **New Computer Modern** and commands,
  code and key sequences in **DejaVu Sans Mono** with ligatures disabled.
  Verify both embedded font families in the final PDF.

Record expected and actual outcomes per interface in the
[run report](run-report-template.md#english-human-review-and-accessibility).
A missing step or a mismatch with the package keeps the affected feature
open. Correct and retest before handoff. Previous acceptances remain valid.

## Templates and binding order

| Position | CLI series A/B | Web series C/D |
|---|---|---|
| 1 | [CLI calculator](intakes/cli-01-rechner.md) | [HTTP calculator](intakes/web-01-rechner.md) |
| 2 | [Unit and integration tests](intakes/cli-02-tests.md) | [Unit and HTTP integration tests](intakes/web-02-tests.md) |
| 3 | [Terminal dialogue](intakes/cli-03-dialog.md) | [Web UI](intakes/web-03-oberflaeche.md) |
| 4 | [Framework-based TUI](intakes/cli-04-tui.md) | [Documentation and PDF handbook](intakes/web-04-handbuch.md) |
| 5 | [Documentation and PDF handbook](intakes/cli-05-handbuch.md) | not applicable |

New series follow `1 → 2 → 3 → 4 → 5` in A/B and `1 → 2 → 3 → 4` in C/D. C# in A/B requires **Terminal.Gui v2**. See the [framework guide](tui-frameworks.md) for all languages. Completed series retain their original order and evidence. An earlier dialogue run does not establish framework TUI coverage.

For C3, the [WebCalc reference](scenario-c-webcalc.md) covers the form, narrow screens and checks for success, error and correction.

A successor starts only after its predecessor has completed with real tests and evidence. On a later request, turn the matching templates into actual language-specific intakes in each Level 2 repository, review them semantically, and use the existing Intake Authoring, Review and Sequencing workflows to create the active series. Nothing in this package does that automatically.

## Request and isolated setup

Maintain [run statistics](../../spec-kit-runs/README.md#field-runs) in the final
report from the first evidenced start of every field test. Assign a separate
series ID per language track. For a campaign, retain each executed feature's
campaign and worker assignment. Aggregate centrally after personal review and
before cleanup, including partial results.

The [blank request template](maintainer-order-template.md) records scenario, `Host` or `Sandbox`, platform, language for A/C, test HOME, existing model/runner profile, time and stop limits, and responsible maintainer. A missing required value blocks the run. Test repositories use fixed `LocalImplementation`: no pushes, PRs or merges.

First plan the [Documents location and pause for personal acceptance](acceptance.md#english) for A–D.

1. Read-only check the current Level 0 commit, [15-preset matrix](../../../scripts/config/spec-kit-constitution-governance-presets.json), tool versions and local guidance. Inspect script help, syntax and preview before writing. A version listed today is not a substitute for a live check.
2. Select a unique run ID and new, restricted test HOME. Hash the real home README and registry before the run. `--no-remote` alone does **not** isolate the local registry; keep HOME, Git configuration and registry inside the test HOME. The [existing bootstrap exercise](../security-baseline-integration-test.md#lernübung-lokaler-bootstrap-ohne-registrierung-im-echten-workspace) shows macOS/Linux and Windows variants.
3. Bootstrap **exactly one** local Level 1 Git repository for this run. Create one Level 2 Git repository per language inside it; reuse neither an existing project nor another scenario. Check the presets needed for series and campaigns at Level 1; verify the full selected profile and hashes in every Level 2.
4. Create the five (A/B) or four (C/D) intakes and the series in each Level 2. Each feature uses the checked Autonomous Run preset. B and D also use Parallel Autonomous Run for at most three language workers at a time; each worker's features remain serial. Missing or incorrect model binding blocks start.
5. Record tests, preset behavior and human review in the [coverage sheet](preset-coverage-template.md), [report](run-report-template.md) and [learner review sheet](learner-review-template.md). Never reuse old counts.

**Before starting (A–D):** Record the relevant [field lessons](#field-lessons-from-scenario-a) in the request template. Verify the resolved tool and check executable, version, architecture and the runtime actually loaded. Keep caches and temporary files in the test HOME. Where supported, disable unrelated first-run actions such as telemetry or certificate creation. A launch failure is not a product test. Correct only the process environment, not the host profile. Review the audience, acceptance criteria and order of the complete intakes before requesting approval of their exact hashed version.

### Startup and safe resume

1. Default to `constitution-fifteen-governance-presets`. Only use the
   [16-preset matrix](../../../scripts/config/spec-kit-security-scan-governance-presets.json)
   for an authorized `security-scan-sixteen-governance-presets` pilot. Compare
   IDs, priorities, versions, package and installation hashes and generated commands
   with the selected matrix. After functional tests require a current independent
   `Pass` receipt before each pilot handoff with sources, predecessor binding
   and earliest expiry. Changing the default requires a decision after retesting.
2. Check the [calculator contract](calculator-contract.md#english) in every intake.
   Plan all write paths including five guidance files, templates, statistics,
   architecture, README, guide sources and outputs. Exercise authorized model
   access, permissions, build and package launch in PowerShell 7 and Bash.
   Record pinned tools, frameworks, loaded libraries, nonsecret environment
   settings and actual output paths. In the sandbox use the documented standard
   container with internet, writable persistent home, verified Codex login and
   approved work volume.
3. Keep private worktrees and campaigns in durable storage outside temporary
   folders. Use temporary storage only for caches and disposable probes. Keep
   reports and approved packages separately in [Documents](acceptance.md).
   Practise recovery on a copy after restart. Exclude credentials.
4. At a planned stop automatically stop dispatching, reach a safe boundary and
   back up the stop marker, manifest, tasks, versions, worktrees including
   uncommitted changes and evidence. Verify SHA-256 and restore into a separate
   copy. On authorized resume recheck bindings, expiry and services. Reuse
   valid results only and preserve earlier attempts unchanged.

### Checks before feature one

Before feature 1 check Level 1 and 2 constitutions, their parent binding and byte equality. Any required creation approval remains separate from the feature sequence.

For the fifteen-preset profile follow the [integration procedure](scenario-a-integration.md).
Check the full catalog, external postflight for all four roles, isolated
statistics and the assurance context before starting.

### Execution location

[Bash and PowerShell 7 examples](shell-examples.md#english) cover setup, read-only checks, CLI/dialogue/TUI, HTTP and PDF verification. Continue to use the platform's native script variant for bootstrap and maintenance.

| Mode | Preflight | What the result supports |
|---|---|---|
| Host | Native MSL toolchain, Spec Kit, agent, file permissions and isolated test HOME on the actual platform | Only that host platform and its revisions |
| Sandbox | Approved image, native architecture, needed toolchains (all six for B/D), isolated test HOME, mounts, non-root user and allowed ports | The host/container combination and Linux environment in the container |

The first planned host run is macOS; Windows and WSL2/Ubuntu are optional later repeats. Follow the [sandbox operations guide](https://github.com/hindermath/absdd-image-sandbox/blob/main/docs/betrieb/README.md) in Sandbox mode and keep host credentials outside the container. TUI review needs a real interactive terminal. On the host, bind the web app to `127.0.0.1`. Inside the container it may bind to `0.0.0.0` while only the existing host loopback app range `5100–5198` is published. Report missing toolchains, ports or assistive tools as `blocked`; an image rebuild or extra container is not an implicit substitute. Host/sandbox comparison requires two separate runs with separate IDs and as similar source revisions as possible.

### Signing in to Codex on macOS: open Safari explicitly

Run either the [PowerShell 7.3+ block](#safari-powershell) or the Bash block below it in Terminal.app on the macOS host. Set `test_home` or `$testHome` to this run's existing isolated test home. Device-code sign-in must be allowed for your ChatGPT account or workspace ([Codex authentication](https://developers.openai.com/codex/auth)). The previous flow did not work on Mac B with Edge as the default browser. Both blocks explicitly open Safari without changing the default browser.

Enter the one-time code only on the OpenAI page that Codex identifies, in Safari. Expect `Logged in using ChatGPT`. Stop if Safari does not open or device-code sign-in is blocked. Do not copy host credentials. The sign-in file in the test home is confidential; keep it out of Git and the report. Sign-in status does not replace the runner's model-access check.

## Functional evidence for all 15 presets

Before the first feature run, retain the versions and hashes actually
installed from the installation manifest or preset lock. Do this once per
run in A and C and per language track in B and D. Also retain the package
state for shared Level 1 campaign checks and record their evidence once.
Each affected track refers to that evidence.

Link each functional check to its package state. The
[coverage matrix](preset-coverage-template.md#preset-evidence-fields)
defines the required fields. The current planned matrix cannot supply missing
historical version evidence. Installation alone does not count. Each preset
needs the following minimum evidence:

| Preset | Minimum evidence in the scenario package |
|---|---|
| Constitution Governance | Verify constitutions, parent binding and byte equality before feature 1 |
| Security Governance | Feature input, file and execution boundaries reviewed |
| Secure Development Assurance Governance | Review decision with traceable evidence and open items |
| Architecture Governance | Architecture decision and trust boundaries |
| iSAQB Architecture Governance | Testable quality or architecture scenario |
| A11Y Governance | CLI/dialogue/TUI or web/PDF review path with text result |
| Cross Platform Governance | Platform assumptions and matching build/test commands |
| Agent Parity Governance | Consistent installed agent surfaces |
| Model Routing Governance | Successful, exactly bound runner preflight |
| Intake Authoring Governance | Five intakes per A/B track, four per C/D track |
| Intake Review Governance | Semantic intake review |
| Intake Sequencing Governance | Validated binding order and eligibility |
| Autonomous Run Governance | Feature state and completed single run |
| Parallel Autonomous Run Governance | B or D campaign with bounded, separate workers |
| Project Statistics Governance | Reproducible statistics from actual commits |

Across A and B, every preset needs at least one positive functional result; C and D repeat applicable checks at web trust boundaries. Parallel Autonomous Run is exercised in B and D and is justified `not applicable` in A/C. Test protective negative gates with harmless separate fixtures, never by damaging an active run. Open or blocked preset evidence prevents a claim that all 15 passed.

### Evidence for community submissions

Prepare each submission in Level 0 under separate approval. Use the same
four claims in the product README and issue. Check public access to each
link and share only approved, sanitized evidence. Consumer repositories
supply records. Level 0 maintains the template.

Use the [Scenario A mapping](evidence/scenario-a-mac-b-csharp.md#preset-submission-links)
as a model for each new public report. Recheck the claims for each release.
Replace the prompts below with verified facts. State gaps explicitly.

- **Practical use** — [Public Level 2 project and registry at a fixed commit]
  records [preset and enabled version]. Link a run record for actual execution.
- **Field testing** — [Scenario and preset-specific report section at a fixed
  commit or immutable tag] records [behavior, platform, language, runtime,
  mode and tested version]. Compare the tested and submitted versions using
  `ExactVersion`, `Historical` or `LaterVersion`. Leave the relation unassigned
  if the tested version is unknown.
- **Continuous improvement** — [Observation] led to [linked change or planned
  follow-up check]. Distinguish proposed, implemented and verified changes.
  Say when public evidence is unavailable.
- **Evidence boundaries** — [`Positive`, `Partial` or `NotCovered`] applies to
  [scope]. [Remaining checks] are open. Only `Positive` supports a bounded
  functional result. Installation, CI, reviews and usage counts alone cannot
  establish it. Check the real-project box only with matching version-bound
  project test evidence.

### Phase handoff and acceptance

1. **Application and tests (A–D):** Start with a runnable test that fails for the expected product reason, then show the same test passing. Derive unique required case IDs from the current contract. Use separate test data to prove that missing, duplicate or skipped required cases are detected. Pass CLI arguments directly and compare both streams and exit status separately. For HTTP, check status and response body separately. Build in a fresh isolated directory. Count runner self-tests, product cases and independent acceptance separately.
2. **Phase handoff (A–D):** A read-only analysis returns its result; the runner saves the response outside the analysis's write permissions. Wait for the final structured attempt result. Verify phase, attempt, result and the associated artifact hash before binding the independent acceptance decision. Stop on a mismatch: retain failed evidence and repeat only the affected check after confirming its inputs. If regression needs earlier inputs, use a verified, authorized isolated archive copy and compare product sources. Do not change live manifests or the real Git index for that check.
3. **User interface:** In A/B, check the dialogue (feature 3) and TUI (feature 4) separately with real terminal input. Observe keyboard use, focus, error recovery, exit and restored terminal mode. Do not mask mode differences. A pseudoterminal (PTY) allows automated terminal input but is not evidence of terminal GUI or assistive technology use. In C/D, verify equivalent tasks in the browser and verify the HTTP contract separately; do not borrow TUI evidence.
4. **Handbook (A/B feature 5, C/D feature 4)** · Test one keyboard language switch on a small tagged PDF first. On the final PDF, check structure, language, reading order, table associations and links automatically, open all pages for visual review and operate links in a viewer. Bind both records to the same PDF hash. Data cells must reference the correct headers in the same table; code cells may have a different language tag. Use clear link labels and cues other than color. Record personal review, screen reader and Braille separately.

5. **Start from the acceptance package (A–D)**. Use the same entry point in the handbook, quick start and report. Show PowerShell 7 (`pwsh`) first with `Set-Location`, `(Get-Location).Path` and `Test-Path`. Explain the expected folder and the result `True`. Give Bash as a separate alternative on macOS and Linux. Use the actual package paths for this run. From fresh shells in the home folder, test both languages’ visible commands through the first result and exit. If a required file is missing or the instructions assume a development checkout, correct the package or guide and retest before handover. Record evidence in the [run report](run-report-template.md).

6. **Compare ways to use the calculator.** In A/B explain the difference between a single command (`calc`), a line-based dialogue (`calc-dlg`) and a form (`calc-tui`). In C/D show [API calls](shell-examples.md#http-example) in a second terminal using the current local port. Run success, invalid input and correction in PowerShell 7 first and then with curl in Bash. Check status and body against the contract.

## Learn from each run

Apply the same rule to all current and future field tests. For each lesson, ask whether other projects could use the rule without knowing the test. Propose such rules for the relevant preset. Keep scenario instructions, specific tools, storage locations and personal acceptance steps in the Level 0 runbook or its templates. For mixed observations, separate the general rule from the concrete example and name both destinations in the run report.

- **After each technically completed feature:** Add one row per relevant observation to the existing retrospective. Record problem, traceable evidence, reusable rule, scope, decision and next check. If nothing new was observed, one sentence is enough. On resume, identify the smallest affected check scope. A retrospective is not a substitute for required evidence.
- **At scenario closeout after personal acceptance:** The maintainer combines every language track in the [run report](run-report-template.md#english-improvements-for-the-next-run), removes duplicates and decides what to carry into which next run. One reproducible correctness, security, permission or evidence defect can justify `Promote`. Efficiency suggestions remain `ObserveAgain` until there are two independent field observations; different features of one run are not independent. Name the owner and recheck trigger for open items. Blocked required evidence stays blocked even when other language tracks are complete.
- **Before the next start:** The [request template](maintainer-order-template.md) binds adopted rules to the scenario and language. Add observations from the [learner review sheet](learner-review-template.md) as human feedback, not automated results. Explicitly mark a personal review that has not yet happened as pending. This process starts no further run and grants no authority to change central rules, publish or clean up.

### Observation on the handbooks from A and B

For first-year learners, the maintainer prefers the Java and C# handbooks
from B to the handbook from A. He highlighted pages 2 and 3 of the Java
handbook. Page 2 groups instructions by program name.
Readers can find the expected input and how to fix an error. Page 3
explains input and rounding first. Examples with expected values (Z01–Z13)
and targeted corrections (E01–E17) follow. Developer notes come last in
a separate section.

All six B handbooks follow a similar pattern in both languages.
A quick start with an exercise leads to operation and correction, then
self-checks. All six language tracks received personal acceptance. The Swift
navigation and practice section are the approved models for those two parts.
Check each new edition independently. PDF-01 requires both guided steps
and a practice section. Page numbers
and example counts may vary.
Use the [learner review sheet](learner-review-template.md#english-guided-steps)
to check whether first-year learners can find the next step and expected
result on their own. This feedback is a personal assessment.

### Starting instructions for new A, B and C handbooks

All eight handbooks lacked a computer name check. Starting folders and
checksums were described in varying detail. Apply the [shared rules](../../documentation-style.md#english)
and these checks to future editions.

- **A and C** · Identify the window and environment before each switch.
  Check the name before and after the switch. Show how to return to the host.
- **B** · In private instructions, replace internal labels such as “B-Mac”
  with the actual [computer name check](shell-examples.md#host-check)
  output. Use fictional values in public examples.
- **C and D** · A port is a number used to reach an application. Show the
  assigned browser address even when there is no new startup message. For
  containers, explain internal and host ports. Check all three HTTP-01 cases
  in both guides.
- **All** · Copy commands from both language editions into fresh terminals.
  Test PowerShell and Bash separately, starting in the home folder. Compare
  the path, file names and count of checked files against the list in the
  current package. Stop if anything is missing or differs.

### Follow-up checks from the joint A/C run

The E2E maintainer carries these checks into the next applicable run. They derive from one personally accepted C# run on macOS. Changes to the presets themselves require separate work requests.

| Preset | Observation and next check |
|---|---|
| Autonomous Run | External results required local adapters. Check that the runner preserves read-only phase output when importing it into the project and both shells validate the same binding. |
| Constitution and Secure Development Assurance | Constitution checks required local origins. Manual registration in C initially missed 37 baseline files. Check isolated parent binding and completeness separately before feature one. |
| Agent Parity and Model Routing | Commands were incomplete after installation. Check generated commands and live model access in each test HOME before starting. |
| Intake and Cross-Platform | A rounded `0.000001 ÷ 2` to 0 while C returned `0.0000005`. Define precision and rounding in the intake. Compare package startup and loaded libraries on each platform. |
| A11Y | The collapsed list sent Plus despite arrow key input. In C/D trace selection through the transmitted value, displayed result and actual announcement. |
| Parallel Autonomous Run | Two concurrent single series leave campaign control untested. Check it in B/D. Assess time savings only with an independent comparison. |

### Field lessons from Scenario A

The [evidence references](#field-evidence-refs) bind the four locally completed features to their retrospectives. These summaries stand on their own without the test HOME. `Promote` applies **only to this E2E runbook**; new platforms and languages require their own evidence.

| Source | Evidence summary, scope and decision | Next check |
|---|---|---|
| A-F1 | Wrong SDK and startup runtime yielded no product observation; an early decision did not match the final bytes. `Promote`: startup and phase handoff A–D; no fixed .NET path. | In a separate test copy, use a wrong runtime or changed artifact: do not declare a product pass or reuse the old approval. |
| A-F2 | A check executable path was invalid on the Mac. Independent acceptance compared a fixed inventory with actual outcomes. `Promote`: executable path, inventory and scoped resume A–D; do not prescribe `/bin/test` or the case count. | Omit, duplicate or skip a required case; the check must detect each case. |
| A-F3 | Older regression evidence needed earlier manifest bytes. The isolated archive run and exact native mode comparison produced separate proof. `Promote`: archive use A–D and terminal checks A/B; do not generalize Darwin behavior. | Compare protected inputs before/after the archive check. For A/B compare the restored terminal mode after an error exit as well. |
| A-F4 | The read-only reviewer first mistook its write restriction for a blocker. On retry, the runner saved the result without granting more rights. PDF structure and real keyboard navigation were checked on the same final file. `Promote`: phase handoff and PDF A–D; specific tools and versions are examples. | Test read-only result handling and an early keyboard language switch, then validate the final file separately. |
| A-F1/F2 | Batching checks might save time. `ObserveAgain`: only one independent run and no measurement of active work time. | The E2E maintainer compares observed wait and rerun times in the next independent run without dropping required checks. |

<a id="field-evidence-refs"></a>

**Belegreferenzen / Evidence references** — A, C# auf/on Mac B, 21.11.2026, `LocalImplementation`. Pfade sind relativ zum damaligen Test-Repo; SHA-256 bindet die Original-Rückblicke, die Kurzbelege oben bleiben eigenständig. / Paths are relative to the original test repository; SHA-256 identifies the original retrospectives and the summaries above stand on their own.

DE: Dokumentationsregeln aus einem Feldlauf: A-F1 bis A-F4 sind direkt belegte Funktions- oder Nachweisbefunde; die Übertragung ist noch kein Plattformtest. Alle vier Features sind technisch abgeschlossen. Die persönliche Gesamtprüfung steht aus; „alle 14 Presets bestanden“ folgt aus diesem Lauf nicht. / EN: Documentation rules from one field run: A-F1 through A-F4 are directly evidenced behavior or verification findings, not proof on other platforms. All four features are technically complete. The overall personal review is pending, and this run does not establish that all 14 presets passed.

| ID | Originalpfad / Original path | SHA-256 |
|---|---|---|
| A-F1 | `specs/001-cli-rechner/retrospective.md` | `d121a052269cf624a340838bbb5ca5407c413f475d0d5ef072b62a84f4327533` |
| A-F2 | `specs/002-cli-tests/retrospective.md` | `b8df2235609d71bfa0795d509d4d75e2ccd60e2dca09160472f2fb851f78b05c` |
| A-F3 | `specs/003-cli-tui/retrospective.md` | `ddf8f6cb746d8aee91d28099f0e8cd00a70560f5aa3fbd1bdbccea8c11982a6b` |
| A-F4 | `specs/004-cli-handbuch/retrospective.md` | `576ac4fea4ec810a687b3b5ccd25f9117a9419d724e6ec0d4b88c7c78fc9b88e` |

## Learner review, report and later cleanup

Before cleanup, apprentices and developers without specialist knowledge trace intake, feature, source, tests and handbook, run the examples themselves and record their own observations. Do not treat CI alone as their review. Use no private data, real credentials or unreviewed test inputs.

Keep the bilingual report as **one self-contained Markdown file** outside the test HOME. Include run ID, request, platform, Level 0 and preset versions, Level 1/2 layout, feature commits or base plus verified local state, commands, separate current and historical test counts, key evidence excerpts, artifact hashes, human review, failures and evidence limits. Git statistics are not measured work time. Do not rely only on paths that cleanup will delete. A sanitized public version needs separate human review and publication.

After handoff, **wait for explicit personal acceptance** before closeout. The [A–D procedure](acceptance.md#english) separates this decision from a later targeted deletion request. Keep everything without a deletion request. Protect real repositories, registries, sandbox volumes and unrelated user data.

## Dokumentationsauswirkung / Documentation impact

**UpdateRequired.** DE: Prüfe PS-01, HTTP-01 für C/D, TUI-01 und PDF-01 einschließlich Lernteil vom Auftrag über die Lastenhefte und Shell-Beispiele bis zum Lernprüfblatt und Laufbericht. Die zentrale Abdeckungsmatrix definiert die
versionsgebundenen Nachweise. Maintainer und Prüfende folgen dem Leserpfad
vom Runbook über Auftrag und Matrix zum Laufbericht und prüfen die
öffentlichen Angaben im Produkt-README und in der Einreichung. Verantwortlich ist der
E2E-Maintainer. Diese zweisprachigen Dokumente sind `sourceOnly`. Wiedervorlage
bei Änderungen am Profil, an der Abnahme, Ablage oder am Nachweisformat.

**EN:** Check PS-01, HTTP-01 for C/D, TUI-01 and PDF-01 including the practice section from the request through the intakes and shell examples to the learner review sheet and run report. The central coverage matrix defines the version-bound evidence.
Maintainers and reviewers follow the runbook, request and matrix through to
the run report and check the public claims in the product README and
submission. The E2E maintainer owns these bilingual `sourceOnly` documents.
Revisit when the profile, acceptance, storage or evidence format changes.
