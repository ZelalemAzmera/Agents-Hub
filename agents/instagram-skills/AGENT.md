# Instagram Skills — Instagram Marketing & Content Agent (`instagram-skills`)

- **Agent ID**: `instagram-skills`
- **Classification**: **Agent** *(promoted from Category (b) skill pack + Python API/memory engine by user decision)*
- **Location**: `d:\Projects\Agents\agents\instagram-skills\`
- **Source Repository**: `https://github.com/sergebulaev/instagram-skills` (MIT License)
- **Repo Path**: `d:\Projects\Agents\agents\instagram-skills\repo\`
- **Python Runtime**: `d:\Projects\Agents\agents\instagram-skills\.venv\Scripts\python.exe`

## Capabilities & 9 Sub-Skills (`repo\skills\`)
1. `ig-caption-writer` — High-engagement Instagram captions
2. `ig-carousel-planner` — Slide-by-slide carousel planning & narrative arcs
3. `ig-content-planner` — Weekly Instagram content mix (Reels, Carousels, Posts)
4. `ig-hashtag-strategist` — Niche hashtag & discovery keyword sets
5. `ig-hook-extractor` — Extracts opening hooks from top-performing IG posts/Reels
6. `ig-humanizer` — Removes AI phrasing tells for natural IG captions
7. `ig-audience-insights` — Audience & commenter segmentation
8. `ig-profile-optimizer` — Bio, link, highlights, and grid positioning audit
9. `ig-repurposer` — Adapts threads, blogs, videos, or posts into IG captions/carousels

## Core Rules & Safety
- **Approve-Before-Publish (Zero Exceptions)**: Always follow `repo\references\operating-rules.md` — parse URLs via `lib.parse_instagram_url`, draft first, and **never** publish/schedule until explicit user approval.
- **Draft-Only Mode Always Works**: Delivers complete copy-paste captions, carousel slide scripts, and visual briefs with zero keys.
- **Per-Workspace Memory**: Author files live in `./instagram-memory/` inside the active workspace (or `INSTAGRAM_MEMORY_DIR`).

## External Workspace Optional Integrations (Skipped in `d:\Projects\Agents`)
1. **Publora (`PUBLORA_API_KEY` + `INSTAGRAM_PLATFORM_ID`)**: Publishing & scheduling on approval (`15 posts/month` free tier). Put in `<active_workspace>\.env`.
2. **Apify (`APIFY_TOKEN`)**: Cookie-free reading of Instagram posts/comments/engagers (`$5/month` free tier). Falls back to pasted text if unset.
3. **Pixfaro (`PIXFARO_TOKEN`)**: Generates feed visuals & carousel slide assets (`illustrate`/`refine`) attached on publish. Drafts visual prompts if unset.
4. **Custom Poster Env (`INSTAGRAM_SKILLS_CUSTOM_POSTER`)**: Trusted shell env var (ignored inside `.env` files) for a custom Python posting script.

## Cross-Agent & Skill Collaboration
- Pair with `skills/prompt-master` (image/Midjourney prompts + hooks), `tiktok-skills` / `youtube-skills` (short-video cross-posting), `linkedin-skills`, and `omnivoice` (Reels voiceover audio).
