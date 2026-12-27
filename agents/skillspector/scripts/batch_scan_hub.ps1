<#
.SYNOPSIS
Run SkillSpector batch multi-repo scanner (contrib.batch_scan) across a skills/agents collection.
#>
param(
    [string]$TargetDir = "d:\Projects\Agents\skills",
    [ValidateSet("terminal", "json", "markdown")]
    [string]$Format = "terminal",
    [string]$OutFile = "",
    [int]$Workers = 4,
    [switch]$Llm
)

$ErrorActionPreference = "Stop"
$agentDir = Split-Path $PSScriptRoot -Parent
$py = Join-Path $agentDir ".venv\Scripts\python.exe"
$repo = Join-Path $agentDir "repo"
$resolvedTarget = (Resolve-Path $TargetDir).Path

$cmdArgs = @("-m", "contrib.batch_scan.batch_scan", $resolvedTarget, "-f", $Format, "--workers", "$Workers")
if (-not $Llm) { $cmdArgs += "--no-llm" }
if ($OutFile) {
    $outAbs = [System.IO.Path]::GetFullPath($OutFile)
    $cmdArgs += @("-o", $outAbs)
}

Push-Location $repo
try {
    $env:PYTHONIOENCODING = "utf-8"
    & $py @cmdArgs
    exit $LASTEXITCODE
} finally {
    Pop-Location
}
