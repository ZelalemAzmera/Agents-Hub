param(
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$ReaArgs
)

$ErrorActionPreference = "Stop"
$ReaRoot = Split-Path -Parent $PSScriptRoot
$HubRoot = Split-Path -Parent (Split-Path -Parent $ReaRoot)
$NodeExe = Join-Path $ReaRoot "runtime\node.exe"
$ReaEntry = Join-Path $ReaRoot "node_modules\rea-agents\scripts\rea.mjs"
$DTemp = Join-Path $HubRoot "data\tmp"
$DCache = Join-Path $HubRoot "data\npm-cache"
$JdkHome = Join-Path $ReaRoot "tools\jdk-25"
$GhidraDir = Join-Path $ReaRoot "tools\ghidra"
$JadxJar = Join-Path $ReaRoot "tools\jadx\jadx-headless-mcp-0.8.0-all.jar"

if (-not (Test-Path $NodeExe)) {
    $NodeCmd = Get-Command node.exe -ErrorAction SilentlyContinue
    if (-not $NodeCmd) { throw "Portable node.exe not found at $NodeExe and system node.exe missing." }
    $NodeExe = $NodeCmd.Source
}
if (-not (Test-Path $ReaEntry)) {
    throw "rea-agents package not installed at $ReaEntry. Run npm install --prefix `"$ReaRoot`" rea-agents@7.1.0"
}

$ExtraPaths = @((Split-Path -Parent $NodeExe))
if (Test-Path (Join-Path $JdkHome "bin\java.exe")) {
    $env:JAVA_HOME = $JdkHome
    $ExtraPaths += (Join-Path $JdkHome "bin")
}
if (Test-Path (Join-Path $GhidraDir "support\analyzeHeadless.bat")) {
    $env:GHIDRA_INSTALL_DIR = $GhidraDir
}
if (Test-Path $JadxJar) {
    $env:REA_JADX_MCP_JAR = $JadxJar
}
$env:PATH = ($ExtraPaths -join ";") + ";" + $env:PATH
if (Test-Path $DTemp) {
    $env:TEMP = $DTemp
    $env:TMP = $DTemp
}
if (Test-Path $DCache) {
    $env:npm_config_cache = $DCache
}

& $NodeExe $ReaEntry @ReaArgs
exit $LASTEXITCODE
