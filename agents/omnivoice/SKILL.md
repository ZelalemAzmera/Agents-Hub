---
name: omnivoice
description: >-
  Generate speech, clone voices from short audio samples, or design custom voices across 600+ languages using the k2-fsa/OmniVoice agent installed on D:. Use when the user asks for text-to-speech (TTS), voiceovers, narration, or voice cloning in any workspace.
---

# OmniVoice TTS & Voice Cloning Agent

## Paths
- **Python Interpreter**: `d:\Projects\Agents\agents\omnivoice\.venv\Scripts\python.exe`
- **Wrapper Script**: `d:\Projects\Agents\agents\omnivoice\scripts\synthesize.py`
- **Model Cache (`HF_HOME`)**: `d:\Projects\Agents\agents\omnivoice\hf_cache`
- **Agent Profile**: `d:\Projects\Agents\agents\omnivoice\AGENT.md`

## Usage from Any Workspace

Run the wrapper script using the agent's isolated `.venv` on `D:`, writing `--output` into the current active workspace:

### 1. Voice Cloning (Recommended: include `--ref-text` to skip Whisper ASR)
```powershell
& "d:\Projects\Agents\agents\omnivoice\.venv\Scripts\python.exe" "d:\Projects\Agents\agents\omnivoice\scripts\synthesize.py" `
  --text "Hello, this is a cloned voice test." `
  --ref-audio ".\ref.wav" `
  --ref-text "Exact transcript of ref.wav." `
  --output ".\output.wav"
```

### 2. Voice Design (No Reference Audio)
```powershell
& "d:\Projects\Agents\agents\omnivoice\.venv\Scripts\python.exe" "d:\Projects\Agents\agents\omnivoice\scripts\synthesize.py" `
  --text "Welcome to our channel." `
  --instruct "male, warm, calm, american accent" `
  --output ".\voiceover.wav"
```

### 3. Auto Voice & Language Control
```powershell
& "d:\Projects\Agents\agents\omnivoice\.venv\Scripts\python.exe" "d:\Projects\Agents\agents\omnivoice\scripts\synthesize.py" `
  --text "Hello world." `
  --language en `
  --speed 1.0 `
  --num-step 16 `
  --output ".\out.wav"
```

## Notes
- First run downloads `k2-fsa/OmniVoice` weights (~3.03 GiB) into `d:\Projects\Agents\agents\omnivoice\hf_cache`.
- `synthesize.py` enforces `HF_HOME` on `D:` and defaults to `cpu` + `float32` (or `cuda` + `float16` if CUDA becomes available).
- Use `--num-step 16` for faster CPU drafts and `--num-step 32` for final quality.
