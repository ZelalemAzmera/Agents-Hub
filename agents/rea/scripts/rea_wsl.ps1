<#
.SYNOPSIS
Run REA (rea-agents@7.1.0) inside Kali Linux (WSL2) with clean Linux PATH and free Linux/ELF/Kuna tooling.

.EXAMPLE
powershell -NoProfile -ExecutionPolicy Bypass -File "d:\Projects\Agents\agents\rea\scripts\rea_wsl.ps1" doctor --provider kuna --json

.EXAMPLE
powershell -NoProfile -ExecutionPolicy Bypass -File "d:\Projects\Agents\agents\rea\scripts\rea_wsl.ps1" binary_overview --path "/mnt/d/path/to/elf_binary" --json
#>
[CmdletBinding(PositionalBinding = $false)]
param(
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$ReaArgs
)

$ErrorActionPreference = 'Stop'

$wslArgs = @(
    '-d', 'kali-linux',
    '--',
    '/usr/bin/env',
    'PATH=/opt/node/bin:/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin',
    'REA_KUNA_COMMAND=/usr/local/bin/kuna',
    'REA_KUNA_CACHE_DIR=/home/zephyr/.cache/rea/kuna',
    'REA_WABT_BIN_DIRECTORY=/usr/bin',
    'REA_TSHARK_COMMAND=/usr/bin/tshark',
    'REA_TSHARK_PRLIMIT_COMMAND=/usr/bin/prlimit',
    'REA_UNBLOB_COMMAND=/opt/unblob/bin/unblob',
    'REA_BINWALK_COMMAND=/opt/binwalk/bin/binwalk',
    'REA_FIRMWARE_PRLIMIT_COMMAND=/usr/bin/prlimit',
    'REA_SIGROK_COMMAND=/usr/bin/sigrok-cli',
    'REA_SIGROK_PRLIMIT_COMMAND=/usr/bin/prlimit',
    'REA_WAKARU_COMMAND=/usr/local/bin/wakaru',
    'REA_JAVASCRIPT_PRLIMIT_COMMAND=/usr/bin/prlimit',
    '/opt/node/bin/node',
    '/opt/rea/node_modules/rea-agents/scripts/rea.mjs'
)

if ($ReaArgs) {
    $wslArgs += $ReaArgs
}

& wsl.exe @wslArgs
exit $LASTEXITCODE
