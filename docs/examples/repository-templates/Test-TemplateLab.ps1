<#
.SYNOPSIS
Vorversuch mit festgelegten Git-Ständen wiederholen. / Repeat the lab at pinned Git revisions.
.DESCRIPTION
DE: -WhatIf zeigt den geplanten Lauf ohne Änderungen. Fehler beenden den Lauf.
EN: -WhatIf previews the run without changes. Errors stop execution.
.PARAMETER SourceParent
Ordner mit separaten TinyPl0- und TinyCalc-Klonen / Parent of separate TinyPl0 and TinyCalc clones
.PARAMETER Help
Hilfe anzeigen / Show help
.EXAMPLE
./Test-TemplateLab.ps1 -SourceParent ../../../..
#>

#Requires -Version 7.2
[CmdletBinding(SupportsShouldProcess,DefaultParameterSetName='Run')]
param(
    [Parameter(ParameterSetName='Run')][string]$SourceParent,
    [Parameter(Mandatory,ParameterSetName='Help')][Alias('h','-help')][switch]$Help
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
if ($Help) { Get-Help $PSCommandPath -Full; return }
Import-Module "$PSScriptRoot/RepositoryTemplate.psm1" -Scope Local
Test-TemplateLab @PSBoundParameters
