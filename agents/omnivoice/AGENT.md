# OmniVoice TTS & Voice Cloning Agent

- **Agent ID**: `omnivoice`
- **Location**: `d:\Projects\Agents\agents\omnivoice\`
- **Source Repository**: `https://github.com/k2-fsa/OmniVoice`
- **Runtime**: `d:\Projects\Agents\agents\omnivoice\.venv\Scripts\python.exe` (CPU-only PyTorch)
- **Model Cache (`HF_HOME`)**: `d:\Projects\Agents\agents\omnivoice\hf_cache\` (kept on `D:` to protect `C:`)

## Role & Capabilities
High-quality multilingual zero-shot Text-to-Speech (TTS), voice cloning, and voice design across 600+ languages using `k2-fsa/OmniVoice`:
- **Voice Cloning**: Clone any voice from a 3–10 second reference WAV/audio clip + transcript (`--ref-audio`, `--ref-text`). Always pass `--ref-text` when known to avoid loading Whisper ASR into RAM on CPU.
- **Voice Design**: Synthesize speech by describing speaker attributes (`--instruct "female, low pitch, british accent"`).
- **Auto Voice**: Generate speech in a default/random voice with just text.
- **Reusable Voice Prompts**: Save/load encoded voice clone prompts (`.pt`) across sessions.

## Hardware & Execution Notes (This Machine)
- Runs in **CPU mode (`device_map="cpu"`, `dtype=torch.float32`)** via `scripts/synthesize.py`.
- Because diffusion TTS runs on CPU (`i7-8650U`), generation is **not real-time** (expect ~30s–2m per clip at `num_step=32`; use `--num-step 16` for faster drafts).
- Never use `omnivoice-infer` directly without checking device/dtype, because upstream `infer.py` defaults to `dtype=torch.float16` which can be slow or incompatible on CPU. Always prefer `scripts/synthesize.py`.

## How to Call from Any Workspace
1. Read `SKILL.md` in this folder.
2. Run `d:\Projects\Agents\agents\omnivoice\.venv\Scripts\python.exe d:\Projects\Agents\agents\omnivoice\scripts\synthesize.py ...` with `--output` pointing inside the **active project workspace**.
3. Do not modify files inside `d:\Projects\Agents\agents\omnivoice\` during normal workspace calls.
