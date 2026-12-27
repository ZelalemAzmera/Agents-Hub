---
name: agent-reach
description: >-
  Read-only internet research CLI for searching and reading Web, YouTube (subtitles/info), GitHub, Twitter/X, Reddit, Bilibili, Xiaohongshu, LinkedIn, V2EX, Xueqiu, Facebook, Instagram, and Xiaoyuzhou podcasts via d:\Projects\Agents\agents\agent-reach. Use when the user asks to search/read these platforms or troubleshoot/manage Agent Reach channels from any workspace.
---

# Agent Reach (`d:\Projects\Agents\agents\agent-reach`)

## CLI Path
- **Executable**: `d:\Projects\Agents\agents\agent-reach\.venv\Scripts\agent-reach.exe`
- **Agent Profile**: `d:\Projects\Agents\agents\agent-reach\AGENT.md`
- **Reference Docs**: `d:\Projects\Agents\agents\agent-reach\repo\agent_reach\skill\references\` (`sessions.md`, `capabilities.md`, `maintenance.md`)

## Quick Commands

```powershell
# Ensure GitHub CLI is on PATH in older shell sessions
if (-not (Get-Command gh -ErrorAction SilentlyContinue) -and (Test-Path "C:\Program Files\GitHub CLI")) {
  $env:PATH = "C:\Program Files\GitHub CLI;$env:PATH"
}
$ar = "d:\Projects\Agents\agents\agent-reach\.venv\Scripts\agent-reach.exe"

# Inspect available channels and actions
& $ar channels

# Check health/setup status
& $ar doctor --text

# Search or read by channel / URL (prints JSON)
& $ar youtube search "LLM agents"
& $ar read "https://github.com/Panniantong/Agent-Reach"

# Manage optional channels / logins
& $ar add <channel>
& $ar remove <channel>
& $ar login <channel>    # Opens browser for user to sign in themselves
& $ar logout <channel>
```

## Error Handling Rules
`agent-reach` prints one JSON object (`ok`, `items`, `error`).
- `NEED_SETUP`: Run `agent-reach add <channel>` (or let user enter API key via `agent-reach configure <key>`).
- `NEED_LOGIN`: Keep any public results gathered and ask the user to sign in themselves via `agent-reach login <channel>`. Never log in for them or ask for passwords/cookies.
- `PLATFORM_BLOCKED` / `RATE_LIMITED` / `BUSY`: Stop this attempt immediately; do not bypass CAPTCHA/verification or switch accounts/backends.
- `TIMEOUT` / `UPSTREAM_BROKEN`: Inspect with `agent-reach doctor --text`; do not retry in a loop.

## Red Lines
- **Read-only**: Never post, comment, like, follow, or message.
- **No credential access**: Never ask for, read, or print passwords, cookies, or tokens.
- **No auto-mutations on ordinary queries**: Do not install/update channels during normal read/search queries unless the user asks.
