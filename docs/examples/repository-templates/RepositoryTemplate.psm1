#Requires -Version 7.2
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$Base = [IO.Path]::GetFullPath("$PSScriptRoot/../../..")
$Utf8 = [Text.UTF8Encoding]::new($false,$true)
$ProfileId = 'standard-eight-governance-presets'
$Agents = 'AGENTS.md','CLAUDE.md','GEMINI.md','.github/copilot-instructions.md','.github/agents/copilot-instructions.md'
$Sources = @{
    compiler = @{
        Prefix='SL'; Type='TokenKind'; Old='Pl0.Core'; Example='2+3'; Answer='5'
        Repo='TinyPl0'; Revision='57bef4054aac10c95b00480de3b30f3e8152ec3a'; Path='src/Pl0.Core/TokenKind.cs'
        Hash='313011769b1f6517d9ddd0d144a4222a9158850f33a5a71990357e61660b70bb'
        Digest='125891e7bc52671baba36d86b0f8807e125dc44941cc314df2e07980ce00e516'
        Lab='LabTokens'; LabDigest='836812585253ff8dbb5d510ff73a9d25ee549eb38cf0e682ee251bf08473e2b1'
        Test='System.Enum.GetName(TokenKind.Plus) == "Plus" && TokenKind.Plus != TokenKind.Number'
    }
    calculator = @{
        Prefix='SH'; Type='EvaluationResult'; Old='MicroCalc.Core.Formula'; Example='=A1+3'; Answer='13'
        Repo='TinyCalc'; Revision='702c328ef7d63078ca8f5ccb65fca5f54705d2b3'; Path='src/MicroCalc.Core/Formula/EvaluationResult.cs'
        Hash='b0c3d690cc06f447521831acb5bed93779fd7e8294f9e0bdfae2dd66a834d329'
        Digest='8b065298ab0102800cd9e5947fefc0b5c3eba33dc72e2019871c6071ec9bf642'
        Lab='LabResults'; LabDigest='57c47e79d0589183c9313dbc365bb6341bbc04369d80f9162cc59b64b0257e49'
        Test='EvaluationResult.Ok(7,true) is { Success:true, Value:7, IsFormula:true } && EvaluationResult.Failed("x",2) is { Success:false, ErrorPosition:2 }'
    }
    inventory = @{ Prefix='IL'; Digest='5c7da742c0635da181b91c2301c25e55fb2f4bdf7aad74a5c1b3d99cbc51e145' }
    terminal = @{ Prefix='TL'; Digest='778f98ed8d907eb292935f198d63a3a24757e248ebb412e6a0b7dea449df5217' }
}
$Starters = Get-Content -LiteralPath "$PSScriptRoot/starters.json" -Raw -Encoding utf8 | ConvertFrom-Json -AsHashtable
foreach ($kind in $Starters.Keys) {
    $Sources[$kind] = @{ Prefix=$Starters[$kind].prefix; Digest=$Starters[$kind].digest }
}
$LicenseHash = '2ecf86f5810129473ca5b336dec69decfe9ec0686ff6d0a3d995e30357b99591'

function Invoke-Tool($Root, [string[]]$Command, $Expected=0, [switch]$Exact) {
    $info = [Diagnostics.ProcessStartInfo]::new($Command[0])
    $info.WorkingDirectory = $Root
    $info.UseShellExecute = $false
    $info.RedirectStandardOutput = $info.RedirectStandardError = $true
    $info.StandardOutputEncoding = $info.StandardErrorEncoding = [Text.Encoding]::UTF8
    for ($i=1; $i -lt $Command.Length; $i++) { $info.ArgumentList.Add($Command[$i]) }
    $process = [Diagnostics.Process]::Start($info)
    try {
        $stdout = $process.StandardOutput.ReadToEndAsync()
        $stderr = $process.StandardError.ReadToEndAsync()
        $process.WaitForExit()
        $text = $stdout.GetAwaiter().GetResult()
        $err = $stderr.GetAwaiter().GetResult()
        if ($process.ExitCode -ne $Expected) {
            throw "Fehler / failure $($Command[0]) ($($process.ExitCode)): $text $err"
        }
        if ($Exact) { return $text }
        if ($Expected -eq 2 -and ($text -or $err -notlike '*Gib * / Enter *' -or $err.Contains("`e"))) {
            throw "Fehlertext / error text: $err"
        }
        return $text.Trim()
    } finally { $process.Dispose() }
}

