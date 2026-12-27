---
name: taste-skill
description: >-
  Taste Skill v2.5.1 (design-taste-frontend): full website engineering & Chrome
  DevTools verification agent for company, SaaS, AI, gaming, hardware, product,
  service, and place websites. Includes trade-weighted palette/type dealing
  (start.mjs), Wikimedia/offline photo & full-color icon resolvers, shader/scroll
  moments, copy-lint, 100+ real-browser consistency/perf checks (consistency.mjs,
  perf.mjs), and the autonomous finish gate (gate.mjs). Uses D: TASTE_SKILL_TMP
  & TASTE_SKILL_RECENT automatically with zero API keys.
---

# Taste Skill Agent (`taste-skill` · `v2.5.1`)

- **Agent Profile & Windows / Brief Routing Guide**: `./AGENT.md`
- **Cross-Agent UI Design Pipeline (`taste-skill` vs `scroll-craft`)**: `./templates/cross-agent-pipeline.md`
- **Full Upstream Kit (`design-taste-frontend` `v2.5.1`)**: `./skills/design-taste-frontend/SKILL.md`
- **Cross-Workspace Script Runner (auto-injects `D:` `TASTE_SKILL_TMP` + `TASTE_SKILL_RECENT`)**: `./scripts/run_taste.ps1`

## When to Use `taste-skill` vs `scroll-craft`
- Use **`taste-skill`** (`v2.5.1`) for **company websites, SaaS/AI/developer tools, editorial/product/hardware, agency/service, and local place sites** (cafes, hotels, clinics, studios) that benefit from single-screen sections, trade-dealt palettes/fonts, Wikimedia stand-in photography, UI fragments, `copy-lint.mjs`, `consistency.mjs`, and `gate.mjs`.
- Use **`scroll-craft`** when the brief explicitly calls for **kinetic scroll-scrubbed video, depth-plane hero worlds, or bespoke scrollytelling**.
- Always pair both with `ui-ux-pro-max`, `emil-skills` (`animate`, `interrupt-ui`, `review-animations`, `learn-taste` → `./DESIGN.md`), `open-seo`/`seo-frameworks`, and `strix`.

## Quick Workflow (From Any Active Project Workspace)
1. Read `./AGENT.md` and `./skills/design-taste-frontend/SKILL.md` (and `<active_project>/DESIGN.md` if present).
2. Deal trade-matched palette & typography (`start.mjs deal` / `start.mjs css`) and arm the finish gate (`gate.mjs --start`) via `./scripts/run_taste.ps1`.
3. Build from `starter.html` / `system.css` / `system.js` (or into an existing React/Next/Vite/Astro project's `public/assets`) using `photos.mjs`, `icons.mjs`, `effects.mjs`, and `moments.mjs`.
4. Verify before stopping: run `copy-lint.mjs`, `perf.mjs`, `consistency.mjs`, `shoot.mjs`, and `gate.mjs` (must pass `GATE: PASS` before concluding).
