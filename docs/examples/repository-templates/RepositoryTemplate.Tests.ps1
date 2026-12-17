#Requires -Version 7.2
BeforeAll {
    Set-StrictMode -Version Latest
    $ErrorActionPreference = 'Stop'
    Import-Module "$PSScriptRoot/RepositoryTemplate.psm1" -Force
}

Describe 'Startprojekte / starter projects' -ForEach @(
    @{Kind='compiler'; Project='StackLab'; Digest='a71bdb41d7ae2fcb3a53fec46a23d9b45db9010c6caaf28284681e7370f7822c'}
    @{Kind='calculator'; Project='SheetLab'; Digest='f4ef963f17dece96f2e515fc19bfbac45277c17e326ef8cbb9469e5c3b534dcf'}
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
        foreach ($file in 'LICENSE','.github/dependabot.yml','.github/workflows/test.yml','AGENTS.md') {
            $path = Join-Path $target $file
            [IO.File]::Move($path,"$parent/saved")
            { & $module { param($T,$F) Assert-Payload $T $F } $target $files } | Should -Throw
            [IO.File]::Move("$parent/saved",$path)
        }
        foreach ($bad in 'SECRET_TEST','Pl0.Core','MicroCalc.Core.Formula') {
            [IO.File]::WriteAllText("$target/Module.cs",$bad)
            { & $module { param($T,$F) Assert-Payload $T $F } $target $files } | Should -Throw
        }
        [IO.File]::WriteAllText("$target/Module.cs",$files['Module.cs'])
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
