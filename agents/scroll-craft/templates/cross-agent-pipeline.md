# Creative Cross-Agent Quality Pipeline (`scroll-craft` + Agents Hub)

Use this multi-stage workflow when building a high-converting interactive landing page from **any external project workspace** (choose **`scroll-craft`** for kinetic/video scrollytelling or **`taste-skill` `v2.5.1`** for editorial/SaaS/product/place company sites — see `d:\Projects\Agents\agents\taste-skill\templates\cross-agent-pipeline.md` and `d:\Projects\Agents\agents\ui-ux-pro-max\templates\cross-agent-pipeline.md`):

## Stage 0 — Design System & Visual Tokens (`ui-ux-pro-max`)
1. Generate `design-system/<slug>/MASTER.md`, CSS/W3C tokens (`tokens.css` / `tokens.json`), and `preview.html`:
   ```powershell
   python "d:\Projects\Agents\agents\ui-ux-pro-max\skills\ui-ux-pro-max\scripts\search.py" "<product industry keywords>" --design-system --tokens css --persist --preview -p "<BrandName>" --output-dir "."
   ```
2. Map `MASTER.md` + `tokens.css` directly into `<active_project>/brand-kit.md` (Six-Role Palette, Typography Floor, and UX Anti-Patterns → Hard Forbids).

## Stage 1 — Search Intent, Positioning & Copy Architecture (`open-seo` / `seo-frameworks` + `agent-reach`)
1. Use `open-seo` (live DataForSEO/SERP/competitor insights) or `seo-frameworks` (`aaron-he-zhu-seo-geo` / `thesmokedev-geo-skills`) to lock the primary search intent, H1/H2 hierarchy, schema markup (`JSON-LD`), and `llms.txt` targets.
2. Optionally run `agent-reach` to inspect competitor positioning, social proof phrasing, or real product references.
3. Copy `templates/brand-kit.template.md` into `<active_project>/brand-kit.md` and lock verified brand claims + hard forbids.

## Stage 2 — Precision Prompt Engineering (`skills/prompt-master` via `skills-hub`)
1. Load `d:\Projects\Agents\skills\prompt-master\SKILL.md` to craft and token-audit:
   - `kie.mjs` photoreal still/video prompts (paired strictly with `references/hero-depth.md` + `references/worlds.md`: separate background/subject/foreground depth planes, shared contact anchors, zero baked-in text).
   - Structured section copy & micro-interactions matching `BRIEF.md` and the single engineered emotional peak.

## Stage 3 — Scroll-Craft Build, Encoding & Visual Verification (`scroll-craft`)
1. Run preflight & init project workspace:
   ```powershell
   node "d:\Projects\Agents\agents\scroll-craft\scripts\doctor.mjs" --probe
   node "d:\Projects\Agents\agents\scroll-craft\scripts\workspace.mjs" --ensure
   ```
2. Generate assets (`kie.mjs`) or encode supplied footage (`scripts/encode.ps1 <in.mp4> <out.mp4> desktop|mobile`) cleanly on Windows via Git Bash.
3. Build semantic HTML (`engine/scrollcraft.js` + `engine/scrollcraft.css`), serve via `serve.mjs`, run headless Playwright desktop/mobile/`--reduced-motion` captures (`shoot.mjs` + `worldflight-assert.mjs`), run `taste-skill` copy/browser gates (`run_taste.ps1 copy-lint` / `consistency` / `gate`) plus the 6-viewport WCAG/layout audit (`node "d:\Projects\Agents\agents\ui-ux-pro-max\scripts\design-audit.mjs" --url "http://localhost:4500" --out ".\audit-output"`), and run real-device Wi-Fi verification via `scripts/mobile_test.ps1 -Root <build_dir> -DeployDiag`.
4. Log the build row into `<project>/scrollcraft/FINGERPRINTS.md`.

## Stage 4 — Pre-Launch Security & Header Audit (`strix`)
1. Audit the built static bundle + any backend forms/APIs with `strix`:
   ```powershell
   & "d:\Projects\Agents\agents\strix\.venv\Scripts\python.exe" "d:\Projects\Agents\agents\strix\scripts\strix_fallback.py" -n -t "<build_or_preview_url>" --scan-mode quick --max-budget 5
   ```
   *(Or use `strix cloud scans start` if Docker is stopped.)* Fix any XSS, third-party script exposure, form validation, or missing CSP/header issues.

## Stage 5 — Brand Voiceover & Social Launch (`omnivoice` + Social Suite)
1. Optionally synthesize brand voiceovers/teasers via `omnivoice`.
2. Repurpose launch copy, screenshots, and video hooks across `linkedin-skills`, `x-skills`, `instagram-skills`, `youtube-skills`, `tiktok-skills`, `threads-skills`, and `facebook-skills` (draft-ready by default, or automated with active-workspace `.env` keys).
