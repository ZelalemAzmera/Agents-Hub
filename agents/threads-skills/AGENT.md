# Threads Skills — Threads Marketing & Content Agent (`threads-skills`)

- **Agent ID**: `threads-skills`
- **Classification**: **Agent** *(promoted from Category (b) skill pack + Python API/memory engine by user decision)*
- **Location**: `d:\Projects\Agents\agents\threads-skills\`
- **Source Repository**: `https://github.com/sergebulaev/threads-skills` (MIT License)
- **Repo Path**: `d:\Projects\Agents\agents\threads-skills\repo\`
- **Python Runtime**: `d:\Projects\Agents\agents\threads-skills\.venv\Scripts\python.exe`

## Capabilities & 8 Sub-Skills (`repo\skills\`)
1. `threads-post-writer` — Conversational Threads posts & multi-post threads
2. `threads-reply-drafter` — Discussion replies & community engagement
3. `threads-humanizer` — Strips AI tells for authentic conversational voice
4. `threads-hook-extractor` — Extracts hook formulas from performing Threads posts
5. `threads-content-planner` — Weekly Threads schedule & topic pillars
6. `threads-audience-insights` — Engager & reply pattern analysis
7. `threads-profile-optimizer` — Bio & pinned thread positioning
8. `threads-repurposer` — Adapts X posts, IG captions, LinkedIn posts, or articles for Threads

## Core Rules & Safety
- **Approve-Before-Publish (Zero Exceptions)**: Always follow `repo\references\operating-rules.md` — parse URLs via `lib.parse_threads_url`, draft first, and **never** publish/schedule until explicit user approval.
- **Draft-Only Mode Always Works**: Delivers copy-paste ready posts/replies with zero keys.
- **Per-Workspace Memory**: Lives in `./threads-memory/` inside the active workspace (or `THREADS_MEMORY_DIR`).

## External Workspace Optional Integrations (Skipped in `d:\Projects\Agents`)
1. **Publora (`PUBLORA_API_KEY` + `THREADS_PLATFORM_ID`)**: Publishing & scheduling on approval. Put in `<active_workspace>\.env`.
2. **Apify (`APIFY_TOKEN`)**: Cookie-free reading of Threads posts/replies (`$5/month` free tier). Pasted-text fallback if unset.
3. **Pixfaro (`PIXFARO_TOKEN`)**: Visual image attachments on publish. Prompt fallback if unset.
4. **Custom Poster Env (`THREADS_SKILLS_CUSTOM_POSTER`)**: Trusted shell env var (ignored inside `.env` files) for a custom posting script.

## Cross-Agent & Skill Collaboration
- Pair with `x-skills`, `instagram-skills`, `linkedin-skills`, and `skills/prompt-master`.