function Assert-Hash($Text,$Hash) {
    if ([Convert]::ToHexString([Security.Cryptography.SHA256]::HashData($Utf8.GetBytes($Text))) -ne $Hash) {
        throw 'Falsche Prüfsumme / checksum mismatch'
    }
}
function Read-Text($File) {
    return [IO.File]::ReadAllText($File,$Utf8).Replace("`r`n","`n").Replace("`r","`n")
}
function Get-Digest($Files) {
    [string[]]$names = $Files.Keys
    [array]::Sort($names,[StringComparer]::Ordinal)
    $hash = [Security.Cryptography.IncrementalHash]::CreateHash('SHA256')
    try {
        foreach ($key in $names) {
            $hash.AppendData($Utf8.GetBytes("$key`0"))
            $hash.AppendData([Security.Cryptography.SHA256]::HashData($Utf8.GetBytes($Files[$key])))
        }
        return [Convert]::ToHexString($hash.GetHashAndReset()).ToLowerInvariant()
    } finally { $hash.Dispose() }
}
function Get-Settings($Config) {
    $c = Read-Text $Config | ConvertFrom-Json -AsHashtable -NoEnumerate
    $fields = 'kind','name','namespace','package','owner','remote','visibility','platform','profile'
    if ($c -isnot [Collections.IDictionary] -or $c.Count -ne $fields.Count) { throw 'Parameter / parameters' }
    $sorted = [ordered]@{}
    foreach ($key in ($fields | Sort-Object)) {
        if ($c.get_Keys() -cnotcontains $key -or $c[$key] -isnot [string]) { throw "Parameter / parameter: $key" }
        $sorted[$key]=$c[$key]
    }
    $name=$c.name
    $platform = if ($Starters.Keys -ccontains $c.kind) { $Starters[$c.kind].platform } else { 'net11.0' }
    if ($Sources.Keys -cnotcontains $c.kind -or $c.platform -cne $platform -or
        $c.profile -cne $ProfileId -or $c.visibility -cne 'private' -or
        $name -cnotmatch '\A[A-Z][A-Za-z0-9]{2,31}\z' -or
        $c.namespace -cnotmatch '\A[A-Z][A-Za-z0-9]{1,30}(\.[A-Z][A-Za-z0-9]{1,30}){1,2}\z' -or
        $c.namespace.Split('.')[-1] -cne $name -or $c.package -cne "$($c.namespace).Core" -or
        $c.owner -cnotmatch '\A[A-Za-z0-9](?:-?[A-Za-z0-9]){0,38}\z' -or
        $c.remote -cne "https://github.com/$($c.owner)/$name" -or
        ($c.Values -join ' ') -match 'tinypl0|tinycalc|microcalc|pl0|secret_test' -or
        $name -match '^(CON|PRN|AUX|NUL|PROGRAM|SYSTEM|TOKENKIND|EVALUATIONRESULT|COM[1-9]|LPT[1-9])$') {
        throw 'Ungültige Konfiguration / invalid configuration'
    }
    return $sorted
}

