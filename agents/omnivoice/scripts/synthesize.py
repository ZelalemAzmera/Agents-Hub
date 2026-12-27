"""Wrapper CLI for the OmniVoice agent (CPU-safe, D:-drive HF cache)."""

import argparse
import os
from pathlib import Path

AGENT_DIR = Path(__file__).resolve().parent.parent
DEFAULT_HF_HOME = AGENT_DIR / "hf_cache"
DEFAULT_HF_HOME.mkdir(parents=True, exist_ok=True)
os.environ.setdefault("HF_HOME", str(DEFAULT_HF_HOME))

import soundfile as sf
import torch

from omnivoice import OmniVoice, VoiceClonePrompt
from omnivoice.utils.common import get_best_device, str2bool


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="OmniVoice TTS & Voice Cloning Agent wrapper"
    )
    parser.add_argument("--text", required=True, help="Text to synthesize.")
    parser.add_argument("--output", required=True, help="Output WAV file path.")
    parser.add_argument(
        "--model",
        default="k2-fsa/OmniVoice",
        help="HuggingFace model ID or local model directory.",
    )
    parser.add_argument("--ref-audio", default=None, help="Reference audio path for voice cloning.")
    parser.add_argument(
        "--ref-text",
        default=None,
        help="Transcript of reference audio (recommended on CPU to avoid loading Whisper ASR).",
    )
    parser.add_argument("--save-prompt", default=None, help="Optional .pt path to save encoded voice prompt.")
    parser.add_argument("--load-prompt", default=None, help="Optional .pt path to load a saved voice prompt.")
    parser.add_argument("--instruct", default=None, help="Voice design attributes (e.g. 'female, calm').")
    parser.add_argument("--language", default=None, help="Language name or code (e.g. 'en', 'am').")
    parser.add_argument("--num-step", type=int, default=32, help="Diffusion steps (16 for fast CPU draft, 32 default).")
    parser.add_argument("--guidance-scale", type=float, default=2.0)
    parser.add_argument("--speed", type=float, default=1.0)
    parser.add_argument("--duration", type=float, default=None)
    parser.add_argument("--t-shift", type=float, default=0.1)
    parser.add_argument("--denoise", type=str2bool, default=True)
    parser.add_argument("--device", default=None, help="Force device ('cpu', 'cuda:0', etc.).")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    device = args.device or get_best_device()
    dtype = torch.float32 if device == "cpu" else torch.float16

    print(f"[omnivoice] HF_HOME={os.environ['HF_HOME']}")
    print(f"[omnivoice] Loading {args.model} on device={device}, dtype={dtype} ...")

    model = OmniVoice.from_pretrained(args.model, device_map=device, dtype=dtype)

    voice_clone_prompt = None
    if args.load_prompt:
        voice_clone_prompt = VoiceClonePrompt.load(args.load_prompt, map_location=device)

    if args.save_prompt and args.ref_audio:
        prompt_obj = model.create_voice_clone_prompt(
            ref_audio=args.ref_audio,
            ref_text=args.ref_text,
        )
        Path(args.save_prompt).parent.mkdir(parents=True, exist_ok=True)
        prompt_obj.save(args.save_prompt)
        print(f"[omnivoice] Saved reusable voice prompt -> {args.save_prompt}")
        if voice_clone_prompt is None:
            voice_clone_prompt = prompt_obj

    gen_kwargs = dict(
        text=args.text,
        language=args.language,
        instruct=args.instruct,
        duration=args.duration,
        num_step=args.num_step,
        guidance_scale=args.guidance_scale,
        speed=args.speed,
        t_shift=args.t_shift,
        denoise=args.denoise,
    )
    if voice_clone_prompt is not None:
        gen_kwargs["voice_clone_prompt"] = voice_clone_prompt
    elif args.ref_audio:
        gen_kwargs["ref_audio"] = args.ref_audio
        gen_kwargs["ref_text"] = args.ref_text

    audios = model.generate(**gen_kwargs)

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    sf.write(str(out_path), audios[0], model.sampling_rate)
    print(f"[omnivoice] Wrote audio -> {out_path} ({model.sampling_rate} Hz)")


if __name__ == "__main__":
    main()
