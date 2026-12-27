---
name: threads-skills
description: >-
  Plan, write posts and replies, humanize, extract hooks, audit profiles, and schedule Meta Threads content using the 8-skill Threads Agent (`d:\Projects\Agents\agents\threads-skills`). Works in draft-only mode with zero keys, or connects Publora, Apify, and Pixfaro in the active workspace.
---

# Threads Marketing Agent (`d:\Projects\Agents\agents\threads-skills`)

## Paths
- **Agent Profile**: `d:\Projects\Agents\agents\threads-skills\AGENT.md`
- **Repository Root (`$B`)**: `d:\Projects\Agents\agents\threads-skills\repo`
- **Python Binary**: `d:\Projects\Agents\agents\threads-skills\.venv\Scripts\python.exe`
- **Env Template**: `$B\.env.example`

## 8 Sub-Skills (`$B\skills\`)
`threads-audience-insights`, `threads-content-planner`, `threads-hook-extractor`, `threads-humanizer`, `threads-post-writer`, `threads-profile-optimizer`, `threads-reply-drafter`, `threads-repurposer`.

## Execution Workflow (From Any Active Workspace)
1. Read `AGENT.md`, `$B\skills\<sub-skill>\SKILL.md`, and `$B\references\operating-rules.md`.
2. Run Python helpers with `$env:PYTHONPATH = "d:\Projects\Agents\agents\threads-skills\repo"` inside the active project workspace:
   ```powershell
   $py = "d:\Projects\Agents\agents\threads-skills\.venv\Scripts\python.exe"
   $env:PYTHONPATH = "d:\Projects\Agents\agents\threads-skills\repo"
   & $py -c "from lib import parse_threads_url; print(parse_threads_url('<URL>'))"
   & $py "d:\Projects\Agents\agents\threads-skills\repo\scripts\memory.py" where
   ```
3. **Never publish or schedule without explicit user approval.**

## Optional Integrations for External Project Folders
No API keys are configured in `d:\Projects\Agents\`. In external workspaces, add optional keys in `<active_workspace>\.env` (see `$B\.env.example`):
- **Publora (`PUBLORA_API_KEY`, `THREADS_PLATFORM_ID`)** — publishing & scheduling on approval; copy-paste fallback if unset.
- **Apify (`APIFY_TOKEN`)** — cookie-free Threads reading (`ApifyClient`); pasted-text fallback if unset.
- **Pixfaro (`PIXFARO_TOKEN`)** — visual generation attached on publish; prompt fallback if unset.
- **Custom Poster (`THREADS_SKILLS_CUSTOM_POSTER`)** — trusted shell env var (ignored in `.env`) to run a custom publishing script.
