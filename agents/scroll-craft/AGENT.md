# Scroll-Craft — Interactive Scroll-Driven Website Builder Agent (`scroll-craft`)

- **Agent ID**: `scroll-craft`
- **Classification**: **Agent** *(promoted from Category (b) skill + Node/Playwright/FFmpeg/Kie.ai production pipeline by user decision; duplicate on `C:\Users\zelal\.gemini\config\skills\scroll-craft` removed)*
- **Location**: `d:\Projects\Agents\agents\scroll-craft\`
- **Source Repository**: `https://github.com/nateherkai/scroll-craft` (`v0.3.1`, MIT License)
- **Runtime Prerequisites Verified**:
  - `node` (`v24.18.0`) + `playwright-core` preinstalled in `d:\Projects\Agents\agents\scroll-craft\scripts\node_modules\` (`shoot.mjs` and `worldflight-assert.mjs` resolve it automatically from any external project folder!)
  - `ffmpeg` full build (`578` filters + `libwebp` encoder) & Google Chrome installed
  - Git Bash wrapper `scripts\encode.ps1` invokes `C:\Program Files\Git\bin\bash.exe` for `encode.sh` on Windows (avoids `C:\Windows\System32\bash.exe` WSL failure)

## Configuration (`KIE_AI_API_KEY` & Workspaces)
- **`KIE_AI_API_KEY` (`kie.ai`)**: Stored in `d:\Projects\Agents\agents\scroll-craft\.env` (or `$env:KIE_AI_API_KEY` / project `.env`). Both `doctor.mjs` and `kie.mjs` now fall back to `d:\Projects\Agents\agents\scroll-craft\.env` from any workspace!
  - Only required when generating AI stills/video via `kie.mjs` (~28 credits/still, ~160 credits/5s clip). Bring-your-own-assets builds work without a key.
- **Per-Workspace Fingerprint Registry (`workspace.mjs`)**: Each active project keeps builds & `FINGERPRINTS.md` under `<project_root>/scrollcraft/` (initialize with `node d:\Projects\Agents\agents\scroll-craft\scripts\workspace.mjs --ensure`). Set `SCROLLCRAFT_HOME` only if you want one global `FINGERPRINTS.md` across all projects.

## How to Call from Any Workspace
1. Read `SKILL.md` in this folder and inspect `templates\brand-kit.template.md` + `templates\cross-agent-pipeline.md` when starting a new brand build.
2. Run preflight and initialize the workspace inside the **active project workspace**:
   ```powershell
   node "d:\Projects\Agents\agents\scroll-craft\scripts\doctor.mjs" --probe
   node "d:\Projects\Agents\agents\scroll-craft\scripts\workspace.mjs" --ensure
   ```
3. Follow Steps 0–5 in `SKILL.md` (`BRIEF.md` -> grammar & feeling curve -> assets via `kie.mjs` or `scripts\encode.ps1` -> build HTML with `engine/scrollcraft.js` + `engine/scrollcraft.css` -> serve via `serve.mjs` -> verify desktop/mobile/`--reduced-motion` via `shoot.mjs` / `worldflight-assert.mjs` -> test on real phone over Wi-Fi via `scripts\mobile_test.ps1 -Root <build> -DeployDiag` -> log row in `FINGERPRINTS.md`).

## Cross-Agent & Skill Collaboration (Full Quality Pipeline)
See `templates\cross-agent-pipeline.md`, `templates\brand-kit.template.md`, and `d:\Projects\Agents\agents\ui-ux-pro-max\templates\cross-agent-pipeline.md`:
- `skills/emil-skills` → check `<project>/DESIGN.md` before coding UI, apply `animate`/`choreograph`/`mobile-native`/`interrupt-ui`/`review-animations`, run `d:\Projects\Agents\agents\ui-ux-pro-max\scripts\cls-audit.mjs` for Slow-4G CLS verification, and run `learn-taste` after UI feedback sessions
- `ui-ux-pro-max` → generate `MASTER.md` + `tokens.css`/`tokens.json` before `brand-kit.md` and run `design-audit.mjs` alongside `shoot.mjs`
- `open-seo` / `seo-frameworks` + `agent-reach` → SEO keyword intent, JSON-LD schema, `llms.txt`, and verified competitor/positioning inputs
- `skills/prompt-master` (`skills-hub`) → sharper `kie.mjs` depth-plane still/video prompts and brand copy constraints
- `strix` → pre-launch security/CSP/XSS/form audit (`strix_fallback.py` or `strix cloud`) before shipping
- `omnivoice` + Social Suite (`linkedin-skills`, `x-skills`, `instagram-skills`, `youtube-skills`, `tiktok-skills`, `threads-skills`, `facebook-skills`) → launch audio teasers and multi-platform campaigns
