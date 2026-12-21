<#
.SYNOPSIS
Acht Vorlagen und JSON-Austausch in temporären Ordnern prüfen.
Verify eight starters and JSON exchange in temporary directories.
.DESCRIPTION
DE: -WhatIf zeigt den geplanten Lauf ohne Änderungen. Fehler beenden den Lauf.
EN: -WhatIf previews the run without changes. Errors stop execution.
.PARAMETER Full
Zusätzlich Presets, GSDB, Git und Statistik prüfen / Include presets, GSDB, Git and statistics
.PARAMETER Help
Hilfe anzeigen / Show help
.EXAMPLE
./Test-RepositoryTemplate.ps1 -Full
#>

#Requires -Version 7.2
[CmdletBinding(SupportsShouldProcess,DefaultParameterSetName='Run')]
param(
    [Parameter(ParameterSetName='Run')][switch]$Full,
    [Parameter(Mandatory,ParameterSetName='Help')][Alias('h','-help')][switch]$Help
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
if ($Help) { Get-Help $PSCommandPath -Full; return }
Import-Module "$PSScriptRoot/RepositoryTemplate.psm1" -Scope Local
Test-RepositoryTemplate @PSBoundParameters
