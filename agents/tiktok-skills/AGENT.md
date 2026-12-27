# TikTok Skills — TikTok Growth & Short-Video Agent (`tiktok-skills`)

- **Agent ID**: `tiktok-skills`
- **Classification**: **Agent** *(promoted from Category (b) skill pack + Python API/memory engine by user decision)*
- **Location**: `d:\Projects\Agents\agents\tiktok-skills\`
- **Source Repository**: `https://github.com/sergebulaev/tiktok-skills` (MIT License)
- **Repo Path**: `d:\Projects\Agents\agents\tiktok-skills\repo\`
- **Python Runtime**: `d:\Projects\Agents\agents\tiktok-skills\.venv\Scripts\python.exe`

## Capabilities & 8 Sub-Skills (`repo\skills\`)
1. `tt-hook-scripter` — Spoken & visual first-3-second TikTok hooks
2. `tt-caption-writer` — Search-optimized captions & keywords
3. `tt-trend-mapper` — Formats & adapts trending sounds/patterns to your niche
4. `tt-humanizer` — Keeps scripts & captions natural without AI phrasing
5. `tt-content-planner` — Short-form video cadence & series planning
6. `tt-audience-insights` — Commenter & viewer pattern analysis
7. `tt-profile-optimizer` — Bio, link-in-bio & pinned video strategy
8. `tt-repurposer` — Adapts podcasts, YT videos, threads, or posts into TikToks

## Core Rules & Safety
- **Approve-Before-Publish (Zero Exceptions)**: Always follow `repo\references\operating-rules.md` — parse URLs via `lib.parse_tiktok_url`, draft first, and **never** publish/schedule until explicit user approval.
- **Draft-Only Mode Always Works**: Complete scripts, hooks, shot beats, and captions require zero API keys.
- **Per-Workspace Memory**: Lives in `./tiktok-memory/` inside the active workspace (or `TIKTOK_MEMORY_DIR`).

## External Workspace Optional Integrations (Skipped in `d:\Projects\Agents`)
1. **Publora (`PUBLORA_API_KEY` + `TIKTOK_PLATFORM_ID`)**: Publishing & scheduling on approval. Put in `<active_workspace>\.env`.
2. **Apify (`APIFY_TOKEN`)**: Cookie-free reading of TikTok posts/comments (`$5/month` free tier). Pasted-text fallback if unset.
3. **Pixfaro (`PIXFARO_TOKEN`)**: Visual assets/covers attached on publish. Prompt fallback if unset.
4. **Custom Poster Env (`TIKTOK_SKILLS_CUSTOM_POSTER`)**: Trusted shell env var (ignored inside `.env` files) for a custom publishing script.

## Cross-Agent & Skill Collaboration
- Pair with `omnivoice` (voiceover/narration audio for videos), `skills/prompt-master`, `youtube-skills`, and `instagram-skills`.