function Get-Payload($Config) {
    $c = Get-Settings $Config
    $source = $Sources[$c.kind]
    $name = $c.name
    $ns = $c.namespace
    $license = Read-Text "$PSScriptRoot/LICENSE"
    Assert-Hash $license $LicenseHash
    $version = if ($Starters.Keys -ccontains $c.kind) { '1.0.0' } else { '1.1.0' }
    $metadata = [ordered]@{parameters=$c; version=$version} | ConvertTo-Json -Depth 4
    $rate = if ($c.platform -ceq 'net11.0') { '125' } else { '80' }
    $schema = 'scripts/config/project-statistics.schema.json'
    $files = @{
        LICENSE=$license
        'global.json'='{"sdk":{"version":"11.0.101","rollForward":"disable","allowPrerelease":false}}'+"`n"
        'NuGet.Config'="<configuration><packageSources><clear/></packageSources></configuration>`n"
        '.gitignore'="bin/`nobj/`n.env`n"
        'template.json'=$metadata.Replace("`r`n","`n")+"`n"
        'App.csproj'=@"
<Project Sdk="Microsoft.NET.Sdk">
  <PropertyGroup>
    <TargetFramework>net11.0</TargetFramework>
    <OutputType>Exe</OutputType>
    <AssemblyName>$name</AssemblyName>
    <RootNamespace>$ns</RootNamespace>
    <PackageId>$($c.package)</PackageId>
    <IsPackable>false</IsPackable>
    <Nullable>enable</Nullable>
    <ImplicitUsings>enable</ImplicitUsings>
    <TreatWarningsAsErrors>true</TreatWarningsAsErrors>
  </PropertyGroup>
</Project>

"@
        '.github/workflows/test.yml'=Read-Text "$PSScriptRoot/workflow.txt"
        '.github/dependabot.yml'=@'
version: 2
updates:
  - package-ecosystem: github-actions
    directory: "/"
    schedule:
      interval: weekly
  - package-ecosystem: nuget
    directory: "/"
    schedule:
      interval: weekly

'@
        'docs/project-statistics.md'="# $name`n`n## Gesamtstatistik / Overall Statistics`n`n<!-- project-statistics-v2:begin -->`n<!-- project-statistics-v2:end -->`n"
        'docs/security/README.md'=Read-Text "$PSScriptRoot/security.md"
        'constitution.md'="# $name`n`nC# / .NET 11 · $ns`n`n"+(Read-Text "$PSScriptRoot/security.md")
        $schema=Read-Text "$Base/$schema"
        'docs/project-statistics.config.json'=(Read-Text "$Base/scripts/templates/project-statistics.config.json.tmpl").Replace('__REPOSITORY_NAME__',$name).Replace('__THORSTEN_LINES_PER_DAY__',$rate)
    }
    $agent = Read-Text "$PSScriptRoot/agent.md"
    if ($Starters.Keys -ccontains $c.kind) {
        $spec = $Starters[$c.kind]
        $files['.gitattributes'] = "* text=auto eol=lf`n"
        $security = Read-Text "$PSScriptRoot/security-labs.md"
        $files['docs/security/README.md'] = $security
        $files['constitution.md'] = "# $name`n`n$($c.platform) · $ns`n`n$security"
        $registry = switch ($c.kind) {
            sandbox { 'go' }
            handoff { 'dotnet' }
            default { 'pwsh' }
        }
        $files['gsdb.json'] = Read-Text "$PSScriptRoot/gsdb-$registry.json"
        if ($registry -eq 'pwsh') { $files['constitution.md'] += "`n" + (Read-Text "$PSScriptRoot/pwsh-controls.md") }
        $workflow = '.github/workflows/test.yml'
        $agent = $agent.Replace('dotnet run -c Release -- --test',$spec.test)
        if ($c.kind -cne 'handoff') {
            foreach ($key in 'App.csproj','global.json','NuGet.Config') { $files.Remove($key) }
            $dependabot = '.github/dependabot.yml'
            $files[$dependabot] = ($files[$dependabot] -split '  - package-ecosystem: nuget')[0]
            $files[$workflow] = ($files[$workflow] -split '      - uses: actions/setup-dotnet')[0]
            if ($c.kind -ceq 'preset') { $files[$workflow] += Read-Text "$PSScriptRoot/setup-spec-kit.txt" }
            $files[$workflow] += "      - run: $($spec.test)`n"
        } else {
            $files[$workflow] = $files[$workflow].Replace('--test','--self-test')
        }
        foreach ($path in $spec.files) {
            if ($files.ContainsKey($path) -or $path -cnotmatch '\A[a-zA-Z0-9_-][a-zA-Z0-9._-]*(/[a-zA-Z0-9_-][a-zA-Z0-9._-]*)*\z') {
                throw "Pfad / path: $path"
            }
            $text = Read-Text "$PSScriptRoot/apps/$($c.kind)/$path"
            $files[$path] = $text.Replace($spec.name,$name).Replace('__NAME__',$name).Replace('](../../learning/','](learning/')
        }
    } elseif ($source.ContainsKey('Type')) {
        $code = Read-Text "$PSScriptRoot/$($source.Type).cs.txt"
        Assert-Hash $code $source.Hash
        $files['Module.cs']=$code.Replace("namespace $($source.Old);","namespace $ns;")
        $files['Program.cs']=(Read-Text "$PSScriptRoot/$($c.kind).txt").Replace('__NS__',$ns)
        $guide = (Read-Text "$PSScriptRoot/guide.md").Replace('__NAME__',$name).Replace('__INPUT__',$source.Example).Replace('__ANSWER__',$source.Answer)
        foreach ($lang in 'de','en') {
            $rule = (Read-Text "$PSScriptRoot/$($c.kind).$lang.txt").Trim()
            $guide = $guide.Replace("__RULE_$($lang.ToUpperInvariant())__",$rule)
        }
        $files['README.md'] = $guide
    } else {
        $app = "$PSScriptRoot/apps/$($c.kind)"
        $files['Program.cs']=(Read-Text "$app/Program.cs.txt").Replace('__NS__',$ns).Replace('__NAME__',$name)
        $files['README.md']=(Read-Text "$app/README.md").Replace('__NAME__',$name).Replace('](../../learning/','](learning/')
        $workflow = '.github/workflows/test.yml'
        $files[$workflow]=$files[$workflow].Replace('--test','--self-test')
        $assets = @('examples/report.json','examples/report.schema.json','tests/check.py')
        if ($c.kind -ceq 'inventory') {
            $assets += 'examples/devices.json'
            $files['.gitignore'] += "/report.json`n"
        }
        foreach ($relative in $assets) { $files[$relative]=Read-Text "$app/$relative" }
    }
    foreach ($index in 1..5) {
        $id = "$($source.Prefix)-0$index"
        $lesson = Read-Text "$PSScriptRoot/learning/$id/README.md"
        $files["learning/$id/README.md"]=$lesson.Replace('__NAME__',$name)
    }
    foreach ($file in 'App.csproj' ,'.github/dependabot.yml') { if ($files.ContainsKey($file)) { $files[$file]=$files[$file].Replace("`r`n","`n") } }
    foreach ($file in $Agents) { $files[$file]="# $name`n`n"+$agent }
    $tasks = @(
        @('RL-SE-Checklist-Selbstpruefung','Prüfe die Checklisten CL_01 bis CL_12 und belege jede Entscheidung.','Check CL_01 through CL_12 and document each decision.'),
        @('Secure-Development-Hardening','Teste Längen- und Zahlengrenzen sowie fehlerhafte Eingaben.','Test length and number limits as well as invalid input.'),
        @('GSDB-Spec-Kit-Intensivpruefung','Prüfe Preset-Versionen, Vorlagenauflösung und Agentenregeln.','Verify preset versions, template resolution and agent rules.')
    )
    $i=0
    foreach ($task in $tasks) {
        $i++
        $files["Lastenheft_$($task[0]).md"]="# $ns-00$i · $($task[0])`n`nOffen. $($task[1])`n`nOpen. $($task[2])`n"
    }
    return $files
}
# ---

