# YouTube Skills — YouTube Growth & Content Agent (`youtube-skills`)

- **Agent ID**: `youtube-skills`
- **Classification**: **Agent** *(promoted from Category (b) skill pack + Python API/memory engine by user decision)*
- **Location**: `d:\Projects\Agents\agents\youtube-skills\`
- **Source Repository**: `https://github.com/sergebulaev/youtube-skills` (MIT License)
- **Repo Path**: `d:\Projects\Agents\agents\youtube-skills\repo\`
- **Python Runtime**: `d:\Projects\Agents\agents\youtube-skills\.venv\Scripts\python.exe`

## Capabilities & 9 Sub-Skills (`repo\skills\`)
1. `yt-title-optimizer` — High-CTR YouTube titles & packaging ideas
2. `yt-thumbnail-brief` — Clickable thumbnail concepts & visual briefs
3. `yt-hook-scripter` — Opening 30-second retention hooks & script intros
4. `yt-description-writer` — SEO-rich video descriptions, timestamps & CTAs
5. `yt-community-post-writer` — Community tab polls, image posts & updates
6. `yt-content-planner` — Channel content calendar & topic pillars
7. `yt-audience-insights` — Comment & audience sentiment mining
8. `yt-channel-optimizer` — Channel bio, branding, playlists & positioning
9. `yt-repurposer` — Converts blogs, podcasts, X threads, or LinkedIn posts into YT formats (and vice versa)

## Core Rules & Safety
- **Approve-Before-Publish (Zero Exceptions)**: Always follow `repo\references\operating-rules.md` — parse URLs via `lib.parse_youtube_url`, draft first, and **never** upload/post/schedule until explicit user approval.
- **Draft-Only Mode Always Works**: Produces complete titles, descriptions, hooks, thumbnail briefs, and community posts with zero keys.
- **Per-Workspace Memory**: Author/channel memory lives in `./youtube-memory/` inside the active workspace (or `YOUTUBE_MEMORY_DIR`).

## External Workspace Optional Integrations (Skipped in `d:\Projects\Agents`)
1. **Publora (`PUBLORA_API_KEY` + `YOUTUBE_PLATFORM_ID`)**: Publishing & scheduling videos/community posts on approval. Put in `<active_workspace>\.env`.
2. **YouTube Data API v3 (`YOUTUBE_API_KEY`)**: Reading channel stats, video metadata, and comments directly via `lib.YouTubeClient` (unlike the other social packs, YouTube uses Google's official API key instead of Apify). Paste-text fallback if unset.
3. **Pixfaro (`PIXFARO_TOKEN`)**: Thumbnail / Community-post image asset generation attached on publish. Prompts only if unset.
4. **Custom Uploader Env (`YOUTUBE_SKILLS_CUSTOM_POSTER`)**: Trusted shell env var (ignored inside `.env` files) for your own upload script.

## Cross-Agent & Skill Collaboration
- Pair with `agent-reach` (YouTube subtitle/transcript extraction via `yt-dlp`), `open-seo` / `seo-frameworks` (video SEO keyword research), `skills/prompt-master` (thumbnail/title prompt refinement), `omnivoice` (voiceover narration), and `tiktok-skills` / `instagram-skills` (Shorts/Reels repurposing).
