---
name: brag
description: >-
  Turn any project website or app into a short, polished, shareable 15-25s launch video (brag.mp4 + frame-0 poster brag.jpg + share-copy.txt) using /brag (Hyperframes + bundled music/SFX) or /brag-slim (model-built self-contained pipeline). Use when someone says "/brag", "/brag-slim", "let's brag about this", "make a launch video", or wants to turn what they built into a video.
---

# Brag — Project Launch Video Agent

## Paths
- **Agent Profile & Multipliers**: `d:\Projects\Agents\agents\brag\AGENT.md` and `d:\Projects\Agents\agents\brag\templates\cross-agent-pipeline.md` (`Website → Launch Video → Social Distribution` pipeline)
- **Full `/brag` Workflow**: `d:\Projects\Agents\agents\brag\skills\brag\SKILL.md` (references in `skills\brag\references\`, music/SFX in `skills\brag\assets\`)
- **Lean `/brag-slim` Workflow**: `d:\Projects\Agents\agents\brag\skills\brag-slim\SKILL.md` (identical to `skills\brag\slim.md`; auto-selected for frontier models unless `--full` or `--voice` is requested)
- **Bundled Hyperframes Companion Skills**:
  - `d:\Projects\Agents\agents\brag\skills\hyperframes\SKILL.md`
  - `d:\Projects\Agents\agents\brag\skills\hyperframes-cli\SKILL.md`
  - `d:\Projects\Agents\agents\brag\skills\hyperframes-registry\SKILL.md`
  - `d:\Projects\Agents\agents\brag\skills\media-use\SKILL.md`
- **D:-Pinned Runner (`hyperframes@0.10.85` + `.venv`)**: `d:\Projects\Agents\agents\brag\scripts\brag_run.ps1`

## Workflow
1. Read `AGENT.md`, then choose the workflow:
   - Use `skills\brag-slim\SKILL.md` when the user asks for `/brag-slim` or when the active model qualifies per `skills\brag\SKILL.md` (`Invocation dispatch`) without `--full` or `--voice`.
   - Otherwise follow `skills\brag\SKILL.md` steps 1–4 (`step-1-inspect.md`, `step-2-plan.md`, `step-3-compose.md`, `step-4-deliver.md`, `audio.md`, `tones.md`) and read the bundled Hyperframes skills above instead of running external `npx hyperframes skills`.
2. Execute **all builds and outputs inside the caller's active workspace** (`<workspace>/brag-output/` or timestamped `<workspace>/brag-output-YYYY-MM-DD-HHmmss/`).
3. Run Hyperframes CLI commands (`doctor`, `init`, `check`, `snapshot`, `preview`, `render`, `beats`) and custom-track beat/cue analysis (`analyze-cues`) through `scripts\brag_run.ps1` so caches and temp files stay on `D:`:
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File "d:\Projects\Agents\agents\brag\scripts\brag_run.ps1" doctor
   powershell -NoProfile -ExecutionPolicy Bypass -File "d:\Projects\Agents\agents\brag\scripts\brag_run.ps1" check
   powershell -NoProfile -ExecutionPolicy Bypass -File "d:\Projects\Agents\agents\brag\scripts\brag_run.ps1" render --output ..\brag.mp4
   powershell -NoProfile -ExecutionPolicy Bypass -File "d:\Projects\Agents\agents\brag\scripts\brag_run.ps1" analyze-cues ".\music.mp3" --output-json ".\cues.json" --output-md ".\cues.md"
   ```
4. Never leak secrets, API keys, `.env` values, tokens, or real user/customer records from the target project into `brag-plan.md`, the video, or `share-copy.txt`. Always pick a settled best poster frame (`brag.jpg`), bake it cleanly into frame 0 of `brag.mp4` via `ffmpeg`, and deliver `share-copy.txt`.
