#Requires -Version 7.4
<#
.SYNOPSIS
Testet ein lokales Regelpaket in einer eigenen Kopie.
Tests a local preset in a disposable workspace.
.PARAMETER Preview
Zeigt die Schritte ohne Änderungen. / Show steps without making changes.
.EXAMPLE
./Test-Preset.ps1 -Preview
.EXAMPLE
./Test-Preset.ps1
#>
[CmdletBinding()]
param([switch]$Preview)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
if ($Preview) {
    'Vorschau ohne Änderungen. / Preview without changes.'
    '1. Temporäres Projekt erstellen. / Create temporary project.'
    '2. specify preset add --dev ./preset'
    '3. specify preset resolve inventory-checklist'
    '4. specify preset remove inventory-review'
    '5. Anfangszustand prüfen und Testordner löschen. / Check initial state and delete temporary folder.'
    return
}

function Invoke-PresetTool {
    param([string[]]$Arguments)
    $log = & $cli preset @Arguments
    if ($LASTEXITCODE -ne 0) {
        throw "Spec Kit ist fehlgeschlagen. / Spec Kit failed. $log"
    }
    return ($log -join '')
}

$cli = (Get-Command specify -CommandType Application).Source
$source = Join-Path $PSScriptRoot 'preset'
$checklist = 'templates/inventory-checklist.md'
$workspace = [IO.Directory]::CreateTempSubdirectory('inventory-review-')
try {
    # Copy only the two expected inputs. / Nur die beiden erwarteten Dateien kopieren.
    $package = Join-Path $workspace.FullName 'package'
    $project = Join-Path $workspace.FullName 'project'
    $registry = Join-Path $project '.specify/presets/.registry'
    $installed = Join-Path $project '.specify/presets/inventory-review'
    $null = New-Item -ItemType Directory -Path "$project/.specify/templates", "$project/.specify/presets", "$package/templates"
    foreach ($name in 'preset.yml', $checklist) {
        Copy-Item -LiteralPath (Join-Path $source $name) -Destination (Join-Path $package $name)
    }
    $initial = "{`n  `"schema_version`": `"1.0`",`n  `"presets`": {}`n}"
    Set-Content -LiteralPath $registry -Value $initial -NoNewline -Encoding utf8NoBOM
    Push-Location -LiteralPath $project
    try {
        $null = Invoke-PresetTool -Arguments 'add', '--dev', $package
        $data = Get-Content -LiteralPath $registry -Raw | ConvertFrom-Json -AsHashtable
        if ($data.presets.Count -ne 1 -or $data.presets['inventory-review'].version -ne '1.0.0' -or
            !$data.presets['inventory-review'].enabled) {
            throw 'Installation prüfen. / Check installation.'
        }
        '1. Installiert / Installed inventory-review 1.0.0'
        $result = Invoke-PresetTool -Arguments 'resolve', 'inventory-checklist'
        $target = Join-Path $installed $checklist
        if (!$result.Contains('inventory-review') -or
            (Get-FileHash -LiteralPath $target).Hash -ne (Get-FileHash -LiteralPath "$package/$checklist").Hash) {
            throw 'Prüfliste stimmt nicht überein. / Checklist mismatch.'
        }
        '2. Prüfliste gefunden / Checklist found'
        Get-Content -LiteralPath $target
        $null = Invoke-PresetTool -Arguments 'remove', 'inventory-review'
        $after = Get-Content -LiteralPath $registry -Raw | ConvertFrom-Json -AsHashtable
        $remaining = @(Get-ChildItem -LiteralPath $project -Recurse -Force -File)
        if ($after.presets.Count -ne 0 -or $after.schema_version -ne '1.0' -or
            (Test-Path -LiteralPath $installed) -or $remaining.Count -ne 1 -or
            (Invoke-PresetTool -Arguments 'resolve', 'inventory-checklist').Contains('inventory-review')) {
            throw 'Reste gefunden. / Residual data found.'
        }
        '3. Entfernt und geprüft / Removed and verified'
    } finally { Pop-Location }
} finally {
    # Only the fresh private workspace. / Nur der neue eigene Testordner.
    $workspace.Delete($true)
}
'4. Testordner gelöscht. / Temporary folder deleted.'
