#Requires -Version 7.4
<#
.SYNOPSIS
Prüft den Import, die Hilfe und die Beispieldaten ohne zusätzliche Pakete.
Checks import, help and sample data without extra packages.
.EXAMPLE
./Test-Inventory.ps1
#>
[CmdletBinding()]
param()
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$module = Import-Module "$PSScriptRoot/Inventory.psd1" -Scope Local -PassThru
try {
    $help = Get-Help Get-InventoryFinding -Examples
    if (!$help.examples) { throw 'Hilfe fehlt. / Help missing.' }
    $report = Join-Path $PSScriptRoot 'examples/report.json'
    $rows = @(Get-InventoryFinding -Path $report -InventoryNumber INV-104)
    if ($rows.Count -ne 1 -or $rows[0].Reason -cne 'duplicate' -or
        ($rows[0].SerialNumbers -join ',') -cne 'SN-1001,SN-1002') {
        throw 'Unerwarteter Treffer. / Unexpected match.'
    }
    if (@(Get-InventoryFinding -Path $report -InventoryNumber INV-000).Count -or
        @(Get-InventoryFinding -Path "$PSScriptRoot/examples/empty.json").Count) {
        throw 'Leere Liste erwartet. / Expected empty list.'
    }
    $rejected = $false
    try { Get-InventoryFinding -Path "$PSScriptRoot/examples/invalid.json" }
    catch { $rejected = $true }
    if (!$rejected) { throw 'Ungültige Eingabe akzeptiert. / Invalid input accepted.' }
} finally {
    Remove-Module -ModuleInfo $module
}
'Prüfung bestanden. / Test passed.'
