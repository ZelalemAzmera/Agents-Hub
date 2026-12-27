---
name: linkedin-skills
description: >-
  Plan, interview, write, humanize, audit, schedule, and analyze LinkedIn posts, comments, threads, and profiles using the 12-skill LinkedIn Marketing Agent (`d:\Projects\Agents\agents\linkedin-skills`). Works immediately in draft-only mode with zero keys, or connects Publora, Apify (no-cookie reading), Pixfaro, and AI detectors when configured in the active workspace.
---

# LinkedIn Marketing & Operations Agent (`d:\Projects\Agents\agents\linkedin-skills`)

## Paths
- **Agent Profile**: `d:\Projects\Agents\agents\linkedin-skills\AGENT.md`
- **Repository Root (`$B`)**: `d:\Projects\Agents\agents\linkedin-skills\repo`
- **Python Binary**: `d:\Projects\Agents\agents\linkedin-skills\.venv\Scripts\python.exe`
- **Core Rules & References**: `$B\references\operating-rules.md`, `voice-rules.md`, `precedence.md`, `untrusted-content.md`, `memory.md`, `hook-formulas.md`, `founder-topics.md`, `algorithm-heuristics.md`
- **Env Template**: `$B\.env.example` & `$B\skills\linkedin-humanizer\scripts\detectors.env.example`

## 12 Sub-Skills (`$B\skills\`)
- **Drafting & Planning**: `linkedin-post-writer`, `linkedin-comment-drafter`, `linkedin-reply-handler`, `linkedin-content-planner`, `linkedin-repurposer`, `linkedin-interviewer`
- **Audit & Voice**: `linkedin-humanizer` (+ 9 sub-skills), `linkedin-hook-extractor`, `linkedin-profile-optimizer`
- **Analytics & Team**: `linkedin-thread-monitor`, `linkedin-engager-analytics`, `linkedin-employee-advocacy`

## Execution Workflow (From Any Active Workspace)
1. Read `AGENT.md` and the specific target sub-skill at `$B\skills\<sub-skill>\SKILL.md` plus `$B\references\operating-rules.md`.
2. Execute Python helpers with `$env:PYTHONPATH = "d:\Projects\Agents\agents\linkedin-skills\repo"` inside the **active project workspace** so `.env` and `./linkedin-memory/` resolve to the user's current project:
   ```powershell
   $py = "d:\Projects\Agents\agents\linkedin-skills\.venv\Scripts\python.exe"
   $env:PYTHONPATH = "d:\Projects\Agents\agents\linkedin-skills\repo"

   # Parse a LinkedIn URL
   & $py -c "from lib import parse_linkedin_url; print(parse_linkedin_url('<URL>'))"

   # Read a post (requires APIFY_TOKEN in active workspace .env; returns None otherwise)
   & $py -c "import lib; print(lib.fetch_post('<URL>'))"

   # Publish ONLY after explicit user approval (uses PUBLORA_API_KEY + LINKEDIN_PLATFORM_ID, else returns copy-paste block)
   & $py -c "import lib; print(lib.publish(kind='post', draft_text=open('draft.txt', encoding='utf-8').read(), target_url='https://www.linkedin.com/feed/'))"

   # Locate author memory in active workspace
   & $py "d:\Projects\Agents\agents\linkedin-skills\repo\scripts\memory.py" where
   ```
3. **Never publish, comment, react, or schedule without explicit user approval.**

## Optional Integrations for External Project Folders
No API keys are stored in `d:\Projects\Agents\`. When working in another workspace and the user wants automated reading, publishing, images, or live AI detection, instruct them to set the relevant optional variables in that workspace's `.env` (or trusted shell):
- **Publora (`PUBLORA_API_KEY`, `LINKEDIN_PLATFORM_ID`)** — automated publishing/scheduling on approval (15 posts/mo free tier); falls back to copy-paste if unset.
- **Apify (`APIFY_TOKEN`)** — fetches LinkedIn posts, comments, and engagers without LinkedIn cookies (`$5/mo` free tier); falls back to asking the user to paste text if unset.
- **Pixfaro (`PIXFARO_TOKEN`)** — generates feed images, carousels, and quote-cards for posts; falls back to drafting image prompts if unset.
- **5 AI Detectors (`detectors.env`)** — `GPTZERO_API_KEY`, `ORIGINALITY_API_KEY`, `ZEROGPT_API_KEY`, `SAPLING_API_KEY`, `COPYLEAKS_API_KEY` + `COPYLEAKS_EMAIL` for `test_detectors.py` (`--demo` runs offline without keys).
- **Custom Poster (`LINKEDIN_SKILLS_CUSTOM_POSTER`)** — set as a shell environment variable (ignored in `.env` by design) to override publishing with a custom script.
