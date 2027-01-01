# Szenario A · Integrationsprüfung / Scenario A integration checks

## Deutsch

Diese Schritte ergänzen den [Feldtest](README.md) für das 15er-Profil.
Ein erfolgreicher Modellabruf allein genügt nicht. Die frühere Viererserie bleibt historisch.

1. Wähle eine vertrauenswürdige Installation und prüfe die Paketstände gegen
   die freigegebene Matrix. Der unveränderte Katalog von Constitution Governance
   v0.1.2 scheitert an fehlenden Routingfeldern. Prüfe die veröffentlichte Version der
   aktuellen Matrix. Eine geänderte Testkopie getrennt ausweisen.
2. Erzeuge das lokale Modellprofil mit dem gewählten Katalog über
   `resolve-model-routing.sh -Action Refresh -RoutingRoot …` oder PowerShell.
   Prüfe zunächst mit `-WhatIf`. Verwende für Profil, Prüfskript und Ausgabe einen
   privaten, vom Worker getrennten Ordner. Wähle geprüfte physische Pfade ohne
   Verknüpfungen. Der Worker darf weder Skript noch Interpreter ändern können.
3. Binde das Prüfsystem mit dem Beispiel unten. Die Nachprüfung erhält Phase,
   Versuch, Ergebnisdatei, Nutzdaten und Status in dieser Reihenfolge.
   Sie muss Versuch und Prüfsummen selbst prüfen und den vereinbarten fachlichen
   Test ausführen. Fehler führen zu einem Rückgabecode ungleich null.
   Der Prüfsummenvergleich gilt beim Binden. Vor dem Lauf erneut vergleichen.
   Ohne gültige Ausgabe anhalten. Nach jeder Profiländerung neu binden.
4. Prüfe den vollständigen Status mit `Validate`. Erst danach folgen die
   Modellvorprüfung und der eigentliche Lauf. Lesephasen behalten ihre Rechte.
   Ein unbekannter Befehl, eine fehlende Rolle oder ein falscher Hash sperrt den Start.
5. Lege für die Statistik vor Änderungen eine saubere lokale Kopie des
   bestätigten Commits an. Bei bereits laufenden Projekten den Stand separat
   klonen und keine Arbeitsdateien übernehmen. Nur im gewählten Testklon und
   mit lokaler Schreibfreigabe `init` und `update` jeweils erst mit `--dry-run`
   ausführen. Versioniere die Initialisierung getrennt. Nutze immer
   `--config docs/project-statistics-pilot/config.json` und denselben Stichtag.
   Prüfe danach mit `status` sowohl `reproducible` als auch `current`.
   Der Messstand umfasst den Konfigurationscommit, keine unversionierten Features.
   Nie Änderungen für eine Statistik verstecken oder den Standardbericht ersetzen.
6. Erstelle mit freigegebenem Kontext die [Assurance-Belege](../../../.specify/presets/secure-development-assurance-governance/templates/secure-development-evidence-contract.md).
   Vor Feature 1 die Baseline mit dem Projektmanifest binden. Danach Änderungen,
   Image-Bezug und Abschluss getrennt bewerten. Im Trainingsmodus pro Prüfung
   eine Anleitung anlegen. Das installierte Prüfskript mit `review` für jedes
   Gate und `status` mit dem exakten Verzeichnis aufrufen. `NeedsRemediation`
   ist ein offener Befund. Keine Freigabe aus einem erfolgreichen Skriptstart ableiten.
7. Erfasse bei Intake Sequencing die Paketversion und die Generatorversion getrennt.
   Bei 0.3.0 müssen beide 0.3.0 ausweisen. Bei aktivierten Übergaben die Datei
   und ihren SHA-256-Wert vor dem nächsten Schritt prüfen.
   Für die Dokumentationsversionen 0.2.13 und 0.2.14 ist Generator 0.2.12 beabsichtigt.
   Prüfe mit `tests/test-template-integrity.ps1` im Preset und erhalte historische Belege.

## English

These steps cover the fifteen-preset field test. The earlier four-feature series remains historical.

