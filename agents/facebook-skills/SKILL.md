---
name: facebook-skills
description: >-
  Plan, write posts and engagement replies, humanize, optimize Pages, and schedule Facebook content using the 8-skill Facebook Agent (`d:\Projects\Agents\agents\facebook-skills`). Works in draft-only mode with zero keys, or connects Publora, Apify, and Pixfaro in the active workspace.
---

# Facebook Marketing Agent (`d:\Projects\Agents\agents\facebook-skills`)

## Paths
- **Agent Profile**: `d:\Projects\Agents\agents\facebook-skills\AGENT.md`
- **Repository Root (`$B`)**: `d:\Projects\Agents\agents\facebook-skills\repo`
- **Python Binary**: `d:\Projects\Agents\agents\facebook-skills\.venv\Scripts\python.exe`
- **Env Template**: `$B\.env.example`

## 8 Sub-Skills (`$B\skills\`)
`fb-audience-insights`, `fb-content-planner`, `fb-engagement-drafter`, `fb-hook-extractor`, `fb-humanizer`, `fb-page-optimizer`, `fb-post-writer`, `fb-repurposer`.

## Execution Workflow (From Any Active Workspace)
1. Read `AGENT.md`, `$B\skills\<sub-skill>\SKILL.md`, and `$B\references\operating-rules.md`.
2. Run Python helpers with `$env:PYTHONPATH = "d:\Projects\Agents\agents\facebook-skills\repo"` inside the active project workspace:
   ```powershell
   $py = "d:\Projects\Agents\agents\facebook-skills\.venv\Scripts\python.exe"
   $env:PYTHONPATH = "d:\Projects\Agents\agents\facebook-skills\repo"
   & $py -c "from lib import parse_facebook_url; print(parse_facebook_url('<URL>'))"
   & $py "d:\Projects\Agents\agents\facebook-skills\repo\scripts\memory.py" where
   ```
3. **Never publish or schedule without explicit user approval.**

## Optional Integrations for External Project Folders
No API keys are configured in `d:\Projects\Agents\`. In external workspaces, add optional keys in `<active_workspace>\.env` (see `$B\.env.example`):
- **Publora (`PUBLORA_API_KEY`, `FACEBOOK_PLATFORM_ID`)** — Page publishing & scheduling on approval; copy-paste fallback if unset.
- **Apify (`APIFY_TOKEN`)** — cookie-free Facebook post/comment reading (`ApifyClient`); pasted-text fallback if unset.
- **Pixfaro (`PIXFARO_TOKEN`)** — visual generation attached on publish; prompt fallback if unset.
- **Custom Poster (`FB_SKILLS_CUSTOM_POSTER`)** — trusted shell env var (ignored in `.env`) to run a custom publishing script.
