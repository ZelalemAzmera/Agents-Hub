# Brag — Project Launch Video Agent (`brag`)

- **Agent ID**: `brag`
- **Classification**: **Agent** *(promoted from Category (b) skill + `hyperframes@0.10.85` / Chrome / FFmpeg / `librosa` production pipeline by user decision)*
- **Location**: `d:\Projects\Agents\agents\brag\`
- **Source Repositories**:
  - `https://github.com/latent-spaces/brag` (`v0.6.0`, MIT License) — ships `/brag` and `/brag-slim`
  - `https://github.com/heygen-com/hyperframes` (`hyperframes@0.10.85`, MIT License) — HTML-to-MP4 composition renderer + bundled `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, and `media-use` skills
- **Preinstalled Runtime on `D:` & System**:
  - **Node.js `v24.18.0`** + local `hyperframes@0.10.85` at `d:\Projects\Agents\agents\brag\node_modules\`
  - **Python `.venv` on `D:`** (`d:\Projects\Agents\agents\brag\.venv`) with `librosa 1.1.0`, `numpy 2.5.5`, `scipy 1.18.1`, `soundfile 0.14.0`, **`kokoro-onnx 0.7.0`** (`onnxruntime 1.32.0`, `espeakng-loader 0.2.4`) for `analyze_music_cues.py` and native `/brag --voice` Kokoro narration, plus **`torch 2.16.0+cpu` + `transformers 5.27.1`** for local **MusicGen** BGM generation
  - **`whisper-cpp` (`b5907`, CPU x64) on `D:`** at `d:\Projects\Agents\agents\brag\tools\whisper-cpp\Release\whisper-cli.exe` (wired automatically via `HYPERFRAMES_WHISPER_PATH` in `scripts\brag_run.ps1` for `hyperframes transcribe`; downloads whisper GGML model weights on first use onto `D:` `.home\.cache`)
  - **FFmpeg & FFprobe** on `PATH` (`C:\ffmpeg-2025-09-04-git-2611874a50-full_build\bin\`)
  - **System Google Chrome** (`C:\Program Files\Google\Chrome\Application\chrome.exe`) + D:-pinned cache folders (`.home/`, `.tmp/`, `.pw-browsers/`) via `scripts\brag_run.ps1` so `C:` stays clean

## Included Modes & Bundled Assets
- **`/brag` (`skills\brag\SKILL.md`)**: Full Hyperframes-powered launch video workflow with `7` tone presets (`default`, `polished`, `yc-parody`, `chaotic`, `deadpan`, `cinematic`, `app-store`), CC BY 4.0 music tracks with precomputed cues (`skills\brag\assets\music\`), `260` CC0 SFX (`casino`, `impact`, `interface`, `ui`, `keyboard`), WCAG contrast + layout gate (`hyperframes check`), frame-0 poster baking (`brag.jpg` -> `brag.mp4`), and `share-copy.txt`.
- **`/brag-slim` (`skills\brag-slim\SKILL.md` / `skills\brag\slim.md`)**: Zero-dependency creative mode where the model builds, scores, captures, and renders the video directly with on-machine tools (auto-selected on frontier models unless `--full` or `--voice` is requested).
- **Companion Hyperframes Skills (`skills\`)**: `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, and `media-use` kept cleanly inside `agents\brag\skills\` to avoid bloating `<skills>`.

## How to Call from Any Workspace
1. Read `SKILL.md` (and `skills\brag\SKILL.md` or `skills\brag-slim\SKILL.md`), then run inside the **active project workspace** (outputs go to `<workspace>\brag-output\` or timestamped `<workspace>\brag-output-YYYY-MM-DD-HHmmss\`).
2. Invoke Hyperframes or custom audio cue analysis via `scripts\brag_run.ps1` (resolves `hyperframes@0.10.85` from `D:` without downloading onto `C:`):
   ```powershell
   powershell -NoProfile -ExecutionPolicy Bypass -File "d:\Projects\Agents\agents\brag\scripts\brag_run.ps1" doctor
   powershell -NoProfile -ExecutionPolicy Bypass -File "d:\Projects\Agents\agents\brag\scripts\brag_run.ps1" check
   powershell -NoProfile -ExecutionPolicy Bypass -File "d:\Projects\Agents\agents\brag\scripts\brag_run.ps1" render --output ..\brag.mp4
   powershell -NoProfile -ExecutionPolicy Bypass -File "d:\Projects\Agents\agents\brag\scripts\brag_run.ps1" analyze-cues ".\track.mp3" --output-json ".\cues.json" --output-md ".\cues.md"
   ```
3. Note on Windows PowerShell poster bake (`step-4-deliver.md`): replace bash `&& mv brag.poster.mp4 brag.mp4` with PowerShell:
   ```powershell
   Move-Item -Force brag.poster.mp4 brag.mp4
   ```

## Cross-Agent & Skill Quality Multipliers
See **`d:\Projects\Agents\agents\brag\templates\cross-agent-pipeline.md`** for the full **Website → Launch Video → Social Distribution** runbook:
- **`ui-ux-pro-max` / `taste-skill` / `scroll-craft` / `emil-skills` -> `brag`**: After building any web app or landing page, pass `<workspace>\DESIGN.md`, design tokens, real UI components, and verified screenshots directly into `/brag` or `/brag-slim` for a launch video built from real assets.
- **`brag` -> Social Suite (`x-skills`, `linkedin-skills`, `youtube-skills`, `tiktok-skills`, `instagram-skills`, `threads-skills`, `facebook-skills`)**: Render `landscape` (1920x1080), `vertical` (1080x1920, platform-UI-safe center zone), or `square` (1080x1080) `brag.mp4` + `brag.jpg` + `share-copy.txt`, then tailor launch posts per platform.
- **`brag` + `prompt-master` + `omnivoice`**: Use `skills/prompt-master` to sharpen the 2-second hook and punchline; pair `omnivoice` for custom 600+ language voiceovers or voice cloning (or pass `--voice` for Hyperframes' optional Kokoro TTS).
- **`rea` (`AgentEnv`) -> `brag`**: Turn recorded live app interactions or captured flows into a clean 15–25s product demo video (after masking any sensitive data).

## Inputs & Outputs
- **Expected Inputs**: Current project directory (or URL for `/brag-slim`), plus optional flags (`--tone`, `--format landscape|vertical|square`, `--duration`, `--no-music`, `--no-sfx`, `--title`, `--voice`, `--full`).
- **Produced Outputs**: `<output-dir>/brag-plan.md`, `<output-dir>/composition-brief.md` & `composition/` (or `work/` in slim mode), `<output-dir>/brag.mp4` (with frame-0 poster baked), `<output-dir>/brag.jpg`, and `<output-dir>/share-copy.txt`.
