<#
.SYNOPSIS
Run Brag's local Hyperframes CLI (v0.10.85) or custom-track cue analyzer (analyze_music_cues.py) from any active project workspace with caches pinned to D:.

.EXAMPLE
powershell -NoProfile -ExecutionPolicy Bypass -File "d:\Projects\Agents\agents\brag\scripts\brag_run.ps1" doctor

.EXAMPLE
powershell -NoProfile -ExecutionPolicy Bypass -File "d:\Projects\Agents\agents\brag\scripts\brag_run.ps1" analyze-cues ".\track.mp3" --output-json ".\cues.json" --output-md ".\cues.md"
#>
param(
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$BragArgs
)

$ErrorActionPreference = 'Stop'

$AgentRoot = Split-Path -Parent $PSScriptRoot
$DHome = Join-Path $AgentRoot '.home'
$DTmp = Join-Path $AgentRoot '.tmp'
$DPw = Join-Path $AgentRoot '.pw-browsers'

New-Item -ItemType Directory -Force -Path $DHome, $DTmp, $DPw | Out-Null

# Keep Hyperframes frame caches, temp files, telemetry, and any browser downloads off C:
$env:HOME = $DHome
$env:USERPROFILE = $DHome
$env:XDG_CACHE_HOME = Join-Path $DHome '.cache'
$env:PUPPETEER_CACHE_DIR = $DPw
$env:TMP = $DTmp
$env:TEMP = $DTmp
$env:HYPERFRAMES_NO_UPDATE_CHECK = '1'
$env:HYPERFRAMES_NO_AUTO_INSTALL = '1'
$env:HYPERFRAMES_NO_TELEMETRY = '1'
$env:ORT_DISABLE_TELEMETRY = '1'

$WhisperCli = Join-Path $AgentRoot 'tools\whisper-cpp\Release\whisper-cli.exe'
if (Test-Path $WhisperCli) {
    $env:HYPERFRAMES_WHISPER_PATH = $WhisperCli
}

$VenvScripts = Join-Path $AgentRoot '.venv\Scripts'
$VenvPython = Join-Path $VenvScripts 'python.exe'
if (Test-Path $VenvPython) {
    $env:HYPERFRAMES_PYTHON = $VenvPython
    $env:PATH = "$VenvScripts;$env:PATH"
}

$SystemChrome = 'C:\Program Files\Google\Chrome\Application\chrome.exe'
if ((Test-Path $SystemChrome) -and -not $env:PUPPETEER_EXECUTABLE_PATH) {
    $env:PUPPETEER_EXECUTABLE_PATH = $SystemChrome
}

if ($BragArgs -and $BragArgs.Count -gt 0 -and $BragArgs[0] -eq 'analyze-cues') {
    $PyExe = Join-Path $AgentRoot '.venv\Scripts\python.exe'
    $CueScript = Join-Path $AgentRoot 'skills\brag\scripts\analyze_music_cues.py'
    $Rest = if ($BragArgs.Count -gt 1) { $BragArgs[1..($BragArgs.Count - 1)] } else { @() }
    & $PyExe $CueScript @Rest
    exit $LASTEXITCODE
}

$HfBin = Join-Path $AgentRoot 'node_modules\.bin\hyperframes.cmd'
if (-not (Test-Path $HfBin)) {
    throw "Hyperframes CLI not found at $HfBin"
}

& $HfBin @BragArgs
exit $LASTEXITCODE
