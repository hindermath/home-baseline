#Requires -Version 7.2
BeforeAll {
    Set-StrictMode -Version Latest
    $ErrorActionPreference = 'Stop'
    Import-Module "$PSScriptRoot/RepositoryTemplate.psm1" -Force
}

Describe 'Startprojekte / starter projects' -ForEach @(
    @{Kind='compiler'; Project='StackLab'; Digest='125891e7bc52671baba36d86b0f8807e125dc44941cc314df2e07980ce00e516'}
    @{Kind='calculator'; Project='SheetLab'; Digest='8b065298ab0102800cd9e5947fefc0b5c3eba33dc72e2019871c6071ec9bf642'}
    @{Kind='inventory'; Project='InventoryLab'; Digest='5c7da742c0635da181b91c2301c25e55fb2f4bdf7aad74a5c1b3d99cbc51e145'}
    @{Kind='terminal'; Project='TerminalLab'; Digest='778f98ed8d907eb292935f198d63a3a24757e248ebb412e6a0b7dea449df5217'}
    @{Kind='command'; Project='CommandLab'; Digest='ed1dc1d27c232a0eb61f98a13145cfa4de1fefad192a58f536883f56b82af81f'}
    @{Kind='preset'; Project='PresetLab'; Digest='7794f40db0795b00a0d9dde0e9ced539d14d7141ee522a42bb081dbc4f5f6167'}
    @{Kind='sandbox'; Project='SandboxLab'; Digest='33c30db495cee1455199b5f3695bf7ed97ff203952707fa87323b7238eec364a'}
    @{Kind='handoff'; Project='HandoffLab'; Digest='3c0e13b79369e52715201c43814867cb9cc793160fdb19d532e58141f8549e8a'}
) {
    BeforeEach {
        $config = "$PSScriptRoot/$Kind.json"
        $parent = (New-Item -ItemType Directory -Path (Join-Path $TestDrive ([guid]::NewGuid().ToString()))).FullName
    }

    It '<Kind> Vorschau / preview' {
        (New-RepositoryTemplate $config $parent).SHA256 | Should -BeExactly $Digest
        $null = New-RepositoryTemplate $config $parent -Write -Governance -WhatIf
        Join-Path $parent $Project | Should -Not -Exist
    }

    It '<Kind> kein Überschreiben / never overwrite' {
        $target = (New-RepositoryTemplate $config $parent -Write).Target
        Initialize-TemplateGovernance -Target $target -WhatIf
        "$target/.specify" | Should -Not -Exist
        { New-RepositoryTemplate $config $parent -Write } | Should -Throw
        $module = Get-Module RepositoryTemplate
        $files = & $module { param($Path) Get-Payload $Path } $config
        @(Get-ChildItem "$target/learning" -Directory).Count | Should -Be 5
        $version = if ($Kind -in 'command','preset','handoff','sandbox') { '1.0.0' } else { '1.1.0' }
        (Get-Content "$target/template.json" -Raw | ConvertFrom-Json).version | Should -BeExactly $version
        (Test-Path "$target/Module.cs") | Should -Be ($Kind -in 'compiler','calculator')
        foreach ($file in 'LICENSE','.github/dependabot.yml','.github/workflows/test.yml','AGENTS.md') {
            $path = Join-Path $target $file
            [IO.File]::Move($path,"$parent/saved")
            { & $module { param($T,$F) Assert-Payload $T $F } $target $files } | Should -Throw
            [IO.File]::Move("$parent/saved",$path)
        }
        foreach ($bad in 'SECRET_TEST','Pl0.Core','MicroCalc.Core.Formula') {
            [IO.File]::WriteAllText("$target/README.md",$bad)
            { & $module { param($T,$F) Assert-Payload $T $F } $target $files } | Should -Throw
        }
        [IO.File]::WriteAllText("$target/README.md",$files['README.md'])
        [IO.File]::WriteAllText("$target/extra",'x')
        { & $module { param($T,$F) Assert-Payload $T $F } $target $files } | Should -Throw
    }

    It '<Kind> ungültige Parameter / invalid parameters' {
        $original = Get-Content -LiteralPath $config -Raw | ConvertFrom-Json -AsHashtable
        $path = "$parent/invalid.json"
        foreach ($key in $original.Keys) {
            foreach ($value in $null,'../escape',42) {
                $c = @{} + $original
                if ($null -eq $value) { $c.Remove($key) } else { $c[$key]=$value }
                $c | ConvertTo-Json | Set-Content -LiteralPath $path
                { New-RepositoryTemplate $path $parent -Write } | Should -Throw
            }
        }
        foreach ($bad in 'CON','NUL','Program','System','LPT1','TinyCalc','MicroCalc','TinyPl0') {
            $c = @{} + $original
            $c.name=$bad
            $c.namespace="School.$bad"
            $c.package="School.$bad.Core"
            $c.remote="https://github.com/example/$bad"
            $c | ConvertTo-Json | Set-Content -LiteralPath $path
            { New-RepositoryTemplate $path $parent -Write } | Should -Throw
        }
        @(Get-ChildItem -LiteralPath $parent -Directory).Count | Should -Be 0
    }

    It '<Kind> Python und PowerShell bytegleich / identical files' {
        $py = (New-Item -ItemType Directory -Path "$parent/Python output").FullName
        $python = if ($IsWindows) { 'python' } else { 'python3' }
        foreach ($case in 'default','renamed') {
            if ($case -eq 'renamed') {
                $c = Get-Content -LiteralPath $config -Raw | ConvertFrom-Json -AsHashtable
                $c.name='LabNext'
                $c.namespace='Learning.LabNext'
                $c.package='Learning.LabNext.Core'
                $c.owner='school-team'
                $c.remote='https://github.com/school-team/LabNext'
                $config="$parent/changed.json"
                $c | ConvertTo-Json | Set-Content -LiteralPath $config -Encoding utf8NoBOM
            }
            $result = New-RepositoryTemplate $config $parent -Write
            $reference = & $python -B "$PSScriptRoot/create.py" $config $py --write
            $LASTEXITCODE | Should -Be 0
            $reference | Should -Match "$($result.SHA256)$"
            $other = Join-Path $py (Split-Path $result.Target -Leaf)
            $expected = @(Get-ChildItem -LiteralPath $other -Force -File -Recurse)
            @(Get-ChildItem -LiteralPath $result.Target -Force -File -Recurse).Count | Should -Be $expected.Count
            foreach ($item in $expected) {
                $relative = [IO.Path]::GetRelativePath($other,$item.FullName)
                $actual = Join-Path $result.Target $relative
                (Get-FileHash -LiteralPath $actual).Hash | Should -BeExactly (Get-FileHash -LiteralPath $item.FullName).Hash
            }
        }
    }
}

Describe 'Temporäre Ordner / temporary folders' {
    It 'Entfernt schreibgeschützte Git-Objekte / removes read-only Git objects' {
        $module = Get-Module RepositoryTemplate
        $work = & $module { New-Scratch }
        $file = New-Item -ItemType File -Path "$work/.git/objects/00/object" -Force
        $file.IsReadOnly = $true
        & $module { param($Path) Remove-Scratch $Path } $work
        $work | Should -Not -Exist
        { & $module { param($Path) Remove-Scratch $Path } "$TestDrive/unrelated" } | Should -Throw
    }
}
