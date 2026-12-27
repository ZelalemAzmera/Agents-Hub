param(
    [Parameter(Mandatory = $false)][string]$ApiKey,
    [switch]$Remove
)

$ErrorActionPreference = "Stop"
$mcpConfigPath = "C:\Users\zelal\.gemini\config\plugins\agents-hub\mcp_config.json"
$agentDir = "d:\Projects\Agents\agents\ui-ux-pro-max"

if (-not (Test-Path $mcpConfigPath)) {
    throw "agents-hub mcp_config.json not found at $mcpConfigPath"
}

$cfg = Get-Content $mcpConfigPath -Raw -Encoding UTF8 | ConvertFrom-Json
if (-not $cfg.mcpServers) {
    $cfg | Add-Member -NotePropertyName "mcpServers" -NotePropertyValue ([pscustomobject]@{})
}

if ($Remove) {
    if ($cfg.mcpServers.PSObject.Properties["magic"]) {
        $cfg.mcpServers.PSObject.Properties.Remove("magic")
        $json = $cfg | ConvertTo-Json -Depth 10
        [System.IO.File]::WriteAllText($mcpConfigPath, $json + "`n", [System.Text.UTF8Encoding]::new($false))
        Write-Host "Removed 'magic' MCP server from $mcpConfigPath"
    } else {
        Write-Host "'magic' MCP server is not currently configured."
    }
    exit 0
}

if (-not $ApiKey) {
    $sec = Read-Host "Enter your 21st.dev Magic API_KEY (from https://21st.dev)" -AsSecureString
    $ptr = [System.Runtime.InteropServices.Marshal]::SecureStringToBSTR($sec)
    try {
        $ApiKey = [System.Runtime.InteropServices.Marshal]::PtrToStringAuto($ptr)
    } finally {
        [System.Runtime.InteropServices.Marshal]::ZeroFreeBSTR($ptr)
    }
}

if ([string]::IsNullOrWhiteSpace($ApiKey)) {
    throw "API_KEY cannot be empty."
}

$magicDir = Join-Path $agentDir "node_modules\@21st-dev\magic"
if (-not (Test-Path $magicDir)) {
    $cacheDir = Join-Path $agentDir ".npm-cache"
    Write-Host "Installing @21st-dev/magic@0.2.3 onto D: ($agentDir)..."
    npm install --prefix $agentDir --cache $cacheDir --no-save --no-audit --no-fund "@21st-dev/magic@0.2.3"
    if (Test-Path $cacheDir) { Remove-Item $cacheDir -Recurse -Force }
}

$pkg = Get-Content (Join-Path $magicDir "package.json") -Raw -Encoding UTF8 | ConvertFrom-Json
$binRel = if ($pkg.bin -is [string]) { $pkg.bin } else { ($pkg.bin.PSObject.Properties | Select-Object -First 1).Value }
$binPath = [System.IO.Path]::GetFullPath((Join-Path $magicDir $binRel))

$magicEntry = [pscustomobject]@{
    command = "node"
    args    = @($binPath)
    env     = [pscustomobject]@{
        API_KEY = $ApiKey.Trim()
    }
}

if ($cfg.mcpServers.PSObject.Properties["magic"]) {
    $cfg.mcpServers.magic = $magicEntry
} else {
    $cfg.mcpServers | Add-Member -NotePropertyName "magic" -NotePropertyValue $magicEntry
}

$jsonOut = $cfg | ConvertTo-Json -Depth 10
[System.IO.File]::WriteAllText($mcpConfigPath, $jsonOut + "`n", [System.Text.UTF8Encoding]::new($false))
Write-Host "Configured 'magic' MCP ($binPath) in $mcpConfigPath"
Write-Host "Restart Antigravity / reload MCP servers to activate it."
