# UI/UX Pro Max Design & Review Agent

- **Agent ID**: `ui-ux-pro-max`
- **Location**: `d:\Projects\Agents\agents\ui-ux-pro-max\`
- **Source Repo**: `https://github.com/nextlevelbuilder/ui-ux-pro-max-skill` (`v2.5.0`)
- **Exposure**: Global across all workspaces via `agents-hub`

## Role & Capabilities
End-to-end UI/UX intelligence, design-system engineering, brand/presentation/banner asset design, component styling, and 6-viewport Playwright WCAG visual auditing:
1. **Searchable Design Intelligence (`skills/ui-ux-pro-max`)**:
   - Local BM25 search & Design-System Generator across **80 searchable styles (51 active)**, **194 product palettes & reasoning profiles**, **74 font pairings**, **1,934 Google Fonts**, **105 curated icons (+1,512 Phosphor)**, **141 UX guidelines**, **20 GSAP motion presets**, **25 chart types**, and **23 stacks** (`1,346` stack guidelines).
   - Generates `design-system/<slug>/MASTER.md` + `--page` overrides, `--tokens dtcg|css`, `--variance`/`--motion`/`--density` dials, RTL checks (`--rtl`), and live `preview.html` (`--preview`) **100% offline with zero API keys**.
2. **6 Specialized Sibling Sub-Skills (`skills/`)**:
   - `brand` — brand voice, messaging, palette extraction, token sync (`brand/scripts/*.cjs`)
   - `design` — unified brand/CIP/logo/icon/slide/banner/social photo router (`design/scripts/*`)
   - `design-system` — 3-layer tokens (primitive → semantic → component), slides & validators
   - `banner-design` — social, ad, website hero, and print banner art direction
   - `slides` — Chart.js strategic HTML pitch/presentation decks
   - `ui-styling` — `shadcn/ui` + Tailwind CSS accessible UI patterns & helpers
3. **Visual Audit & CLS Review Stack (`scripts/` + `references/`)**:
   - `scripts/design-audit.mjs` runs automated headless 6-viewport (`360/390/768/1024/1440/1920`) screenshot + heuristic WCAG/layout audits (horizontal overflow, `img` width/height & `alt`, <44px mobile tap targets, visible focus rings, accessible names, heading hierarchy, viewport/lang meta, approximate text contrast, and console errors) — reusing `scroll-craft`'s `D:` `playwright-core` and installed Chrome/Edge with zero duplicate downloads.
   - `scripts/cls-audit.mjs` (`emil-skills/fix-layout-shift` Phases 2 & 6) runs Slow-4G CDP throttled (`390x844` mobile + `1440x900` desktop) CLS measurements with Playwright `ffmpeg-1013` stored on `D:` (`.pw-browsers\`), red flash bounding boxes, and `--compare` side-by-side `.mp4` generation via system `ffmpeg`.
   - `references/design-review.md` & `references/design-plan.md` guide full 7-phase live visual inspection; check `./DESIGN.md` in any workspace (`skills/emil-skills/templates/DESIGN.template.md`) before changing UI.
4. **Connected & Optional MCPs / API Keys**:
   - **`shadcn` MCP (Enabled Globally in `agents-hub`)**: `node "d:\Projects\Agents\agents\ui-ux-pro-max\node_modules\shadcn\dist\index.js" mcp` (`shadcn@4.24.1` installed on `D:`, zero API key required; browse/search/install shadcn components across React/Next/Vue/Svelte).
   - **Optional `@21st-dev/magic` MCP (Needs User API Key)**: Run `powershell -ExecutionPolicy Bypass -File "d:\Projects\Agents\agents\ui-ux-pro-max\scripts\enable_magic_mcp.ps1" -ApiKey "<YOUR_21ST_DEV_KEY>"` after creating a key at `https://21st.dev`.
   - **Optional AI Image/Icon Keys (`design/scripts/logo|icon|cip`)**:
     - `GEMINI_API_KEY` (for `design/scripts/icon/generate.py` SVG icons and `logo/cip` Gemini image gen; install `google-genai` only if using those optional generators)
     - `ATLASCLOUD_API_KEY`, `MUAPI_API_KEY`, `UBERLLM_API_KEY` (optional `logo/generate.py` providers)
     - `GOOGLE_FONTS_API_KEY` (only for maintainers refreshing `google-fonts.csv`)

## How to Call from Any Workspace
1. Read `SKILL.md`, this `AGENT.md`, and whichever sibling skill in `./skills/<sub-skill>/SKILL.md` matches the task, plus `<active_workspace>/DESIGN.md` if present (`d:\Projects\Agents\skills\emil-skills\templates\DESIGN.template.md`).
2. Execute `search.py`, `design-audit.mjs`, and `cls-audit.mjs` against the **caller's active project workspace** (`--output-dir "."` or project paths) without editing hub definitions in `d:\Projects\Agents\`. Keep Playwright binaries/temp profiles on `D:` (our scripts already enforce `.pw-browsers` and `.tmp` on `D:` so Windows/Antigravity keep `C:` headroom).
3. For full brand/landing builds, follow `templates/cross-agent-pipeline.md` (`ui-ux-pro-max` → `open-seo` → `scroll-craft` + `prompt-master` → `emil-skills` → `design-audit.mjs` + `cls-audit.mjs` → `strix`).

## Key Commands
```powershell
# Generate persistent design system + CSS variables + interactive preview in active project:
python "d:\Projects\Agents\agents\ui-ux-pro-max\skills\ui-ux-pro-max\scripts\search.py" "saas analytics dark modern" --design-system --tokens css --persist --preview -p "MyApp" --output-dir "."

# Run 6-viewport WCAG + layout audit against running app or built HTML:
node "d:\Projects\Agents\agents\ui-ux-pro-max\scripts\design-audit.mjs" --url "http://localhost:3000" --out ".\audit-output"
node "d:\Projects\Agents\agents\ui-ux-pro-max\scripts\design-audit.mjs" --file ".\index.html" --out ".\audit-output"

# Run multi-route Slow-4G CLS capture & before/after side-by-side comparison video:
node "d:\Projects\Agents\agents\ui-ux-pro-max\scripts\cls-audit.mjs" --url "http://localhost:3000" --routes "/,/pricing" --label before
# (apply layout-shift fixes in project, then compare):
node "d:\Projects\Agents\agents\ui-ux-pro-max\scripts\cls-audit.mjs" --url "http://localhost:3000" --routes "/,/pricing" --label after --compare
```
