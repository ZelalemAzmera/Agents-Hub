# Taste Skill Agent (`taste-skill` · `v2.5.1`)

- **Agent ID**: `taste-skill` (upstream skill name: `design-taste-frontend`)
- **Location**: `d:\Projects\Agents\agents\taste-skill\`
- **Source Repository**: `https://github.com/Leonxlnx/taste-skill` (`v2.5.1`, MIT License)
- **Exposure**: Global across all workspaces via `agents-hub`

## Runtime & Storage Configuration (Verified on Windows)
- **Node.js**: `v24.18.0` (Node `22+` built-in `WebSocket` required for Chrome CDP) + installed Google Chrome / Edge.
- **`ffmpeg`**: Preinstalled on `PATH` (used optionally by `photos.mjs` for WebP output and 4:5 mobile hero crops). **Zero API keys required.**
- **Storage Headroom Rule (`D:` Isolation)**:
  - `TASTE_SKILL_TMP` = `d:\Projects\Agents\agents\taste-skill\.tmp` (User env var + enforced by `scripts\run_taste.ps1`) — keeps Chrome temp profiles completely off `C:` so `C:` keeps Windows/Antigravity headroom and never hits `0x70` disk errors.
  - `TASTE_SKILL_RECENT` = `d:\Projects\Agents\agents\taste-skill\.recent\recent.json` (User env var + enforced by `scripts\run_taste.ps1`) — cross-project palette & photo memory on `D:` so consecutive company builds across different workspaces never deal identical palettes or Wikimedia/stock frames (`--no-recent` opts out for a single run).

## Core Kit Scripts (`./skills/design-taste-frontend/scripts/`)
| Script | Purpose |
| :--- | :--- |
| `start.mjs` | Deal trade-weighted palettes & typography (`deal --page <kind> --trade <trade>`, `css`, `brand`, `types`) |
| `photos.mjs` | Search/fetch CC0/CC-BY/PD Wikimedia photos (`search`, `fetch`, `credits`) + offline WebP stand-ins |
| `icons.mjs` | Resolve full-colour brand marks & Lucide SVGs into `assets/icons/` |
| `effects.mjs` / `moments.mjs` | Tech-only WebGL shader grounds & page-level interactive/scroll moments |
| `copy-lint.mjs` | ~30ms check for AI copy tells, slop words, and balanced structure |
| `consistency.mjs` | 100+ real-browser Chrome CDP checks across `1440`/`1024`/`768`/`390`/`320` + reduced motion |
| `perf.mjs` / `shoot.mjs` | Image weight, WebGL context budgets, and desktop/tablet/mobile screenshots |
| `gate.mjs` | Autonomous build finish gate (`--start`, manual pass/fail/waivers, `--done "<reason>"`, `--hook antigravity`) |

## Calling From Any External Workspace
Always run scripts from the **caller's active project root** so `.taste-skill/` state, `assets/`, and `report/` artifacts stay inside the project workspace:
```powershell
$run = "d:\Projects\Agents\agents\taste-skill\scripts\run_taste.ps1"

# 1. Deal palette + typography for trade & arm finish gate:
powershell -ExecutionPolicy Bypass -File $run start deal --page software --trade devtool
powershell -ExecutionPolicy Bypass -File $run gate --start index.html --kind software

# 2. Check copy, browser consistency, screenshots & finish gate:
powershell -ExecutionPolicy Bypass -File $run copy-lint index.html
powershell -ExecutionPolicy Bypass -File $run consistency index.html --widths 1440,390
powershell -ExecutionPolicy Bypass -File $run shoot index.html
powershell -ExecutionPolicy Bypass -File $run gate index.html
```
Or invoke any script directly with Node after ensuring `$env:TASTE_SKILL_TMP` and `$env:TASTE_SKILL_RECENT` are inherited.

## Brief Routing & Cross-Agent Design Pipeline
See `./templates/cross-agent-pipeline.md`:
- **`taste-skill` (`v2.5.1`)**: Best for professional company, SaaS/AI/devtool, gaming, hardware, product, agency, and local place sites (strict 1-section-per-screen grid, Wikimedia stand-in photography, `copy-lint.mjs`, 100+ CDP checks, `gate.mjs`).
- **`scroll-craft`**: Best for bespoke scroll-scrubbed video, depth-plane hero worlds, and kinetic storytelling.
- **Pair with Hub**: Read `<project>/DESIGN.md` (`emil-skills`), pull search intent/schema from `open-seo`/`seo-frameworks`, optionally pull React/Tailwind primitives from `ui-ux-pro-max` (`shadcn` / `magic` MCP) + `cls-audit.mjs` Slow-4G video verification, run `strix` before shipping, and finish with `emil-skills/skills/learn-taste`.
