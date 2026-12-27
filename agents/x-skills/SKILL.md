---
name: x-skills
description: >-
  Plan, write, thread, humanize, reply, audit, and schedule X (Twitter) content using the 9-skill X Marketing Agent (`d:\Projects\Agents\agents\x-skills`). Works in draft-only mode with zero keys, or connects Publora, Apify, and Pixfaro when configured in the active workspace.
---

# X (Twitter) Marketing Agent (`d:\Projects\Agents\agents\x-skills`)

## Paths
- **Agent Profile**: `d:\Projects\Agents\agents\x-skills\AGENT.md`
- **Repository Root (`$B`)**: `d:\Projects\Agents\agents\x-skills\repo`
- **Python Binary**: `d:\Projects\Agents\agents\x-skills\.venv\Scripts\python.exe`
- **Env Template**: `$B\.env.example`

## 9 Sub-Skills (`$B\skills\`)
`x-post-writer`, `x-thread-builder`, `x-reply-drafter`, `x-humanizer`, `x-hook-extractor`, `x-content-planner`, `x-audience-insights`, `x-profile-optimizer`, `x-repurposer`.

## Execution Workflow (From Any Active Workspace)
1. Read `AGENT.md`, `$B\skills\<sub-skill>\SKILL.md`, and `$B\references\operating-rules.md`.
2. Run Python helpers with `$env:PYTHONPATH = "d:\Projects\Agents\agents\x-skills\repo"` inside the active project workspace:
   ```powershell
   $py = "d:\Projects\Agents\agents\x-skills\.venv\Scripts\python.exe"
   $env:PYTHONPATH = "d:\Projects\Agents\agents\x-skills\repo"
   & $py -c "from lib import parse_x_url; print(parse_x_url('<URL>'))"
   & $py "d:\Projects\Agents\agents\x-skills\repo\scripts\memory.py" where
   ```
3. **Never publish or schedule without explicit user approval.**

## Optional Integrations for External Project Folders
No API keys are configured in `d:\Projects\Agents\`. In external workspaces, add optional keys in `<active_workspace>\.env` (see `$B\.env.example`):
- **Publora (`PUBLORA_API_KEY`, `X_PLATFORM_ID`)** — post/thread publishing & scheduling on approval; copy-paste fallback if unset.
- **Apify (`APIFY_TOKEN`)** — cookie-free X post/reply/engager reading (`ApifyClient`); copy-paste fallback if unset.
- **Pixfaro (`PIXFARO_TOKEN`)** — image/quote-card generation attached on publish; prompt fallback if unset.
- **Custom Poster (`X_SKILLS_CUSTOM_POSTER`)** — set as a trusted shell env var (ignored in `.env`) to run a custom publishing script.
