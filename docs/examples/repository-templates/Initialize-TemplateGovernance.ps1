<#
.SYNOPSIS
Acht lokale Presets einrichten. / Install eight local presets.
.DESCRIPTION
DE: -WhatIf zeigt den geplanten Lauf ohne Änderungen. Fehler beenden den Lauf.
EN: -WhatIf previews the run without changes. Errors stop execution.
.PARAMETER Target
Frisch erzeugtes Startprojekt / Newly generated starter
.PARAMETER Help
Hilfe anzeigen / Show help
.EXAMPLE
./Initialize-TemplateGovernance.ps1 -Target ../StackLab -WhatIf
#>

#Requires -Version 7.2
[CmdletBinding(SupportsShouldProcess,DefaultParameterSetName='Run')]
param(
    [Parameter(Mandatory,ParameterSetName='Run')][string]$Target,
    [Parameter(Mandatory,ParameterSetName='Help')][Alias('h','-help')][switch]$Help
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
if ($Help) { Get-Help $PSCommandPath -Full; return }
Import-Module "$PSScriptRoot/RepositoryTemplate.psm1" -Scope Local
Initialize-TemplateGovernance @PSBoundParameters
