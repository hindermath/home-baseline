<#
.SYNOPSIS
Prueft veroeffentlichte Preset-Pakete in temporaeren Projekten.
Tests published preset packages in temporary projects.
.DESCRIPTION
Laedt ausschliesslich die hashgebundenen GitHub-Archive der Quellenliste,
prueft Tag/Commit-Bindung, Profile 8 bis 16 und die Assurance-Vertraege. Bestehende Installationen
werden weder gelesen noch veraendert. Temporaere Projekte werden entfernt.
Downloads only hash-bound GitHub archives, verifies tag/commit bindings, tests profiles 8 through 16 and
assurance contracts, and removes temporary projects without touching installations.
.EXAMPLE
pwsh -NoProfile -File scripts/tests/test-preset-sources.ps1
.PARAMETER GovernanceReviewOnly
DE: Nur den lokalen Jahresreview-Vertrag mit Negativfaellen pruefen, ohne Downloads.
EN: Check local annual-review/narrative contracts and negative cases, without downloads.
.PARAMETER PythonRuntimeOnly
DE: Nur Python-Auswahl, Features und Negativfaelle pruefen; keine Downloads.
EN: Test Python selection, capabilities and negative cases only; no downloads.
#>
[CmdletBinding()]
param([switch]$GovernanceReviewOnly, [switch]$PythonRuntimeOnly)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$repo = Split-Path -Parent (Split-Path -Parent $PSScriptRoot)
$temporaryRoot = Join-Path ([IO.Path]::GetTempPath()) ('preset-source-test-' + [guid]::NewGuid().ToString('N'))
$originalLocation = Get-Location
$originalPath = $env:PATH

function Select-PresetTestPython {
    param([object[]]$Candidates)
    # DE: Nur erfolgreich gepruefte Python-3-Runtimes akzeptieren, nie Versionsstrings erraten.
    # EN: Accept only probed Python 3 runtimes; never infer capability from a command name.
    foreach ($candidate in $Candidates) {
        if ($candidate.major -eq 3 -and $candidate.minor -ge 11 -and
            $candidate.features -eq $true -and $candidate.path) { return $candidate }
    }
    throw 'Python >=3.11 with UTC fractional timestamps and modern typing is required; no valid runtime found.'
}

function Get-PresetTestPythonCandidate {
    param([string]$Path)
    $probe = 'import datetime,json,pathlib,sys; assert sys.version_info[:2]>=(3,11) and sys.version_info.major==3; annotation=int|None; assert pathlib.Path(".").is_relative_to(pathlib.Path(".")); assert datetime.datetime.fromisoformat("2026-01-01T00:00:00.1234567+00:00").tzinfo is not None; print(json.dumps({"major":sys.version_info.major,"minor":sys.version_info.minor,"version":sys.version.split()[0],"features":True}))'
    $output = & $Path -I -c $probe 2>&1
    if ($LASTEXITCODE -ne 0) { return $null }
    try {
        $data = ($output -join "`n") | ConvertFrom-Json
        return [pscustomobject]@{path=$Path;major=$data.major;minor=$data.minor;version=$data.version;features=$data.features}
    } catch { return $null }
}

function Resolve-PresetTestPython {
    $candidates = @()
    foreach ($name in @('python3', 'python', 'python3.14', 'python3.13', 'python3.12', 'python3.11')) {
        $command = Get-Command $name -CommandType Application -ErrorAction SilentlyContinue | Select-Object -First 1
        if (-not $command) { continue }
        $candidate = Get-PresetTestPythonCandidate -Path $command.Source
        if ($candidate) { $candidates += $candidate }
    }
    return Select-PresetTestPython -Candidates $candidates
}

function Test-PresetTestPythonSelection {
    $valid = [pscustomobject]@{path='fixture-python';major=3;minor=14;features=$true}
    foreach ($invalid in @(
        [pscustomobject]@{path='old-python';major=3;minor=9;features=$true},
        [pscustomobject]@{path='old-python';major=3;minor=10;features=$true},
        [pscustomobject]@{path='wrong-major';major=4;minor=14;features=$true},
        [pscustomobject]@{path='missing-features';major=3;minor=14;features=$false},
        [pscustomobject]@{path='';major=3;minor=14;features=$true}
    )) {
        $rejected = $false
        try { $null = Select-PresetTestPython -Candidates @($invalid) } catch { $rejected = $true }
        if (-not $rejected) { throw 'Invalid Python runtime accepted.' }
        if ((Select-PresetTestPython -Candidates @($invalid, $valid)).path -cne $valid.path) { throw 'Valid Python fallback not selected.' }
    }
    $rejected = $false
    try { $null = Select-PresetTestPython -Candidates @() } catch { $rejected = $true }
    if (-not $rejected) { throw 'Missing Python runtime accepted.' }
    Write-Output 'PASS Python selection: old/missing/invalid runtimes rejected; explicit capable fallback retained.'
}

