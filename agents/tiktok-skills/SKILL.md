---
name: tiktok-skills
description: >-
  Plan, script hooks, map trends, write captions, humanize, audit, and schedule TikTok content using the 8-skill TikTok Agent (`d:\Projects\Agents\agents\tiktok-skills`). Works in draft-only mode with zero keys, or connects Publora, Apify, and Pixfaro in the active workspace.
---

# TikTok Marketing Agent (`d:\Projects\Agents\agents\tiktok-skills`)

## Paths
- **Agent Profile**: `d:\Projects\Agents\agents\tiktok-skills\AGENT.md`
- **Repository Root (`$B`)**: `d:\Projects\Agents\agents\tiktok-skills\repo`
- **Python Binary**: `d:\Projects\Agents\agents\tiktok-skills\.venv\Scripts\python.exe`
- **Env Template**: `$B\.env.example`

## 8 Sub-Skills (`$B\skills\`)
`tt-audience-insights`, `tt-caption-writer`, `tt-content-planner`, `tt-hook-scripter`, `tt-humanizer`, `tt-profile-optimizer`, `tt-repurposer`, `tt-trend-mapper`.

## Execution Workflow (From Any Active Workspace)
1. Read `AGENT.md`, `$B\skills\<sub-skill>\SKILL.md`, and `$B\references\operating-rules.md`.
2. Run Python helpers with `$env:PYTHONPATH = "d:\Projects\Agents\agents\tiktok-skills\repo"` inside the active project workspace:
   ```powershell
   $py = "d:\Projects\Agents\agents\tiktok-skills\.venv\Scripts\python.exe"
   $env:PYTHONPATH = "d:\Projects\Agents\agents\tiktok-skills\repo"
   & $py -c "from lib import parse_tiktok_url; print(parse_tiktok_url('<URL>'))"
   & $py "d:\Projects\Agents\agents\tiktok-skills\repo\scripts\memory.py" where
   ```
3. **Never publish or schedule without explicit user approval.**

## Optional Integrations for External Project Folders
No API keys are configured in `d:\Projects\Agents\`. In external workspaces, add optional keys in `<active_workspace>\.env` (see `$B\.env.example`):
- **Publora (`PUBLORA_API_KEY`, `TIKTOK_PLATFORM_ID`)** — publishing & scheduling on approval; copy-paste fallback if unset.
- **Apify (`APIFY_TOKEN`)** — cookie-free TikTok data reading (`ApifyClient`); pasted-text fallback if unset.
- **Pixfaro (`PIXFARO_TOKEN`)** — visual cover/asset generation; prompt fallback if unset.
- **Custom Poster (`TIKTOK_SKILLS_CUSTOM_POSTER`)** — trusted shell env var (ignored in `.env`) to run a custom publishing script.
