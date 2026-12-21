#requires -Version 7.4
<#
.SYNOPSIS
Prueft die isolierte Bauumgebung. / Test the isolated build environment.
.DESCRIPTION
Prueft Eingaben, baut zweimal offline und testet den Schutz.
Check inputs, build twice offline and test restrictions.
.PARAMETER CheckOnly
Nur Eingaben pruefen. / Verify inputs only.
.PARAMETER OutputDirectory
Neuer Ordner fuer Nachweise. / New directory for evidence.
.EXAMPLE
./Test-Sandbox.ps1 -CheckOnly
.EXAMPLE
./Test-Sandbox.ps1 -OutputDirectory ../proof
#>
[CmdletBinding()]
param([switch]$CheckOnly, [string]$OutputDirectory)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$PSNativeCommandUseErrorActionPreference = $true

$expected = @{
    'Containerfile' = '589bfb380ac5f3b3fc9676f31229f5f02c04084777d82ea88b1d8cab9fd195e6'
    'probe.go' = 'b3bda9903c96c97a284ea46cbc32b1222843e290a4a11bb995e051450e43bc8f'
}
function Test-InputFile([string]$Directory) {
    foreach ($name in $expected.Keys) {
        $path = Join-Path $Directory $name
        if ((Get-Item -LiteralPath $path).LinkType -or
            (Get-FileHash -LiteralPath $path -Algorithm SHA256).Hash -ne $expected[$name]) {
            throw "Eingabe veraendert / Input changed ($name)"
        }
    }
}
Test-InputFile $PSScriptRoot
if ($OutputDirectory -and (Test-Path -LiteralPath $OutputDirectory)) {
    throw 'Neuen Ordner waehlen. / Choose a new directory.'
}
if ($CheckOnly) {
    Write-Output 'SHA-256 OK. Kein Bau gestartet. / No build started.'
    return
}

$arch = podman info --format '{{.Host.Arch}}'
if ($arch -notin 'amd64','arm64') { throw 'Architektur nicht unterstuetzt / Unsupported architecture' }
$workspace = [IO.Directory]::CreateTempSubdirectory('inventory-').FullName
$settings = @{
    GOOS='linux'; GOARCH=$arch; CGO_ENABLED='0'; GOENV='off'; GOFLAGS=''; GOTOOLCHAIN='local'
    GOPROXY='off'; GOWORK='off'; SYFT_CHECK_FOR_APP_UPDATE='false'
}
$previous = @{}
$tag = "localhost/inventory-probe:$([guid]::NewGuid().ToString('N'))"
$built = $false
try {
    foreach ($key in $settings.Keys) {
        $previous[$key] = [Environment]::GetEnvironmentVariable($key)
        [Environment]::SetEnvironmentVariable($key,$settings[$key])
    }
    foreach ($name in $expected.Keys) {
        Copy-Item -LiteralPath (Join-Path $PSScriptRoot $name) -Destination $workspace
    }
    Test-InputFile $workspace
    $context = (New-Item -ItemType Directory -Path "$workspace/context").FullName
    Copy-Item -LiteralPath "$workspace/Containerfile" -Destination $context
    $binary = "$context/probe"
    $builds = foreach ($number in 1,2) {
        go build -trimpath -buildvcs=false -o $binary "$workspace/probe.go"
        if ($LASTEXITCODE -ne 0) { throw 'Go' }
        $null = podman build --network=none --pull=never --no-cache --layers=false --timestamp=0 --identity-label=false --tag $tag $context
        $built = $true
        [pscustomobject]@{
            number = $number
            binary = (Get-FileHash -LiteralPath $binary -Algorithm SHA256).Hash
            image = (podman image inspect --format '{{.Id}}' $tag)
        }
    }
    if ($builds[0].binary -ne $builds[1].binary -or $builds[0].image -ne $builds[1].image) {
        throw 'Bauergebnisse weichen ab. / Build results differ.'
    }
    $options = @('run','--rm','--pull=never','--network=none','--cap-drop=ALL',
                 '--security-opt=no-new-privileges','--pids-limit=64','--memory=128m')
    $line = podman @options --read-only --read-only-tmpfs=false $tag
    if ($line -notmatch '^INV-104 OK ') { throw 'Pruefung / Probe' }

    # Ohne Leseschutz muss die Probe scheitern. / Without read-only mode the probe must fail.
    $negative = & {
        $PSNativeCommandUseErrorActionPreference = $false
        $result = podman @options --read-only=false $tag 2>&1
        if ($LASTEXITCODE -ne 2 -or "$result" -notlike '*read-only*') { throw 'Negativtest / Negative test' }
        "$result"
    }
    $archive = "$workspace/probe.tar"
    podman save --format oci-archive --output $archive $tag
    $sbom = "$workspace/sbom.cdx.json"
    syft scan "oci-archive:$archive" --source-name inventory-probe --source-version "sha256:$($builds[0].image)" -q -o "cyclonedx-json=$sbom"
    $inventory = Get-Content -LiteralPath $sbom -Raw | ConvertFrom-Json
    if ($inventory.bomFormat -ne 'CycloneDX' -or @($inventory.components).Count -lt 1) {
        throw 'Leere Stueckliste / Empty inventory'
    }
    $record = [ordered]@{
        platform = "linux/$arch"; go = (go version); podman = (podman --version)
        inputs = $expected; builds = $builds; passed = $line; rejected = $negative
        sbomSha256 = (Get-FileHash -LiteralPath $sbom -Algorithm SHA256).Hash
    }
    if ($OutputDirectory) {
        $dest = New-Item -ItemType Directory -Path $OutputDirectory
        Copy-Item -LiteralPath $sbom -Destination $dest.FullName
        $record | ConvertTo-Json -Depth 6 | Set-Content -LiteralPath (Join-Path $dest.FullName 'proof.json') -NoNewline
    }
    Write-Output $line
    Write-Output "SHA-256 $($builds[0].binary) | Image $($builds[0].image)"
    Write-Output "CycloneDX SHA-256 $($record.sbomSha256)"
} finally {
    foreach ($key in $previous.Keys) {
        [Environment]::SetEnvironmentVariable($key,$previous[$key])
    }
    [IO.Directory]::Delete($workspace,$true)
    if ($built) { $null = podman image rm $tag }
}