function New-Scratch {
    $path = Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString('N'))
    return (New-Item -ItemType Directory -Path $path -ErrorAction Stop).FullName
}
function Remove-Scratch($Path) {
    # Git objects can be read-only on Windows. Only remove our own temporary directories.
    if ([IO.Path]::GetFileName($Path) -cnotmatch '^[a-f0-9]{32}$' -or
        [IO.Path]::GetDirectoryName($Path) -ne [IO.Path]::TrimEndingDirectorySeparator([IO.Path]::GetFullPath([IO.Path]::GetTempPath()))) {
        throw 'Fremder Ordner / unexpected directory'
    }
    Remove-Item -LiteralPath $Path -Recurse -Force -ErrorAction Stop
}
function Write-Payload($Files,$Target) {
    $null = New-Item -ItemType Directory -Path $Target -ErrorAction Stop
    foreach ($key in $Files.Keys) {
        $path = Join-Path $Target $key
        $null = [IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName($path))
        $stream = [IO.File]::Open($path,[IO.FileMode]::CreateNew)
        try {
            $bytes = $Utf8.GetBytes($Files[$key])
            $stream.Write($bytes,0,$bytes.Length)
        } finally { $stream.Dispose() }
    }
}
function Assert-Payload($Target,$Files) {
    $all = [IO.Directory]::GetFiles($Target,'*',[IO.SearchOption]::AllDirectories)
    if ($all.Length -ne $Files.Count) { throw 'Dateiliste / file list' }
    foreach ($path in $all) {
        $key = [IO.Path]::GetRelativePath($Target,$path).Replace('\','/')
        if ($Files.Keys -cnotcontains $key -or
            -not [string]::Equals($Utf8.GetString([IO.File]::ReadAllBytes($path)),$Files[$key],[StringComparison]::Ordinal)) {
            throw "Abweichung / drift: $key"
        }
    }
}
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
.EXAMPLE
./New-RepositoryTemplate.ps1 -Config ./compiler.json -Parent .. -Write -WhatIf
#>
function New-RepositoryTemplate {
[CmdletBinding(SupportsShouldProcess)]
param(
    [Parameter(Mandatory)][string]$Config,
    [Parameter(Mandatory)][string]$Parent,
    [switch]$Write,
    [switch]$Governance
)
    $path = (Resolve-Path -LiteralPath $Config).ProviderPath
    $folder = (Get-Item -LiteralPath $Parent -Force).FullName
    if (-not [IO.Directory]::Exists($folder)) { throw 'Zielordner / parent' }
    $files = Get-Payload $path
    $settings = ($files['template.json'] | ConvertFrom-Json).parameters
    $target = Join-Path $folder $settings.name
    $digest = Get-Digest $files
    if ($Write -and $PSCmdlet.ShouldProcess($target,'Erzeugen / Create')) {
        Write-Payload $files $target
        if ($Governance) { Initialize-TemplateGovernance -Target $target -Confirm:$false }
    }
    [pscustomobject]@{Target=$target; SHA256=$digest}
}

<#
.SYNOPSIS
Acht lokale Presets einrichten. / Install eight local presets.
.DESCRIPTION
DE: -WhatIf zeigt den geplanten Lauf ohne Änderungen. Fehler beenden den Lauf.
EN: -WhatIf previews the run without changes. Errors stop execution.
.PARAMETER Target
Frisch erzeugtes Startprojekt / Newly generated starter
.EXAMPLE
./Initialize-TemplateGovernance.ps1 -Target ../StackLab -WhatIf
#>
function Initialize-TemplateGovernance {
[CmdletBinding(SupportsShouldProcess)]
param(
    [Parameter(Mandatory)][string]$Target
)
    $root = (Get-Item -LiteralPath $Target -Force).FullName
    $meta = Read-Text "$root/template.json" | ConvertFrom-Json
    if ($meta.parameters.profile -cne $ProfileId -or $meta.version -cnotin @('1.0.0','1.0.1','1.1.0')) { throw $ProfileId }
    foreach ($dir in '.specify','docs/secure-development') {
        if (Test-Path -LiteralPath "$root/$dir") { throw "Bereits vorhanden / exists: $dir" }
    }
    if ((Get-Item -LiteralPath "$root/docs" -Force).Attributes -band [IO.FileAttributes]::ReparsePoint) {
        throw 'Verknüpfung / link'
    }
    $catalog = Read-Text "$Base/scripts/config/spec-kit-preset-profiles.json" | ConvertFrom-Json
    $matrix = 'scripts/config/spec-kit-governance-presets.json'
    if ($catalog.profiles.$ProfileId.presetConfig -cne $matrix) { throw $ProfileId }
    $presets = (Read-Text "$Base/$matrix" | ConvertFrom-Json).presets
    if ($presets.Count -ne 8) { throw $ProfileId }
    if (-not $PSCmdlet.ShouldProcess($root,'Presets installieren / install presets')) { return }
    $scratch = New-Scratch
    try {
        $null = Invoke-Tool $Base @('git','archive','--format=zip',"--output=$scratch/base.zip",'HEAD',
            'docs/secure-development','.specify/templates','.specify/presets')
        [IO.Compression.ZipFile]::ExtractToDirectory("$scratch/base.zip","$scratch/source")
        foreach ($dir in 'docs/secure-development','.specify/templates') {
            $null = [IO.Directory]::CreateDirectory([IO.Path]::GetDirectoryName("$root/$dir"))
            [IO.Directory]::Move("$scratch/source/$dir","$root/$dir")
        }
        foreach ($p in $presets) {
            if ($p.id -cnotmatch '\A[a-z0-9-]+-governance\z') { throw $ProfileId }
            $folder = "$scratch/source/.specify/presets/$($p.id)"
            if ([IO.Directory]::Exists("$folder/.composed")) { [IO.Directory]::Delete("$folder/.composed",$true) }
            $null = Invoke-Tool $root @('specify','preset','add','--dev',$folder,'--priority',$p.priority)
        }
        $registry = (Read-Text "$root/.specify/presets/.registry" | ConvertFrom-Json -AsHashtable).presets
        if ($registry.Count -ne $presets.Count) { throw $ProfileId }
        foreach ($p in $presets) {
            $entry = $registry[$p.id]
            if ($registry.Keys -cnotcontains $p.id -or $entry.enabled -ne $true -or
                $entry.version.TrimStart('v') -cne $p.version.TrimStart('v') -or $entry.priority -ne $p.priority) {
                throw "Preset: $($p.id)"
            }
        }
        $resolution = Invoke-Tool $root @('specify','preset','resolve','dependency-audit-template')
        if ($resolution -notmatch 'security-governance') { throw $resolution }
    } finally { Remove-Scratch $scratch }
}
# ---

function Test-InstanceGovernance($Root) {
    $null = Invoke-Tool $Root @('git','init','-q','-b','main')
    Initialize-TemplateGovernance -Target $Root -Confirm:$false
    if (Invoke-Tool $Root @('git','remote')) { throw 'Remote' }
    $gsdb = @('pwsh','-NoProfile','-File',"$Base/scripts/check-gsdb-self-assessment.ps1",
        '-Repo',$Root,'-PresetProfile',$ProfileId,'-CheckOnly','-FailOnOpen')
    if (Test-Path -LiteralPath "$Root/gsdb.json") {
        $gsdb += @('-Registry',"$Root/gsdb.json",'-HomeDir',$Root)
    }
    $null = Invoke-Tool $Root $gsdb
    $registry = "$Root/.specify/presets/.registry"
    [IO.File]::Move($registry,"$Root/backup")
    try { $null = Invoke-Tool $Root $gsdb 1 }
    finally { [IO.File]::Move("$Root/backup",$registry) }
    $null = Invoke-Tool $Root $gsdb
    if (Get-Command gitleaks -ErrorAction SilentlyContinue) {
        $null = Invoke-Tool $Root @('gitleaks','dir','--redact','--no-banner','.')
    }
    $commit = @('git','-c','user.name=Template Test','-c','user.email=test@example.invalid','commit','--no-gpg-sign','-qm')
    $null = Invoke-Tool $Root @('git','add','.')
    $null = Invoke-Tool $Root ($commit+'Initialize test instance')
    $stats = @('pwsh','-NoProfile','-File',"$Base/scripts/render-project-statistics.ps1",'-Repo',$Root,'-Json')
    $null = Invoke-Tool $Root ($stats+'-WhatIf')
    $null = Invoke-Tool $Root $stats
    $null = Invoke-Tool $Root @('git','add','docs/project-statistics.md')
    $null = Invoke-Tool $Root ($commit+'Render statistics')
    if ((Invoke-Tool $Root ($stats+'-CheckOnly') | ConvertFrom-Json).status -cne 'CURRENT' -or
        (Invoke-Tool $Root @('git','status','--porcelain'))) { throw 'Statistik / statistics' }
}

function Test-Build($Root,$Project,$TestArgument='--test') {
    if ((Invoke-Tool $Root @('dotnet','--version')) -cne '11.0.101') { throw 'SDK 11.0.101' }
    $null = Invoke-Tool $Root @('dotnet','run','--disable-build-servers','--project',$Project,'-c','Release','--',$TestArgument)
}

function Get-ReportSamples($Root,$App) {
    $null = Invoke-Tool $Root ($App+@('examples/devices.json','report.json'))
    $duplicate = [IO.File]::ReadAllBytes("$Root/report.json")
    $report = $Utf8.GetString($duplicate) | ConvertFrom-Json
    if ($report.schemaVersion -ne 1 -or $report.findings.Count -ne 1 -or
        $report.findings[0].inventoryNumber -cne 'INV-104' -or
        $report.findings[0].reason -cne 'duplicate' -or
        ($report.findings[0].serialNumbers -join ',') -cne 'SN-1001,SN-1002') {
        throw 'Doppelte Nummer / duplicate ID'
    }
    [IO.File]::WriteAllText("$Root/empty.json",'{"devices":[]}', $Utf8)
    $null = Invoke-Tool $Root ($App+@('empty.json','report.json'))
    return @{ Duplicate=$duplicate; Empty=[IO.File]::ReadAllBytes("$Root/report.json") }
}

function Test-ReportImport($Root,$App,$Reports) {
    $sample = Invoke-Tool $Root ($App+@('--text','examples/report.json'))
    if ($sample -cnotmatch 'INV-104\s+SN-1001, SN-1002') { throw 'Beispiel / example' }
    # With -Confirm a user can decline the export and test the reader alone.
    if ($null -eq $Reports) {
        Write-Warning 'Kein Export, Austausch ungeprüft / No export, exchange unverified'
        return
    }
    foreach ($case in 'Duplicate','Empty') {
        [IO.File]::WriteAllBytes("$Root/import.json",$Reports[$case])
        $actual = Invoke-Tool $Root ($App+@('--text','import.json'))
        $expected = if ($case -eq 'Duplicate') { $sample } else { 'Treffer / Matches: 0' }
        if ($actual -cne $expected) { throw "JSON-Austausch / JSON exchange: $case" }
    }
}

<#
.SYNOPSIS
Acht Vorlagen und JSON-Austausch in temporären Ordnern prüfen.
Verify eight starters and JSON exchange in temporary directories.
.DESCRIPTION
DE: -WhatIf zeigt den geplanten Lauf ohne Änderungen. Fehler beenden den Lauf.
EN: -WhatIf previews the run without changes. Errors stop execution.
.PARAMETER Full
Zusätzlich Presets, GSDB, Git und Statistik prüfen / Include presets, GSDB, Git and statistics
.EXAMPLE
./Test-RepositoryTemplate.ps1 -Full
#>
function Test-RepositoryTemplate {
[CmdletBinding(SupportsShouldProcess)]
param(
    [switch]$Full
)
    $exports = @{}
    foreach ($kind in 'compiler','calculator','inventory','terminal','command','preset','sandbox','handoff') {
        $config = "$PSScriptRoot/$kind.json"
        $source = $Sources[$kind]
        $files = Get-Payload $config
        $digest = Get-Digest $files
        if ($digest -cne $source.Digest) { throw "SHA-256: $kind $digest" }
        if (-not $PSCmdlet.ShouldProcess($kind,'Instanzen prüfen / check instances')) { continue }
        foreach ($attempt in 1,2) {
            $work = New-Scratch
            try {
                $result = New-RepositoryTemplate -Config $config -Parent $work -Write -Confirm:$false
                $root = $result.Target
                Assert-Payload $root $files
                if ($Full -and $attempt -eq 1) { Test-InstanceGovernance $root }
                if ($Starters.Keys -ccontains $kind) {
                    $null = Invoke-Tool $root ($Starters[$kind].test.Split(' '))
                    "$kind $attempt $digest"
                    continue
                }
                $testFlag = if ($source.ContainsKey('Type')) { '--test' } else { '--self-test' }
                Test-Build -Root $root -Project 'App.csproj' -TestArgument $testFlag
                $name = [IO.Path]::GetFileName($root)
                $app = @('dotnet',"$root/bin/Release/net11.0/$name.dll")
                if ($kind -ceq 'inventory') {
                    $exports[$attempt] = Get-ReportSamples $root $app
                } elseif ($kind -ceq 'terminal') {
                    Test-ReportImport $root $app $exports[$attempt]
                } else {
                    if ((Invoke-Tool $root ($app+$source.Example)) -cne $source.Answer) { throw $kind }
                    $null = Invoke-Tool $root $app 2
                    $null = Invoke-Tool $root ($app+'?') 2
                    $null = Invoke-Tool $root ($app+('x'*65)) 2
                    $null = Invoke-Tool $root ($app+@('1','2')) 2
                }
                "$kind $attempt $digest"
            } finally { Remove-Scratch $work }
        }
    }
}

function Get-LabFiles($Name,$Source,$Code,$License) {
    if ($Name -cnotmatch '\ALab[A-Z][A-Za-z0-9]{0,28}\z') { throw 'name' }
    $old = "namespace $($Source.Old);"
    if ([regex]::Matches($Code,[regex]::Escape($old)).Count -ne 1) { throw 'namespace' }
    return @{
        LICENSE=$License
        'Module.cs'=$Code.Replace($old,"namespace $Name;")
        'Program.cs'="using $Name;`nreturn ($($Source.Test)) ? 0 : 1;`n"
        'Lab.csproj'='<Project Sdk="Microsoft.NET.Sdk"><PropertyGroup><TargetFramework>net11.0</TargetFramework><OutputType>Exe</OutputType><AssemblyName>'+ $Name +'</AssemblyName><PackageId>'+ $Name +'</PackageId><IsPackable>false</IsPackable><Nullable>enable</Nullable></PropertyGroup></Project>'
        'NuGet.Config'='<configuration><packageSources><clear/></packageSources></configuration>'
    }
}
function Assert-Lab($Files,$Expected) {
    if ($Files.Count -ne 5) { throw 'files' }
    foreach ($file in 'LICENSE','Module.cs','Program.cs','Lab.csproj','NuGet.Config') {
        if ($Files.Keys -cnotcontains $file) { throw 'files' }
        if ($Files[$file] -match 'TinyPl0|Pl0\.|TinyCalc|MicroCalc|SECRET_TEST|/Users/|https://github\.com') { throw 'identity' }
    }
    if ((Get-Digest $Files) -cne $Expected) { throw 'drift' }
}
function Assert-Rejection($Reason,[scriptblock]$Action) {
    try { $null = & $Action }
    catch {
        if ($_.Exception.Message -ceq $Reason) { return }
        throw
    }
    throw "Ablehnung erwartet / rejection expected: $Reason"
}

<#
.SYNOPSIS
Vorversuch mit festgelegten Git-Ständen wiederholen. / Repeat the lab at pinned Git revisions.
.DESCRIPTION
DE: -WhatIf zeigt den geplanten Lauf ohne Änderungen. Fehler beenden den Lauf.
EN: -WhatIf previews the run without changes. Errors stop execution.
.PARAMETER SourceParent
Ordner mit separaten TinyPl0- und TinyCalc-Klonen / Parent of separate TinyPl0 and TinyCalc clones
.EXAMPLE
./Test-TemplateLab.ps1 -SourceParent ../../../..
#>
function Test-TemplateLab {
[CmdletBinding(SupportsShouldProcess)]
param(
    [string]$SourceParent
)
    if (-not $SourceParent) { $SourceParent = Split-Path -Parent $Base }
    foreach ($s in $Sources.Values) {
        if (-not $s.ContainsKey('Lab')) { continue }
        $repo = (Resolve-Path -LiteralPath (Join-Path $SourceParent $s.Repo)).ProviderPath
        $license = Invoke-Tool $repo @('git','show',"$($s.Revision):LICENSE") -Exact
        $code = Invoke-Tool $repo @('git','show',"$($s.Revision):$($s.Path)") -Exact
        Assert-Hash $license $LicenseHash
        Assert-Hash $code $s.Hash
        $files = Get-LabFiles $s.Lab $s $code $license
        Assert-Lab $files $s.LabDigest
        foreach ($bad in '','../LabX') { Assert-Rejection name { Get-LabFiles $bad $s $code $license } }
        $changed = $files.Clone()
        $changed.Remove('LICENSE')
        Assert-Rejection files { Assert-Lab $changed $s.LabDigest }
        Assert-Rejection files { Assert-Lab ($files+@{extra=''}) $s.LabDigest }
        foreach ($marker in 'SECRET_TEST',$s.Old) {
            $changed = $files.Clone()
            $changed['Module.cs']=$marker
            Assert-Rejection identity { Assert-Lab $changed $s.LabDigest }
        }
        $changed = $files.Clone()
        $changed['Program.cs']=''
        Assert-Rejection drift { Assert-Lab $changed $s.LabDigest }
        if (-not $PSCmdlet.ShouldProcess($s.Lab,'Laborlauf / lab run')) { continue }
        foreach ($attempt in 1,2) {
            $work=New-Scratch
            try {
                $root=Join-Path $work $s.Lab
                Write-Payload $files $root
                Assert-Payload $root $files
                Test-Build $root 'Lab.csproj'
                "$($s.Lab) $attempt $($s.LabDigest)"
            } finally { Remove-Scratch $work }
        }
    }
}
Export-ModuleMember -Function New-RepositoryTemplate,Initialize-TemplateGovernance,Test-RepositoryTemplate,Test-TemplateLab
