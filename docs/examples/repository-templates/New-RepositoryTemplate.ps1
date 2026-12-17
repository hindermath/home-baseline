<#
.SYNOPSIS
Startprojekt anzeigen oder erzeugen. / Preview or create a starter.
.DESCRIPTION
DE: -WhatIf zeigt den geplanten Lauf ohne Änderungen. Fehler beenden den Lauf.
EN: -WhatIf previews the run without changes. Errors stop execution.
.PARAMETER Config
JSON-Konfiguration / JSON configuration
.PARAMETER Parent
Bestehender Zielordner / Existing parent directory
.PARAMETER Write
Neue Dateien schreiben / Write new files
.PARAMETER Governance
Regeln installieren / Install governance
.PARAMETER Help
Hilfe anzeigen / Show help
.EXAMPLE
./New-RepositoryTemplate.ps1 -Config ./compiler.json -Parent .. -Write -WhatIf
#>

#Requires -Version 7.2
[CmdletBinding(SupportsShouldProcess,DefaultParameterSetName='Run')]
param(
    [Parameter(Mandatory,ParameterSetName='Run')][string]$Config,
    [Parameter(Mandatory,ParameterSetName='Run')][string]$Parent,
    [Parameter(ParameterSetName='Run')][switch]$Write,
    [Parameter(ParameterSetName='Run')][switch]$Governance,
    [Parameter(Mandatory,ParameterSetName='Help')][Alias('h','-help')][switch]$Help
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
if ($Help) { Get-Help $PSCommandPath -Full; return }
Import-Module "$PSScriptRoot/RepositoryTemplate.psm1" -Scope Local
New-RepositoryTemplate @PSBoundParameters
