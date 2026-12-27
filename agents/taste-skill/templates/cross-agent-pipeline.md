# Cross-Agent Website Design Multiplier (`taste-skill` + `scroll-craft` + Hub)

Use this routing & verification pipeline when building any public website or web app from **any active project workspace**:

## Step 0 — Taste Memory & Engine Selection
1. Read `<active_workspace>/DESIGN.md` if present (bootstrap from `d:\Projects\Agents\skills\emil-skills\templates\DESIGN.template.md`).
2. Choose the primary build engine by brief:
   - **`taste-skill` (`v2.5.1`)**: Best for **company, SaaS/AI/devtool, gaming, hardware, product, service, and local place sites** needing strict 1-section-per-screen structure, trade-weighted palette/font dealing (`start.mjs`), real Wikimedia/offline photographs (`photos.mjs`), real full-color brand icons (`icons.mjs`), and strict copy/browser gating (`copy-lint.mjs`, `consistency.mjs`, `gate.mjs`).
   - **`scroll-craft`**: Best for **kinetic, video-scrubbed, layered depth-hero scrollytelling** experiences.
   - *(Hybrid React/Next/App UI: combine `ui-ux-pro-max` tokens + `shadcn` / `magic` MCP components, then verify with `taste-skill` `copy-lint.mjs`/`consistency.mjs` or `ui-ux-pro-max` `design-audit.mjs` + `cls-audit.mjs`.)*

## Step 1 — SEO Positioning (`open-seo` / `seo-frameworks`)
- Lock target search intent, `<title>`/`<meta name="description">`, H1/H2 hierarchy, JSON-LD schema, and `llms.txt` before generating final section copy.

## Step 2 — Design System & Build (`taste-skill` via `scripts/run_taste.ps1`)
```powershell
$run = "d:\Projects\Agents\agents\taste-skill\scripts\run_taste.ps1"
powershell -ExecutionPolicy Bypass -File $run start deal --page <kind> --trade "<trade>"
powershell -ExecutionPolicy Bypass -File $run gate --start index.html --kind <kind>
```
- `run_taste.ps1` automatically injects `TASTE_SKILL_TMP` (`d:\Projects\Agents\agents\taste-skill\.tmp`) and `TASTE_SKILL_RECENT` (`d:\Projects\Agents\agents\taste-skill\.recent\recent.json`) so Chrome profiles stay off `C:` and palettes/photos never repeat across projects.
- For `emil-skills` craft polish (`animate`, `choreograph`, `emil-design-eng`, `mobile-native`), refine interactions without stripping `taste-skill`'s verified hover/motion system (`SKILL.md` House Rule 5).

## Step 3 — Combined Verification Gate (`gate.mjs` + `copy-lint.mjs` + `consistency.mjs` + `cls-audit.mjs`)
1. Run `taste-skill`'s full browser, layout, copy, performance, and finish gate:
   ```powershell
   powershell -ExecutionPolicy Bypass -File $run copy-lint index.html
   powershell -ExecutionPolicy Bypass -File $run perf index.html
   powershell -ExecutionPolicy Bypass -File $run shoot index.html
   powershell -ExecutionPolicy Bypass -File $run gate index.html
   ```
2. For dynamic apps / slow-network visual verification, also run `ui-ux-pro-max`'s 6-viewport WCAG audit (`design-audit.mjs`) and `emil-skills` Slow-4G CLS comparison (`cls-audit.mjs --label before` → `--label after --compare`).

## Step 4 — Security Gate & Session Taste Capture (`strix` + `learn-taste`)
1. Run `strix` (`strix_fallback.py` or `strix cloud`) on the preview URL/repo before launch.
2. Run `emil-skills/skills/learn-taste` after user review feedback to persist new rules into `./DESIGN.md`.
