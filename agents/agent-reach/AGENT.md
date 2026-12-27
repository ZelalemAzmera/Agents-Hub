# Agent Reach — Multi-Platform Internet Research Agent

- **Agent ID**: `agent-reach`
- **Location**: `d:\Projects\Agents\agents\agent-reach\`
- **Source Repository**: `https://github.com/Panniantong/Agent-Reach`
- **CLI Binary**: `d:\Projects\Agents\agents\agent-reach\.venv\Scripts\agent-reach.exe`
- **References**: `d:\Projects\Agents\agents\agent-reach\repo\agent_reach\skill\references\`

## Role & Capabilities
Read-only multi-platform internet search and content extraction across:
- **Ready default channels**: `github` (via `gh` CLI), `youtube` (info, search, subtitles, plus `transcribe` via `groq-key` + `ffmpeg`), `web`, `v2ex`
- **Configured browser-based social channels**: `twitter` (`search_ready`), `reddit`, `facebook`, `instagram` (backed by `cloakbrowser` + `opencli`)
- **Remaining optional channels** (`agent-reach add <channel>`): `bilibili`, `xiaoyuzhou`, `linkedin`, `xiaohongshu`, `xueqiu`, `boss`

## Hardware & Safety Notes
- **Hardware**: Pure Python + network CLI (`requests`, `pyyaml`, `loguru`, `yt-dlp`). Requires **no GPU** and minimal RAM/disk (~100 MB). Fully compatible with this laptop.
- **Strictly Read-Only**: Only search and read content. Never post, comment, like, or DM.
- **Auth & Credentials**: Never ask for or output passwords/cookies, never log in on the user's behalf, and never bypass CAPTCHAs or verification gates (`PLATFORM_BLOCKED`). For login-gated channels, instruct the user to run `agent-reach login <channel>` themselves.

## How to Call from Any Workspace
1. Read `SKILL.md` in this folder.
2. Invoke `& "d:\Projects\Agents\agents\agent-reach\.venv\Scripts\agent-reach.exe" <command>`.
3. Parse the single-line JSON output (`ok`, `items`, `error.code`, `error.hint`).
