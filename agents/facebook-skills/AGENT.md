# Facebook Skills — Facebook Marketing & Page Operations Agent (`facebook-skills`)

- **Agent ID**: `facebook-skills`
- **Classification**: **Agent** *(promoted from Category (b) skill pack + Python API/memory engine by user decision)*
- **Location**: `d:\Projects\Agents\agents\facebook-skills\`
- **Source Repository**: `https://github.com/sergebulaev/facebook-skills` (MIT License)
- **Repo Path**: `d:\Projects\Agents\agents\facebook-skills\repo\`
- **Python Runtime**: `d:\Projects\Agents\agents\facebook-skills\.venv\Scripts\python.exe`

## Capabilities & 8 Sub-Skills (`repo\skills\`)
1. `fb-post-writer` — Organic Facebook Page/Group posts & storytelling
2. `fb-engagement-drafter` — Comment replies & community prompts
3. `fb-humanizer` — Strips AI tells for authentic Facebook voice
4. `fb-hook-extractor` — Reverse-engineers opening hooks from performing posts
5. `fb-content-planner` — Weekly Page/Group content schedule
6. `fb-audience-insights` — Commenter & engager segmentation
7. `fb-page-optimizer` — Page About, CTA, cover, pinned post, and trust audit
8. `fb-repurposer` — Adapts videos, blogs, IG, or LinkedIn posts for Facebook

## Core Rules & Safety
- **Approve-Before-Publish (Zero Exceptions)**: Always follow `repo\references\operating-rules.md` — parse URLs via `lib.parse_facebook_url`, draft first, and **never** publish/schedule until explicit user approval.
- **Draft-Only Mode Always Works**: Produces complete copy-paste posts, engagement replies, and Page audits with zero keys.
- **Per-Workspace Memory**: Lives in `./facebook-memory/` inside the active workspace (or `FACEBOOK_MEMORY_DIR`).

## External Workspace Optional Integrations (Skipped in `d:\Projects\Agents`)
1. **Publora (`PUBLORA_API_KEY` + `FACEBOOK_PLATFORM_ID`)**: Page publishing & scheduling on approval. Put in `<active_workspace>\.env`.
2. **Apify (`APIFY_TOKEN`)**: Cookie-free reading of Facebook posts/comments (`$5/month` free tier). Pasted-text fallback if unset.
3. **Pixfaro (`PIXFARO_TOKEN`)**: Feed visual assets attached on publish. Prompt fallback if unset.
4. **Custom Poster Env (`FB_SKILLS_CUSTOM_POSTER`)**: Trusted shell env var (ignored inside `.env` files — note `FB_`, not `FACEBOOK_`) for a custom posting script.

## Cross-Agent & Skill Collaboration
- Pair with `agent-reach` (Facebook public reading when configured), `instagram-skills`, `linkedin-skills`, `skills/prompt-master`, and `open-seo`.