1. Check the trusted installation against the approved matrix. The original
   Constitution Governance v0.1.2 catalog lacks required fields. Check the published
   version in the current matrix separately from any test candidate.
2. Preview Refresh with `-WhatIf` and pass the same routing root to discovery
   and validation. Keep the trusted profile, validator and output in a private
   directory outside the worker. Use physical paths without links and protect
   the interpreter and script from worker writes.
3. Bind all four roles using the example below. The independent script receives
   phase, attempt, result file, payload and state in order. It must verify
   identity and hashes, run the agreed acceptance checks and exit nonzero on
   failure. Recheck the digest before execution. Rebind after every refresh.
4. Run Validate against the full state before model preflight and execution.
   Keep read-only phases restricted. Stop on invalid bindings.
5. Measure a separate clean local clone at a verified revision. Preview init
   and update before authorized writes, commit only the initialization in
   that clone and use the same cutoff and pilot configuration throughout.
   Check reproducibility and freshness. Uncommitted changes are outside the
   measurement. Preserve the canonical ledger and the worker.
6. Before feature one bind the authorized baseline to the project manifest.
   Review delta, image impact and closure independently. Provide one runbook
   per training gate. Run each review and status for the exact directory.
   Keep remediation and human decisions visible.
7. Capture package and generator separately. Both must report 0.3.0 for the
   0.3.0 package. When handoffs are enabled, check the file and its SHA-256
   before the next step. Intake Sequencing documentation
   releases 0.2.13 and 0.2.14 retain generator 0.2.12. Run the package template
   integrity test and preserve historical receipts.

## Beispiel / Example

Verwende geprüfte absolute Pfade und einen unabhängig bestätigten SHA-256.
Wähle für `$newProfile` eine neue Datei im privaten Profilordner.
`Start-Process` startet die Skripte in PowerShell 7. Der erste Schritt
erzeugt ein Profil. Der zweite prüft es ohne Modellstart. Verwende eine
unvollständige Ausgabe nach einem Fehler nicht weiter.

Use reviewed absolute paths and an independently confirmed SHA-256.
Choose a new file in the private profile directory for `$newProfile`.
`Start-Process` runs the scripts in PowerShell 7. The first step generates
a profile. The second checks it without starting a model. Discard partial
output after a failure.

```powershell
$paths = $sourceProfile, $catalog, $worker, $gate, $newProfile, $stateFile
foreach ($path in $paths) {
    if (-not $path -or $path -match '["\r\n]' -or $path -match '[\\/]$') {
        throw 'Check the paths and remove trailing separators.'
    }
}
if ($digest -notmatch '^[a-fA-F0-9]{64}$') { throw 'Check the digest.' }
$options = @{
    FilePath = 'pwsh'
    Wait = $true
    PassThru = $true
    NoNewWindow = $true
    ErrorAction = 'Stop'
}
$createArgs = @(
    '-NoProfile -File ./scripts/resolve-model-routing-runner.ps1'
    ('-ConfigPath "{0}" -RoutingRoot "{1}"' -f $sourceProfile, $catalog)
    ('-Worktree "{0}" -PostflightPath "{1}"' -f $worker, $gate)
    "-PostflightSha256 $digest"
)
$target = New-Item -Path $newProfile -ItemType File -ErrorAction Stop
$create = Start-Process @options -ArgumentList $createArgs -RedirectStandardOutput $target.FullName
if ($create.ExitCode -ne 0 -or -not (Get-Content -LiteralPath $newProfile -Raw -ErrorAction Stop)) {
    throw 'Profile creation failed.'
}
$script = Join-Path $catalog 'autonomous-run-governance/scripts/invoke-autonomous-model-phase.ps1'
$checkArgs = @(
    ('-NoProfile -File "{0}" -Action Validate' -f $script)
    ('-RoutingRoot "{0}" -State "{1}"' -f $catalog, $stateFile)
    ('-RunnerConfig "{0}"' -f $newProfile)
)
$check = Start-Process @options -ArgumentList $checkArgs
if ($check.ExitCode -ne 0) { throw 'Validation failed.' }
```
