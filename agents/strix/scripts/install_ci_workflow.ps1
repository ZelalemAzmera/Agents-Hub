<#
.SYNOPSIS
Install Strix CI/CD PR scanning workflow into any target repository.
#>
param(
    [Parameter(Mandatory = $true)]
    [string]$TargetRepo,

    [ValidateSet("oss", "cloud", "both")]
    [string]$Mode = "both"
)

$ErrorActionPreference = "Stop"
$templatesDir = Join-Path (Split-Path $PSScriptRoot -Parent) "templates"
$workflowDir = Join-Path $TargetRepo ".github\workflows"

if (-not (Test-Path $TargetRepo)) {
    throw "Target repository path not found: $TargetRepo"
}

New-Item -ItemType Directory -Force -Path $workflowDir | Out-Null

if ($Mode -in @("oss", "both")) {
    Copy-Item (Join-Path $templatesDir "strix-pr-scan-oss.yml") (Join-Path $workflowDir "strix-pr-scan-oss.yml") -Force
    Write-Host "Installed strix-pr-scan-oss.yml (requires repo secrets: STRIX_LLM, LLM_API_KEY)"
}

if ($Mode -in @("cloud", "both")) {
    Copy-Item (Join-Path $templatesDir "strix-pr-scan-cloud.yml") (Join-Path $workflowDir "strix-pr-scan-cloud.yml") -Force
    Write-Host "Installed strix-pr-scan-cloud.yml (requires secret STRIX_API_TOKEN + variable STRIX_INSTALLATION_ID)"
}
