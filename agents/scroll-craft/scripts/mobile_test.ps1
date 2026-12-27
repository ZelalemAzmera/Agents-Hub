<#
.SYNOPSIS
Serve a scroll-craft build over LAN (--lan) for real mobile device testing,
optionally deploying references/device-diag.html alongside index.html.
#>
param(
    [string]$Root = ".",
    [int]$Port = 4500,
    [switch]$DeployDiag,
    [switch]$DryRun
)

$ErrorActionPreference = "Stop"
$agentDir = Split-Path $PSScriptRoot -Parent
$resolvedRoot = (Resolve-Path $Root).Path
$serveScript = Join-Path $PSScriptRoot "serve.mjs"

if ($DeployDiag) {
    $diagSrc = Join-Path $agentDir "references\device-diag.html"
    $diagDst = Join-Path $resolvedRoot "device-diag.html"
    Copy-Item -Path $diagSrc -Destination $diagDst -Force
    Write-Host "[scroll-craft] Deployed device-diag.html to $diagDst"
    Write-Host "[scroll-craft] Note: Edit its TESTS array to point at your scrub clip(s), then remove device-diag.html before shipping."
}

$lanIps = @(
    Get-NetIPAddress -AddressFamily IPv4 -ErrorAction SilentlyContinue |
        Where-Object { $_.IPAddress -notlike "127.*" -and $_.IPAddress -notlike "169.254.*" -and $_.PrefixOrigin -ne "WellKnown" } |
        Select-Object -ExpandProperty IPAddress -Unique
)

Write-Host "[scroll-craft] Serving: $resolvedRoot"
Write-Host "[scroll-craft] Local : http://localhost:$Port"
foreach ($ip in $lanIps) {
    Write-Host "[scroll-craft] Phone : http://${ip}:$Port  (open on Wi-Fi; Windows Firewall must allow Node on Private network)"
    if ($DeployDiag) {
        Write-Host "[scroll-craft] Diag  : http://${ip}:$Port/device-diag.html"
    }
}

if ($DryRun) {
    Write-Host "[scroll-craft] Dry-run complete."
    exit 0
}

& node $serveScript --root $resolvedRoot --port $Port --lan
