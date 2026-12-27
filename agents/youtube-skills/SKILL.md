---
name: youtube-skills
description: >-
  Optimize YouTube titles, thumbnails, hooks, descriptions, community posts, and channel strategy using the 9-skill YouTube Agent (`d:\Projects\Agents\agents\youtube-skills`). Works in draft-only mode with zero keys, or connects Publora, YouTube Data API v3 (`YOUTUBE_API_KEY`), and Pixfaro in the active workspace.
---

# YouTube Growth & Content Agent (`d:\Projects\Agents\agents\youtube-skills`)

## Paths
- **Agent Profile**: `d:\Projects\Agents\agents\youtube-skills\AGENT.md`
- **Repository Root (`$B`)**: `d:\Projects\Agents\agents\youtube-skills\repo`
- **Python Binary**: `d:\Projects\Agents\agents\youtube-skills\.venv\Scripts\python.exe`
- **Env Template**: `$B\.env.example`

## 9 Sub-Skills (`$B\skills\`)
`yt-audience-insights`, `yt-channel-optimizer`, `yt-community-post-writer`, `yt-content-planner`, `yt-description-writer`, `yt-hook-scripter`, `yt-repurposer`, `yt-thumbnail-brief`, `yt-title-optimizer`.

## Execution Workflow (From Any Active Workspace)
1. Read `AGENT.md`, `$B\skills\<sub-skill>\SKILL.md`, and `$B\references\operating-rules.md`.
2. Run Python helpers with `$env:PYTHONPATH = "d:\Projects\Agents\agents\youtube-skills\repo"` inside the active project workspace:
   ```powershell
   $py = "d:\Projects\Agents\agents\youtube-skills\.venv\Scripts\python.exe"
   $env:PYTHONPATH = "d:\Projects\Agents\agents\youtube-skills\repo"
   & $py -c "from lib import parse_youtube_url; print(parse_youtube_url('<URL>'))"
   & $py "d:\Projects\Agents\agents\youtube-skills\repo\scripts\memory.py" where
   ```
3. **Never upload, publish, or schedule without explicit user approval.**

## Optional Integrations for External Project Folders
No API keys are configured in `d:\Projects\Agents\`. In external workspaces, add optional keys in `<active_workspace>\.env` (see `$B\.env.example`):
- **Publora (`PUBLORA_API_KEY`, `YOUTUBE_PLATFORM_ID`)** — scheduling & publishing on approval; copy-paste fallback if unset.
- **YouTube Data API v3 (`YOUTUBE_API_KEY`)** — reads live channel metadata & comments (`YouTubeClient`); pasted-text fallback if unset.
- **Pixfaro (`PIXFARO_TOKEN`)** — thumbnail & visual generation attached on publish; prompt fallback if unset.
- **Custom Uploader (`YOUTUBE_SKILLS_CUSTOM_POSTER`)** — trusted shell env var (ignored in `.env`) to override uploading with a custom script.
