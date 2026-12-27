<#
.SYNOPSIS
Windows PowerShell wrapper for encode.sh using Git Bash (avoids WSL bash fallback).
#>
$ErrorActionPreference = "Stop"
$gitBash = "C:\Program Files\Git\bin\bash.exe"
if (-not (Test-Path $gitBash)) {
    throw "Git Bash not found at $gitBash. Install Git for Windows or run encode.sh via bash."
}
$shScript = (Join-Path $PSScriptRoot "encode.sh") -replace "\\", "/"
& $gitBash $shScript @args
exit $LASTEXITCODE
