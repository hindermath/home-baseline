#Requires -Version 7.4
#Requires -Modules @{ModuleName='Pester';ModuleVersion='5.5.0'}
Set-StrictMode -Version Latest

Describe 'Inventarbericht / Inventory report' {
    BeforeAll {
        $script:module = Import-Module "$PSScriptRoot/Inventory.psd1" -Scope Local -PassThru
        $script:sample = "$PSScriptRoot/examples/report.json"
    }
    AfterAll { Remove-Module -ModuleInfo $module }

    It 'liefert einen Befund / returns one finding' {
        $finding = Get-InventoryFinding -Path $sample -InventoryNumber INV-104
        $finding.InventoryNumber | Should -BeExactly 'INV-104'
        $finding.Reason | Should -BeExactly 'duplicate'
        $finding.SerialNumbers | Should -BeExactly @('SN-1001','SN-1002')
    }
    It 'bietet Hilfe / provides help' {
        (Get-Help Get-InventoryFinding -Examples).examples | Should -Not -BeNullOrEmpty
    }
    It 'ohne Treffer / no results' {
        @(Get-InventoryFinding -Path $sample -InventoryNumber INV-999).Count | Should -Be 0
        @(Get-InventoryFinding -Path "$PSScriptRoot/examples/empty.json").Count | Should -Be 0
    }
    It 'weist Fehler zurück / rejects invalid data' {
        { Get-InventoryFinding -Path $sample -InventoryNumber 'inv-104' } | Should -Throw
        { Get-InventoryFinding -Path "$PSScriptRoot/examples/invalid.json" } | Should -Throw
        { Get-InventoryFinding -Path "$PSScriptRoot/examples/missing.json" } | Should -Throw
    }
    It 'prüft die Struktur / validates structure <Case>' -ForEach @(
        @{Case='version'; Data='{"schemaVersion":2,"findings":[]}'}
        @{Case='extra'; Data='{"schemaVersion":1,"findings":[],"other":0}'}
        @{Case='duplicate'; Data='{"schemaVersion":1,"schemaVersion":1,"findings":[]}'}
        @{Case='type'; Data='{"schemaVersion":"1","findings":[]}'}
        @{Case='case'; Data='{"SchemaVersion":1,"findings":[]}'}
        @{Case='null'; Data='{"schemaVersion":1,"findings":[null]}'}
        @{Case='size'; Data='{"schemaVersion":1,"findings":[]}' + (' ' * 65536)}
    ) {
        $path = Join-Path $TestDrive 'wrong.json'
        Set-Content -LiteralPath $path -Value $Data
        { Get-InventoryFinding -Path $path } | Should -Throw
    }
    It 'prüft auch ausgeblendete Befunde / checks even filtered findings' {
        $path = Join-Path $TestDrive 'reused.json'
        $json = Get-Content -LiteralPath $sample -Raw | ConvertFrom-Json
        $json.findings += @{ inventoryNumber='INV-105'; reason='duplicate'; serialNumbers=@('SN-1001','SN-1003') }
        $json | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath $path
        { Get-InventoryFinding -Path $path -InventoryNumber INV-104 } | Should -Throw
    }
}
