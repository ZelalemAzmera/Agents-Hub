# Cross-Agent Pipeline: Website → Launch Video → Social Distribution

Use this end-to-end pipeline from **any active project workspace** when moving from a built site/app to a launch video (`brag`) and multi-platform social rollout.

---

## Stage 1 — Build & Verify the Product Surface
1. **UI / Website Construction:**
   - Read `<workspace>/DESIGN.md` (bootstrap from `d:\Projects\Agents\skills\emil-skills\templates\DESIGN.template.md`).
   - Run the website pipeline in `d:\Projects\Agents\agents\taste-skill\templates\cross-agent-pipeline.md`:
     - **`taste-skill` (`v2.5.1`)** for company, SaaS/AI/devtool, product, hardware, service, or local place sites.
     - **`scroll-craft`** for kinetic video-scrubbed scrollytelling sites.
     - **`ui-ux-pro-max`** (`MASTER.md`, `tokens.css`/`tokens.json`, `shadcn`/`magic` MCPs) + **`emil-skills`** (`animate`, `choreograph`, `review-animations`, `cls-audit.mjs`) for component-driven apps.
   - *(Optional runtime captures)* If showcasing a live desktop/Electron/captured product flow, inspect or capture clean scenes via **`rea`** (`AgentEnv` / browser captures).
2. **Pre-Video SEO & Security Check:**
   - Lock crisp headline/value-prop copy with `open-seo` / `seo-frameworks`.
   - Run `strix` (`strix_fallback.py` or `strix cloud`) before shipping public preview URLs.
   - **Privacy hygiene:** Never expose real user/customer data, `.env` secrets, API keys, or internal URLs — use clean placeholder records in any captured UI.

---

## Stage 2 — Launch Video Production (`brag` on `D:`)
1. **Sharpen Hook & Angle (`skills/prompt-master`):**
   - Use `prompt-master` to refine the 2-second hook, tone preset (`default`, `polished`, `yc-parody`, `chaotic`, `deadpan`, `cinematic`, `app-store`), and final punchline grounded in the project's actual copy.
2. **Pick Aspect Ratios for Target Channels:**
   - `--format landscape` (`1920x1080`): Hero embed (`<video poster="brag.jpg">`), YouTube, X, LinkedIn, Product Hunt.
   - `--format vertical` (`1080x1920`): TikTok, Instagram Reels, YouTube Shorts (keep readable text inside `y: 250–1536` and clear of the right `140px`).
   - `--format square` (`1080x1080`): LinkedIn/Instagram feed cards.
3. **Music, SFX & Voiceover Choice:**
   - **Default Music + SFX:** Pick from `d:\Projects\Agents\agents\brag\skills\brag\assets\music\` (precomputed cue presets) and CC0 `assets\sfx\`, or analyze any custom track via:
     ```powershell
     powershell -NoProfile -ExecutionPolicy Bypass -File "d:\Projects\Agents\agents\brag\scripts\brag_run.ps1" analyze-cues ".\track.mp3" --output-json ".\cues.json" --output-md ".\cues.md"
     ```
   - **Option 1 — Integrated `/brag --voice` (Kokoro ONNX in `brag\.venv`):** Fast, CPU-friendly local narration managed through `brag_run.ps1`.
   - **Option 2 — Custom Voice Cloning / 600+ Languages (`omnivoice`):** Synthesize custom narration/voiceovers via `d:\Projects\Agents\agents\omnivoice\scripts\synthesize.py` cleanly in `<output-dir>/composition/assets/voice/` before running `check` and `render`.
4. **Validate, Render & Bake Frame-0 Poster:**
   - Run `brag_run.ps1 check` (WCAG contrast + layout gate), `brag_run.ps1 render --quality delivery --output ..\brag.mp4`, extract settled poster frame `brag.jpg` with `ffmpeg`, and bake it into frame 0 (in PowerShell replace `mv` with `Move-Item -Force brag.poster.mp4 brag.mp4`).

---

## Stage 3 — Social Distribution & Site Embed
1. **Launch Site Embed + Schema (`open-seo` / `seo-frameworks`):**
   - Embed `<video src="brag.mp4" poster="brag.jpg" ...>` on the site and add `VideoObject` JSON-LD metadata using the exact duration, `brag.jpg` thumbnail, and `share-copy.txt` summary.
2. **Social Suite Rollout (Draft-Ready Zero Keys, Optional Publora/Pixfaro/Apify per Workspace `.env`):**
   - **`x-skills`**: Launch post + multi-tweet thread anchored by `landscape` `brag.mp4` and concise `share-copy.txt`.
   - **`linkedin-skills`**: Founder/product narrative post using `landscape` or `square` `brag.mp4` with `brag.jpg` cover.
   - **`youtube-skills`**: Title/hook/SEO description for full video (`landscape`) and YouTube Shorts (`vertical`), using `brag.jpg` as custom thumbnail.
   - **`tiktok-skills` / `instagram-skills` / `threads-skills` / `facebook-skills`**: Distribute `vertical` / `square` cuts with platform-native hooks, captions, and Story Bank consistency.
