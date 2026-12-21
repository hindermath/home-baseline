using namespace System.Text.Json
using namespace System.Collections.Generic
Set-StrictMode -Version Latest

function Test-InventoryId {
    param([string]$Value)
    return $Value -cmatch '\A[A-Z0-9-]{1,32}\z'
}

function Read-InventoryReport {
    param([JsonElement]$Root)

    # Count and exact field names reject repeated and unknown properties.
    if (@($Root.EnumerateObject()).Count -ne 2 -or $Root.GetProperty('schemaVersion').GetInt32() -ne 1) {
        throw 'schemaVersion'
    }
    $findings = $Root.GetProperty('findings')
    if ($findings.GetArrayLength() -gt 64) { throw 'findings' }
    $inventoryIds = [HashSet[string]]::new()
    $serialIds = [HashSet[string]]::new()
    foreach ($item in $findings.EnumerateArray()) {
        if (@($item.EnumerateObject()).Count -ne 3) { throw 'fields' }
        $id = $item.GetProperty('inventoryNumber').GetString()
        $reason = $item.GetProperty('reason').GetString()
        $numbers = $item.GetProperty('serialNumbers')
        if (!(Test-InventoryId $id) -or !$inventoryIds.Add($id) -or ![string]::Equals($reason, 'duplicate') -or
            $numbers.GetArrayLength() -lt 2 -or $numbers.GetArrayLength() -gt 128) {
            throw 'finding'
        }
        $serials = foreach ($number in $numbers.EnumerateArray()) {
            $value = $number.GetString()
            if (!(Test-InventoryId $value) -or !$serialIds.Add($value) -or $serialIds.Count -gt 128) {
                throw 'serialNumbers'
            }
            $value
        }
        [pscustomobject]@{
            InventoryNumber = $id
            Reason = $reason
            SerialNumbers = [string[]]$serials
        }
    }
}

function Get-InventoryFinding {
    <#
    .SYNOPSIS
    Liest doppelte Inventarnummern. / Read duplicate inventory numbers.
    .DESCRIPTION
    Prüft zuerst den ganzen Bericht. Keine Ausgabe bedeutet keine Treffer.
    Checks the whole report first. No output means no matches.
    .PARAMETER Path
    Lokale JSON-Datei der Version 1. / Local version 1 JSON file.
    .PARAMETER InventoryNumber
    Optional nach einer Nummer filtern. / Optionally filter by one number.
    .EXAMPLE
    Get-InventoryFinding -Path ./examples/report.json -InventoryNumber INV-104
    .EXAMPLE
    @(Get-InventoryFinding -Path ./examples/empty.json).Count
    #>
    [CmdletBinding()]
    [OutputType([pscustomobject])]
    param(
        [Parameter(Mandatory)][string]$Path,
        [string]$InventoryNumber
    )
    $ErrorActionPreference = 'Stop'
    if ($PSBoundParameters.ContainsKey('InventoryNumber') -and !(Test-InventoryId $InventoryNumber)) {
        throw 'Prüfe die Inventarnummer. / Check the inventory number.'
    }
    try {
        $file = Get-Item -LiteralPath $Path -ErrorAction Stop
        if ($file -isnot [IO.FileInfo] -or $file.Extension -ne '.json' -or $file.Length -gt 65536) {
            throw 'path'
        }
        $stream = $file.OpenRead()
        try {
            $bytes = [byte[]]::new(65537)
            $length = $stream.ReadAtLeast($bytes, $bytes.Length, $false)
            if ($length -gt 65536) { throw 'size' }
        } finally { $stream.Dispose() }
    } catch {
        throw 'Wähle eine lesbare JSON-Datei bis 65536 Bytes. / Choose a readable JSON file up to 65536 bytes.'
    }
    try {
        $json = [Text.UTF8Encoding]::new($false, $true).GetString($bytes, 0, $length)
        if ($json.StartsWith([char]0xFEFF)) { $json = $json.Substring(1) }
        $options = [JsonDocumentOptions]@{ MaxDepth = 8 }
        $document = [JsonDocument]::Parse($json, $options)
        try {
            $rows = @(Read-InventoryReport $document.RootElement)
        } finally { $document.Dispose() }
    } catch {
        throw 'Prüfe den Bericht mit examples/report.json. / Check the report against examples/report.json.'
    }
    foreach ($row in $rows) {
        if (!$InventoryNumber -or $row.InventoryNumber -ceq $InventoryNumber) { $row }
    }
}

Export-ModuleMember -Function Get-InventoryFinding
