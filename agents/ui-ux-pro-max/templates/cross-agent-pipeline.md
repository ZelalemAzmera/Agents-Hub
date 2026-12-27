# Cross-Agent Design Multiplier Pipeline (`ui-ux-pro-max` + Hub)

Use this 6-stage quality-multiplying pipeline when designing and shipping a brand website or web app from **any active project workspace**:

## Stage 1 — Design System, Tokens & Brand Identity (`ui-ux-pro-max`)
1. Generate the persistent design system, tokens (`tokens.json` + `tokens.css`), and interactive preview:
   ```powershell
   python "d:\Projects\Agents\agents\ui-ux-pro-max\skills\ui-ux-pro-max\scripts\search.py" "<product industry keywords>" --design-system --tokens css --persist --preview -p "<BrandName>" --output-dir "." --force
   ```
   - Also run `--tokens dtcg` if syncing W3C tokens with Figma/Tailwind.
   - Use sibling sub-skills in `d:\Projects\Agents\agents\ui-ux-pro-max\skills\` as needed: `brand` (voice/guidelines), `design` (logos/CIP/icons), `design-system` (3-layer tokens), `banner-design` (heroes/social covers), `slides` (HTML decks), and `ui-styling` + `shadcn` MCP (accessible React/Tailwind primitives).

## Stage 2 — Search Intent & Copy Architecture (`open-seo` / `seo-frameworks`)
1. Lock primary search intent, title/meta tags, H1/H2 structure, JSON-LD schema, and `llms.txt` using `open-seo` (live MCP) or `seo-frameworks` (84 offline GEO/SEO playbooks).

## Stage 3 — Scroll-Craft Brand Kit Bridge & Prompt Engineering (`scroll-craft` + `prompt-master`)
1. Copy `d:\Projects\Agents\agents\scroll-craft\templates\brand-kit.template.md` to `./brand-kit.md`.
2. Populate `./brand-kit.md` directly from `design-system/<slug>/MASTER.md` and `tokens.css`:
   - `MASTER.md` palette (`--color-background`, `--color-card`, `--color-foreground`, `--color-muted-foreground`, `--color-border`, `--color-accent`) → Brand Kit **Six-Role Palette**
   - `MASTER.md` font pairing → Brand Kit **Typography Floor**
   - `MASTER.md` anti-patterns + UX rules → Brand Kit **Hard Forbids**
3. Use `d:\Projects\Agents\skills\prompt-master\SKILL.md` to optimize `kie.mjs` hero/video generation prompts (`references/hero-depth.md` + `references/worlds.md`) and UI micro-copy before spending `kie.ai` credits.

## Stage 4 — Build & Combined Verification Gate (`taste-skill` / `scroll-craft` + `emil-skills` + `design-audit.mjs`)
1. Choose the build path by brief (see `d:\Projects\Agents\agents\taste-skill\templates\cross-agent-pipeline.md`):
   - **`taste-skill` (`v2.5.1`)**: Best for standard/editorial/SaaS/product/place company sites (`run_taste.ps1 start deal` + `gate --start`).
   - **`scroll-craft`**: Best for bespoke video-scrubbed, layered depth-hero scrollytelling.
   - Or combine `shadcn` + `@21st-dev/magic` MCPs with `d:\Projects\Agents\skills\emil-skills\` (`animate`, `choreograph`, `gestures`, `emil-design-eng`, `mobile-native`) for easing, interruptible motion physics, and tactile polish.
2. Run combined verification gates:
   - `taste-skill`: `run_taste.ps1 copy-lint index.html`, `consistency index.html`, and `gate index.html` (must hit `GATE: PASS`).
   - `ui-ux-pro-max` 6-viewport audit (`360/390/768/1024/1440/1920`, reusing `scroll-craft`'s `D:` `playwright-core`):
   ```powershell
   node "d:\Projects\Agents\agents\ui-ux-pro-max\scripts\design-audit.mjs" --url "http://localhost:3000" --out ".\audit-output"
   ```
3. Run `emil-skills` verification passes (`review-animations`, `interrupt-ui`, `break-ui`, `fix-layout-shift` via `node "d:\Projects\Agents\agents\ui-ux-pro-max\scripts\cls-audit.mjs" --url "http://localhost:3000" --label before`, then `--label after --compare`), fix all `HIGH`/`MEDIUM` findings, finish the 7-phase review in `references/design-review.md` alongside `scroll-craft`'s `shoot.mjs` + `mobile_test.ps1`, and finish with `emil-skills/skills/learn-taste` to persist style corrections into project `./DESIGN.md`.

## Stage 5 — Pre-Launch Security Scan (`strix`)
1. Audit the live/preview app and forms with `strix`:
   ```powershell
   & "d:\Projects\Agents\agents\strix\.venv\Scripts\python.exe" "d:\Projects\Agents\agents\strix\scripts\strix_fallback.py" -n -t "<preview_or_repo>" --scan-mode quick --max-budget 5
   ```

## Stage 6 — Voiceover & Omnichannel Launch (`omnivoice` + Social Suite)
1. Optionally synthesize hero video voiceovers via `omnivoice` and create launch posts/banners across `linkedin-skills`, `x-skills`, `instagram-skills`, `youtube-skills`, `tiktok-skills`, `threads-skills`, and `facebook-skills`.
