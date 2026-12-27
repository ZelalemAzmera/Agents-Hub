---
name: ui-ux-pro-max
description: >-
  Full UI/UX design intelligence, 7-skill design suite (ui-ux-pro-max, brand,
  design, design-system, banner-design, slides, ui-styling), W3C/CSS design-system
  generator, shadcn MCP, and 6-viewport Playwright WCAG visual auditor
  (design-audit.mjs) for web, mobile, and desktop UI across any workspace.
---

# UI/UX Pro Max Agent

## Setup & References
- Agent profile: `./AGENT.md`
- Cross-agent brand/site multiplier pipeline: `./templates/cross-agent-pipeline.md`
- Core engine + 7 bundled sub-skills (`./skills/`):
  - `./skills/ui-ux-pro-max/SKILL.md` — BM25 search, `--design-system`, `--tokens dtcg|css`, `--persist`, `--preview`
  - `./skills/brand/SKILL.md` — brand voice, visual identity, palette & asset scripts
  - `./skills/design/SKILL.md` — unified router for logo, CIP, banners, slides, icons, social photos
  - `./skills/design-system/SKILL.md` — 3-layer tokens, component specs, slide token validation
  - `./skills/banner-design/SKILL.md` — social, ad, hero, and print banner art direction
  - `./skills/slides/SKILL.md` — Chart.js strategic HTML decks
  - `./skills/ui-styling/SKILL.md` — `shadcn/ui` + Tailwind CSS accessible UI patterns
- Design loop & visual audit (`./references/` & `./scripts/`):
  - `./references/design-plan.md` — token-first planning flow
  - `./references/design-review.md` — 7-phase live visual & WCAG 2.1 AA review
  - `./scripts/design-audit.mjs` — standalone 6-viewport Playwright heuristic audit (reuses `scroll-craft` on `D:`)
  - `./scripts/cls-audit.mjs` — Slow-4G throttled CLS capture & before/after `ffmpeg` `.mp4` comparator (`emil-skills/fix-layout-shift`)
  - `./scripts/enable_magic_mcp.ps1` — optional helper to enable `@21st-dev/magic` MCP with a `21st.dev` API key

## Workflow
1. Inspect the active workspace stack (`package.json`, framework configs, existing tokens, and `./DESIGN.md` if present) and read `./AGENT.md` + the relevant sub-skill inside `./skills/`.
2. Generate or query verified tokens first (`python "d:\Projects\Agents\agents\ui-ux-pro-max\skills\ui-ux-pro-max\scripts\search.py" ... --design-system --tokens css --persist --output-dir "."`).
3. Use the global `shadcn` / `magic` MCPs for React/Tailwind primitives (or bridge tokens into `scroll-craft` via `./templates/cross-agent-pipeline.md`).
4. Verify rendered pages with `design-audit.mjs` + `cls-audit.mjs` and resolve all `HIGH`/`MEDIUM` findings before finishing; run `emil-skills/skills/learn-taste` at session end if the user corrected UI details.
