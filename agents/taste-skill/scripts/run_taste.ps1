param(
    [Parameter(Mandatory = $true, Position = 0)][string]$Script,
    [Parameter(ValueFromRemainingArguments = $true)][string[]]$ArgsList
)

$ErrorActionPreference = "Stop"
$agentRoot = "d:\Projects\Agents\agents\taste-skill"
$scriptsDir = Join-Path $agentRoot "skills\design-taste-frontend\scripts"

$tmpDir = Join-Path $agentRoot ".tmp"
$recentDir = Join-Path $agentRoot ".recent"
New-Item -ItemType Directory -Force -Path $tmpDir, $recentDir | Out-Null

if (-not $env:TASTE_SKILL_TMP) {
    $env:TASTE_SKILL_TMP = $tmpDir
}
if (-not $env:TASTE_SKILL_RECENT) {
    $env:TASTE_SKILL_RECENT = Join-Path $recentDir "recent.json"
}

$name = if ($Script.EndsWith(".mjs")) { $Script } else { "$Script.mjs" }
$target = Join-Path $scriptsDir $name
if (-not (Test-Path $target)) {
    $available = (Get-ChildItem $scriptsDir -Filter "*.mjs" | Select-Object -ExpandProperty Name) -join ", "
    throw "Script '$name' not found in $scriptsDir. Available: $available"
}

& node $target @ArgsList
exit $LASTEXITCODE
