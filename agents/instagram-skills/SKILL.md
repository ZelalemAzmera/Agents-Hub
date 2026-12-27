---
name: instagram-skills
description: >-
  Plan, write captions, design carousels, research hashtags, humanize, audit, and schedule Instagram content using the 9-skill Instagram Agent (`d:\Projects\Agents\agents\instagram-skills`). Works immediately in draft-only mode with zero keys, or connects Publora, Apify, and Pixfaro in the active workspace.
---

# Instagram Marketing Agent (`d:\Projects\Agents\agents\instagram-skills`)

## Paths
- **Agent Profile**: `d:\Projects\Agents\agents\instagram-skills\AGENT.md`
- **Repository Root (`$B`)**: `d:\Projects\Agents\agents\instagram-skills\repo`
- **Python Binary**: `d:\Projects\Agents\agents\instagram-skills\.venv\Scripts\python.exe`
- **Env Template**: `$B\.env.example`

## 9 Sub-Skills (`$B\skills\`)
`ig-caption-writer`, `ig-carousel-planner`, `ig-content-planner`, `ig-hashtag-strategist`, `ig-hook-extractor`, `ig-humanizer`, `ig-audience-insights`, `ig-profile-optimizer`, `ig-repurposer`.

## Execution Workflow (From Any Active Workspace)
1. Read `AGENT.md`, `$B\skills\<sub-skill>\SKILL.md`, and `$B\references\operating-rules.md`.
2. Run Python helpers with `$env:PYTHONPATH = "d:\Projects\Agents\agents\instagram-skills\repo"` inside the active project workspace:
   ```powershell
   $py = "d:\Projects\Agents\agents\instagram-skills\.venv\Scripts\python.exe"
   $env:PYTHONPATH = "d:\Projects\Agents\agents\instagram-skills\repo"
   & $py -c "from lib import parse_instagram_url; print(parse_instagram_url('<URL>'))"
   & $py "d:\Projects\Agents\agents\instagram-skills\repo\scripts\memory.py" where
   ```
3. **Never publish or schedule without explicit user approval.**

## Optional Integrations for External Project Folders
No API keys are configured in `d:\Projects\Agents\`. In external workspaces, add optional keys in `<active_workspace>\.env` (see `$B\.env.example`):
- **Publora (`PUBLORA_API_KEY`, `INSTAGRAM_PLATFORM_ID`)** — publishing & scheduling on approval; copy-paste fallback if unset.
- **Apify (`APIFY_TOKEN`)** — cookie-free IG post/comment/engager reading (`ApifyClient`); pasted-text fallback if unset.
- **Pixfaro (`PIXFARO_TOKEN`)** — feed/carousel visual generation attached on publish; prompt fallback if unset.
- **Custom Poster (`INSTAGRAM_SKILLS_CUSTOM_POSTER`)** — set as a trusted shell env var (ignored in `.env`) to run a custom publishing script.