function Invoke-PresetTestCommand {
    param([string]$Command, [string[]]$Arguments)
    $output = & $Command @Arguments 2>&1
    if ($LASTEXITCODE -ne 0) { throw "$Command failed: $($output -join "`n")" }
    return $output
}

function Assert-GovernanceReviewContract {
    param([hashtable]$Record)
    $expected = @('security-governance','architecture-governance','isaqb-architecture-governance',
        'a11y-governance','cross-platform-governance','agent-parity-governance',
        'secure-development-assurance-governance')
    if ($Record.fixedSchedule.month -ne 10 -or $Record.fixedSchedule.day -ne 3 -or
        $Record.fixedSchedule.timeZone -cne 'Europe/Berlin' -or
        $Record.fixedSchedule.eventReviewsResetSchedule -ne $false -or
        $Record.fixedSchedule.nextReview -notmatch '^\d{4}-10-03$') { throw 'Fixed annual schedule drift' }
    if ($Record.automation.mode -cne 'ReadOnly' -or $Record.automation.writesAuthorized -ne $false) {
        throw 'Annual automation must not acquire mutation authority'
    }
    $actual = @($Record.presets | ForEach-Object { $_.id })
    if ($actual.Count -ne 7 -or @($actual | Select-Object -Unique).Count -ne 7 -or
        @($expected | Where-Object { $_ -cnotin $actual }).Count) { throw 'Annual review coverage drift' }
}

function Assert-CurrentPresetNarrative {
    param([string]$Text)
    # DE: Nur aktuelle normative Guidance scannen, keine historischen Receipts.
    # EN: Guard the previously missed prose/table spellings, not historical receipts.
    $obsolete = @(
        'Intake Authoring v0\.3\.5', 'Intake Review v0\.2\.3',
        'Intake Sequencing v0\.2\.6',
        'security-governance[`\s|]*(?:Security Governance[`\s|]*)?v0\.6\.2',
        'architecture-governance[`\s|]*(?:Architecture Governance[`\s|]*)?v0\.(?:5\.2|6\.0)'
    )
    foreach ($pattern in $obsolete) {
        if ($Text -match $pattern) { throw 'Obsolete current preset narrative' }
    }
}

try {
    if ($GovernanceReviewOnly -and $PythonRuntimeOnly) { throw 'Choose one isolated test mode.' }
    if ($PythonRuntimeOnly) {
        Test-PresetTestPythonSelection
        $selectedPython = Resolve-PresetTestPython
        Write-Output "PASS Python capability probe: $($selectedPython.path) ($($selectedPython.version)); UTC precision and modern typing."
        return
    }
    foreach ($path in @('AGENTS.md', 'CLAUDE.md', 'GEMINI.md',
        '.github/copilot-instructions.md', '.github/agents/copilot-instructions.md',
        'scripts/templates/AGENTS.md.tmpl', 'scripts/templates/CLAUDE.md.tmpl',
        'scripts/templates/GEMINI.md.tmpl', 'scripts/templates/copilot-instructions.tmpl',
        'scripts/templates/agent-guidance.md.tmpl', 'scripts/templates/speckit-workflow-section.md',
        'docs/maintenance/agent-guidance-reference.md', 'docs/maintenance/agent-guidance-harness-notes.md')) {
        Assert-CurrentPresetNarrative -Text (Get-Content (Join-Path $repo $path) -Raw)
    }
    foreach ($badText in @('Intake Authoring v0.3.5', 'Intake Review v0.2.3',
        'Intake Sequencing v0.2.6', '| `security-governance` | Security Governance | `v0.6.2` |',
        '| `architecture-governance` | Architecture Governance | `v0.5.2` |')) {
        $rejected = $false
        try { Assert-CurrentPresetNarrative -Text $badText } catch { $rejected = $true }
        if (-not $rejected) { throw 'Obsolete narrative negative fixture accepted' }
    }
    # DE: Gleiche Versionen verschiedener Presets nur anhand ihrer ID zuordnen.
    # EN: Match by ID because different presets can share a version number.
    $currentMatrix = Get-Content (Join-Path $repo 'scripts/config/spec-kit-constitution-governance-presets.json') -Raw | ConvertFrom-Json
    $workflow = Get-Content (Join-Path $repo 'scripts/templates/speckit-workflow-section.md') -Raw
    foreach ($pin in $currentMatrix.presets) {
        $row = '^\| `' + [regex]::Escape($pin.id) + '` \| [^|\r\n]+ \| `' +
            [regex]::Escape($pin.version) + '` \| `' + $pin.priority + '` \|\r?$'
        if ([regex]::Matches($workflow, $row, 'Multiline').Count -ne 2) {
            throw "Expected matching German and English workflow rows for $($pin.id)"
        }
    }
    foreach ($path in @('AGENTS.md', 'CLAUDE.md', 'GEMINI.md',
        '.github/copilot-instructions.md', '.github/agents/copilot-instructions.md',
        'scripts/templates/agent-guidance.md.tmpl', 'docs/maintenance/agent-guidance-reference.md')) {
        $guidance = Get-Content (Join-Path $repo $path) -Raw
        foreach ($pin in $currentMatrix.presets) {
            if ($pin.id -cnotin @('secure-development-assurance-governance','project-statistics-governance','constitution-governance')) { continue }
            $reference = [regex]::Escape(('`{0}` {1} (' -f $pin.id, $pin.version)) +
                '(?:(?:Priorität|priority) )?' + $pin.priority + '\)'
            if ([regex]::Matches($guidance, $reference).Count -ne 2) {
                throw "Expected matching German and English guidance for $($pin.id) in $path"
            }
        }
    }
    Write-Output 'PASS current normative narrative: thirteen surfaces, five negative fixtures and bilingual profile pins'
    $reviewPath = Join-Path $repo 'docs/maintenance/governance-review-register.json'
    $review = Get-Content $reviewPath -Raw | ConvertFrom-Json -AsHashtable
    Assert-GovernanceReviewContract -Record $review
    # Date, event cadence and read-only authority are independent invariants.
    foreach ($fault in @('date','event-reset','mutation','coverage')) {
        $negative = Get-Content $reviewPath -Raw | ConvertFrom-Json -AsHashtable
        switch ($fault) {
            'date' { $negative.fixedSchedule.nextReview = '2027-10-04' }
            'event-reset' { $negative.fixedSchedule.eventReviewsResetSchedule = $true }
            'mutation' { $negative.automation.writesAuthorized = $true }
            'coverage' { $negative.presets = @($negative.presets[0..5]) }
        }
        $rejected = $false
        try { Assert-GovernanceReviewContract -Record $negative } catch { $rejected = $true }
        if (-not $rejected) { throw "Annual review negative fixture accepted: $fault" }
    }
    Write-Output 'PASS annual review: seven presets, fixed due date, event independence and read-only authority'
    if ($GovernanceReviewOnly) { return }
    Test-PresetTestPythonSelection
    $selectedPython = Resolve-PresetTestPython
    $null = New-Item -ItemType Directory -Path $temporaryRoot
    # DE: Alias nur im temporaeren Pruefprozess bereitstellen, keine globale PATH-/Runtime-Aenderung.
    # EN: Scope runtime aliases to this temporary test process; never modify global PATH or runtime.
    $pythonDirectory = if ($IsWindows) { Split-Path -Parent $selectedPython.path } else {
        $shim = Join-Path $temporaryRoot 'python-runtime'
        $null = New-Item -ItemType Directory -Path $shim
        foreach ($alias in @('python3','python')) {
            $null = New-Item -ItemType SymbolicLink -Path (Join-Path $shim $alias) -Target $selectedPython.path
        }
        $shim
    }
    $env:PATH = $pythonDirectory + [IO.Path]::PathSeparator + $originalPath
    $python = if ($IsWindows) { 'python' } else { 'python3' }
    foreach ($alias in @('python3','python')) {
        $command = Get-Command $alias -CommandType Application -ErrorAction Stop | Select-Object -First 1
        $candidate = Get-PresetTestPythonCandidate -Path $command.Source
        if (-not $candidate) { throw "Scoped Python alias is not capable: $alias" }
        $resolvedPython = Select-PresetTestPython -Candidates @($candidate)
        if ($resolvedPython.version -cne $selectedPython.version) { throw "Scoped Python runtime drift: $alias" }
    }
    Write-Output "PASS scoped Python runtime: $($selectedPython.path) ($($selectedPython.version)); child processes use the verified runtime."
    $lock = Get-Content (Join-Path $repo 'docs/maintenance/preset-source-lock.json') -Raw | ConvertFrom-Json
    $profiles = Get-Content (Join-Path $repo 'scripts/config/spec-kit-preset-profiles.json') -Raw | ConvertFrom-Json
    if ($profiles.defaultProfile -cne 'constitution-fifteen-governance-presets') { throw 'Expected the canonical fifteen-preset default.' }
    $assuranceMatrix = Get-Content (Join-Path $repo $profiles.profiles.'secure-development-assurance-thirteen-governance-presets'.presetConfig) -Raw | ConvertFrom-Json
    $statisticsMatrix = Get-Content (Join-Path $repo $profiles.profiles.'project-statistics-fourteen-governance-presets'.presetConfig) -Raw | ConvertFrom-Json
    $constitutionMatrix = Get-Content (Join-Path $repo $profiles.profiles.'constitution-fifteen-governance-presets'.presetConfig) -Raw | ConvertFrom-Json
    # DE: Der Pilot darf nur additiv sein; alle 13 bestehenden Eintraege bleiben gleich.
    # EN: The pilot is additive only; preserve all thirteen existing entries exactly.
    if (@($assuranceMatrix.presets).Count -ne 13 -or @($statisticsMatrix.presets).Count -ne 14 -or
        (ConvertTo-Json -InputObject @($statisticsMatrix.presets[0..12]) -Depth 10 -Compress) -cne
        (ConvertTo-Json -InputObject @($assuranceMatrix.presets) -Depth 10 -Compress)) { throw 'Statistics profile changed the thirteen-preset base.' }
    $statisticsPreset = $statisticsMatrix.presets[13]
    if ($statisticsPreset.id -cne 'project-statistics-governance' -or $statisticsPreset.version -cne 'v0.1.6' -or $statisticsPreset.priority -ne 90) { throw 'Unexpected statistics pilot version or priority.' }
    if (@($constitutionMatrix.presets).Count -ne 15 -or
        (ConvertTo-Json -InputObject @($constitutionMatrix.presets[1..14]) -Depth 10 -Compress) -cne
        (ConvertTo-Json -InputObject @($statisticsMatrix.presets) -Depth 10 -Compress)) { throw 'Constitution profile changed the fourteen-preset base.' }
    $constitutionPreset = $constitutionMatrix.presets[0]
    if ($constitutionPreset.id -cne 'constitution-governance' -or $constitutionPreset.version -cne 'v0.2.0' -or $constitutionPreset.priority -ne 5) { throw 'Unexpected constitution pilot version or priority.' }
    $packages = @{}
    # DE: Der Pilot ergänzt exakt eine Quelle. Die Standardmatrix bleibt unverändert.
    # EN: The pilot adds exactly one source and retains the complete default matrix.
    $pilotName = 'security-scan-sixteen-governance-presets'
    $pilot = Get-Content (Join-Path $repo $profiles.profiles.$pilotName.presetConfig) -Raw | ConvertFrom-Json
    $scan = $pilot.presets[3]
    $base = @($pilot.presets | Where-Object { $_.id -cne 'security-scan-governance' })
    if (@($pilot.presets).Count -ne 16 -or $scan.id -cne 'security-scan-governance' -or
        $scan.priority -ne 16 -or $scan.version -cne 'v0.1.0' -or
        (ConvertTo-Json -InputObject $base -Depth 10 -Compress) -cne
        (ConvertTo-Json -InputObject @($constitutionMatrix.presets) -Depth 10 -Compress)) {
        throw 'Security Scan profile must preserve the fifteen-preset base.'
    }
    $expectedIds = @($pilot.presets.id | Sort-Object -Unique)
    if ($expectedIds.Count -ne 16 -or @($lock.presets).Count -ne $expectedIds.Count -or
        (Compare-Object -ReferenceObject $expectedIds -DifferenceObject @($lock.presets.id) -CaseSensitive)) {
        throw 'Release sources must exactly cover the union of supported profiles.'
    }
    foreach ($preset in $lock.presets) {
        if ($preset.id -notmatch '^[a-z0-9]+(-[a-z0-9]+)*$' -or $packages.ContainsKey($preset.id)) { throw 'Invalid or duplicate preset ID.' }
        if ($preset.tag -notmatch '^v\d+\.\d+\.\d+$' -or $preset.commit -notmatch '^[a-f0-9]{40}$' -or $preset.archiveSha256 -notmatch '^[a-f0-9]{64}$') { throw 'Invalid source binding.' }
        $expectedRepository = 'https://github.com/hindermath/spec-kit-preset-' + $preset.id
        if ($preset.repository -cne $expectedRepository -or $preset.archiveUrl -cne "$expectedRepository/archive/refs/tags/$($preset.tag).zip") { throw 'Unexpected package source.' }
        $tagRef = "refs/tags/$($preset.tag)"
        $remoteRefs = @(Invoke-PresetTestCommand git @('ls-remote','--exit-code',$preset.repository,$tagRef,"$tagRef^{}"))
        $tagTargets = @{}
        foreach ($line in $remoteRefs) {
            $parts = $line.ToString() -split '\s+', 2
            if ($parts.Count -ne 2 -or $parts[0] -notmatch '^[a-f0-9]{40}$') { throw 'Invalid remote tag response.' }
            $tagTargets[$parts[1]] = $parts[0]
        }
        $tagCommit = if ($tagTargets.ContainsKey("$tagRef^{}")) { $tagTargets["$tagRef^{}"] } else { $tagTargets[$tagRef] }
        if ($tagCommit -cne $preset.commit) { throw "Tag/commit drift: $($preset.id)" }
        $zip = Join-Path $temporaryRoot ($preset.id + '.zip')
        Invoke-WebRequest -Uri $preset.archiveUrl -OutFile $zip
        if ((Get-FileHash $zip -Algorithm SHA256).Hash.ToLowerInvariant() -cne $preset.archiveSha256) { throw "Archive drift: $($preset.id)" }
        # DE: Erst nach Hashpruefung entpacken und Paketcode ausfuehren.
        # EN: Extract and execute package code only after verifying its hash.
        $destination = Join-Path $temporaryRoot $preset.id
        Expand-Archive -LiteralPath $zip -DestinationPath $destination
        $roots = @(Get-ChildItem -LiteralPath $destination -Directory)
        if ($roots.Count -ne 1) { throw 'Expected a single package root.' }
        $packages[$preset.id] = @{root=$roots[0].FullName; binding=$preset}
    }
    # DE: Gemeinsame Konfigurationsregeln duerfen nicht je Preset auseinanderlaufen.
    # EN: Shared configuration rules must not drift between Intake presets.
    $configurationHashes = @(
        foreach ($id in @('intake-authoring-governance','intake-review-governance','intake-sequencing-governance')) {
            (Get-FileHash (Join-Path $packages[$id].root 'scripts/validate-intake-governance-config.py') -Algorithm SHA256).Hash
            $output = Invoke-PresetTestCommand pwsh @('-NoProfile','-File',(Join-Path $packages[$id].root 'tests/test-intake-governance-config.ps1'))
            Write-Host ($output -join [Environment]::NewLine)
        }
    )
    if (@($configurationHashes | Select-Object -Unique).Count -ne 1) { throw 'Intake configuration contract drift.' }
    $output = Invoke-PresetTestCommand $python @((Join-Path $packages['architecture-governance'].root 'tests/test-cloud-contract.py'))
    Write-Output $output
    foreach ($presetProfile in $profiles.profiles.PSObject.Properties) {
        if (-not $presetProfile.Value.presetConfig) { continue }
        $matrix = Get-Content (Join-Path $repo $presetProfile.Value.presetConfig) -Raw | ConvertFrom-Json
        $project = Join-Path $temporaryRoot $presetProfile.Name
        $null = New-Item -ItemType Directory -Path (Join-Path $project '.specify'), (Join-Path $project '.agents/skills') -Force
        Set-Location $project
        $null = Invoke-PresetTestCommand git @('init','--quiet')
        if ($presetProfile.Name -ceq $pilotName) {
            $null = Invoke-PresetTestCommand specify @('init','--here','--force','--integration','codex','--integration-options=--skills','--ignore-agent-tools')
        }
        foreach ($preset in $matrix.presets) {
            $package = $packages[$preset.id]
            if (-not $package -or $preset.version -cne $package.binding.tag -or $preset.archiveUrl -cne $package.binding.archiveUrl) { throw "Profile source drift: $($preset.id)" }
            $null = Invoke-PresetTestCommand specify @('preset','add','--dev',$package.root,'--priority',[string]$preset.priority)
        }
        $registry = Get-Content '.specify/presets/.registry' -Raw | ConvertFrom-Json -AsHashtable
        if ($registry.presets.Count -ne @($matrix.presets).Count) { throw 'Installed profile count mismatch.' }
        foreach ($preset in $matrix.presets) {
            $installed = $registry.presets[$preset.id]
            if ($installed.version -cne $preset.version.TrimStart('v') -or $installed.priority -ne $preset.priority -or -not $installed.enabled) { throw "Installed profile mismatch: $($preset.id)" }
            $null = Invoke-PresetTestCommand specify @('preset','info',$preset.id)
        }
        $null = Invoke-PresetTestCommand specify @('preset','list')
        $null = Invoke-PresetTestCommand specify @('preset','resolve','constitution-template')
        $null = Invoke-PresetTestCommand specify @('preset','resolve','c3a-criteria-catalog')
        if ($registry.presets.ContainsKey('secure-development-assurance-governance')) {
            $null = Invoke-PresetTestCommand specify @('preset','resolve','secure-development-evidence-contract')
        }
        if ($registry.presets.ContainsKey('project-statistics-governance')) {
            $null = Invoke-PresetTestCommand specify @('preset','resolve','project-statistics-contract')
        }
        if ($presetProfile.Name -ceq $pilotName) {
            $resolution = Invoke-PresetTestCommand specify @('preset','resolve','security-scan-policy')
            if (($resolution -join ' ') -notmatch 'security-scan-governance') { throw 'Unresolved scan policy.' }
            foreach ($name in @('security-scan','security-scan-status','security-scan-review','plan','implement',
                    'autonomous','autonomous-resume','parallel-autonomous','parallel-autonomous-resume','parallel-autonomous-consolidate')) {
                $body = Get-Content -LiteralPath ".agents/skills/speckit-$name/SKILL.md" -Raw
                $marker = if ($name.StartsWith('security-scan')) { 'Test-FeatureEvidence' } else { 'speckit.security-scan-review' }
                if (-not $body.Contains($marker) -or $body.Contains('{CORE_TEMPLATE}')) { throw "Missing scan contract in $name." }
            }
        }
        $matrixPath = Join-Path $repo $presetProfile.Value.presetConfig
        $bashArgs = @((Join-Path $repo 'scripts/install-spec-kit-governance-presets.sh'),'--repo',$project,'--preset-config',$matrixPath,'--check-only')
        $pwshArgs = @('-NoProfile','-File',(Join-Path $repo 'scripts/install-spec-kit-governance-presets.ps1'),'-Repo',$project,'-PresetConfig',$matrixPath,'-CheckOnly')
        if ($IsWindows) {
            $null = Invoke-PresetTestCommand pwsh $pwshArgs
            $null = Invoke-PresetTestCommand bash $bashArgs
        } else {
            $null = Invoke-PresetTestCommand bash $bashArgs
            $null = Invoke-PresetTestCommand pwsh $pwshArgs
        }
        Write-Output "PASS profile $($presetProfile.Name): $($registry.presets.Count) presets"
    }
    Set-Location $temporaryRoot
    $assuranceRoot = $packages['secure-development-assurance-governance'].root
    foreach ($test in @('test-secure-development-assurance.ps1','test-installed-surfaces.ps1')) {
        $output = Invoke-PresetTestCommand pwsh @('-NoProfile','-File',(Join-Path $assuranceRoot "tests/$test"))
        Write-Output $output
    }
    $statisticsRoot = $packages['project-statistics-governance'].root
    $output = Invoke-PresetTestCommand pwsh @('-NoProfile','-File',(Join-Path $statisticsRoot 'tests/test-installed-preset.ps1'),'-Package',$statisticsRoot)
    Write-Output $output
    Write-Output 'PASS: 16 verified packages; profiles 8-16; assurance and statistics generated commands.'
} finally {
    $env:PATH = $originalPath
    Set-Location $originalLocation
    if (Test-Path -LiteralPath $temporaryRoot) { Remove-Item -LiteralPath $temporaryRoot -Recurse -Force }
}
