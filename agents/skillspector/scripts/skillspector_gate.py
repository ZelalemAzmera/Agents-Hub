"""Windows-safe pre-install gatekeeper wrapper for NVIDIA SkillSpector.

Fixes Windows `--output` safe-file refusal by capturing stdout cleanly as
BOM-free UTF-8 when `--report-out` is passed, defaults to fast zero-cost
`--no-llm` static analysis, and on `--llm` reuses live `/models` discovery
and multi-provider failover from `C:\\Users\\zelal\\.strix\\providers.json`.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any


SKILLSPECTOR_EXE = Path(r"d:\Projects\Agents\agents\skillspector\.venv\Scripts\skillspector.exe")
DEFAULT_PROVIDERS_FILE = Path.home() / ".strix" / "providers.json"
STRIX_FALLBACK_PATH = Path(r"d:\Projects\Agents\agents\strix\scripts\strix_fallback.py")

COMPAT_BASE_URLS = {
    "openrouter": "https://openrouter.ai/api/v1",
    "gemini": "https://generativelanguage.googleapis.com/v1beta/openai/",
    "deepseek": "https://api.deepseek.com/v1",
    "groq": "https://api.groq.com/openai/v1",
}

ENV_KEYS_TO_CLEAR = (
    "SKILLSPECTOR_PROVIDER",
    "SKILLSPECTOR_MODEL",
    "OPENAI_API_KEY",
    "OPENAI_BASE_URL",
    "SKILLSPECTOR_COMPAT_API_KEY",
    "SKILLSPECTOR_COMPAT_BASE_URL",
    "ANTHROPIC_API_KEY",
    "NVIDIA_API_KEY",
    "NVIDIA_INFERENCE_KEY",
)


def _load_shared_failover():
    """Load shared discovery/scoring helpers from strix_fallback.py cleanly."""
    module_name = "strix_fallback"
    cached = sys.modules.get(module_name)
    if cached is not None:
        return cached
    spec = importlib.util.spec_from_file_location(module_name, STRIX_FALLBACK_PATH)
    if spec is None or spec.loader is None:
        raise ImportError(f"Could not load {STRIX_FALLBACK_PATH}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = mod
    spec.loader.exec_module(mod)
    return mod


def build_llm_queue(providers_file: Path, *, fetch_live: bool = True) -> list[Any]:
    """Build ranked Stage-2 LLM candidates compatible with SkillSpector."""
    sf = _load_shared_failover()
    if not providers_file.exists():
        return []
    providers = [
        p
        for p in sf.load_providers(providers_file)
        if str(p.get("name") or "").lower() in {"openai", *COMPAT_BASE_URLS}
    ]
    _, queue = sf.build_candidate_queue(providers, fetch_live=fetch_live, mode="best-global")
    return queue


def build_skillspector_env(candidate: Any | None) -> dict[str, str]:
    """Prepare isolated environment variables for one SkillSpector scan."""
    env = os.environ.copy()
    for key in ENV_KEYS_TO_CLEAR:
        env.pop(key, None)
    env["PYTHONIOENCODING"] = "utf-8"

    if candidate is None:
        return env

    pname = candidate.provider_name
    if pname == "openai":
        env["SKILLSPECTOR_PROVIDER"] = "openai"
        env["OPENAI_API_KEY"] = candidate.api_key or ""
        env["SKILLSPECTOR_MODEL"] = candidate.raw_model_id
    elif pname in COMPAT_BASE_URLS:
        env["SKILLSPECTOR_PROVIDER"] = "openai_compatible"
        env["SKILLSPECTOR_COMPAT_API_KEY"] = candidate.api_key or ""
        env["SKILLSPECTOR_COMPAT_BASE_URL"] = COMPAT_BASE_URLS[pname]
        env["SKILLSPECTOR_MODEL"] = candidate.raw_model_id
    return env


def run_scan(cmd: list[str], env: dict[str, str]) -> tuple[int, str, str]:
    """Execute skillspector CLI and capture UTF-8 stdout + stderr."""
    proc = subprocess.run(
        cmd,
        env=env,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    return proc.returncode, proc.stdout, proc.stderr


def print_json_summary(raw_json: str) -> None:
    """Print a concise risk-posture summary when JSON output is valid."""
    try:
        data = json.loads(raw_json)
    except json.JSONDecodeError:
        return
    risk = data.get("risk_assessment") or {}
    skill = data.get("skill") or {}
    findings = data.get("findings") or data.get("issues") or []
    print(
        f"[skillspector-gate] target={skill.get('name', '?')} "
        f"score={risk.get('score', '?')}/100 severity={risk.get('severity', '?')} "
        f"recommendation={risk.get('recommendation', '?')} findings={len(findings)}"
    )


def parse_args(argv: list[str]) -> tuple[argparse.Namespace, list[str]]:
    """Parse gatekeeper arguments and forward extra options to `skillspector scan`."""
    parser = argparse.ArgumentParser(
        prog="skillspector_gate.py",
        description="Windows-safe SkillSpector scan wrapper with multi-provider --llm failover.",
        allow_abbrev=False,
    )
    parser.add_argument("target", help="Local directory, file, git URL, or archive to scan.")
    parser.add_argument(
        "--format",
        choices=("json", "markdown", "sarif", "terminal"),
        default="json",
        help="Output format passed to `skillspector scan` (default: json).",
    )
    parser.add_argument(
        "--report-out",
        type=Path,
        default=None,
        help="Write BOM-free report to this path outside the target (avoids Windows --output refusal).",
    )
    parser.add_argument(
        "--llm",
        action="store_true",
        help="Enable Stage-2 LLM semantic analysis using live /models failover from ~/.strix/providers.json.",
    )
    parser.add_argument(
        "--providers-file",
        type=Path,
        default=DEFAULT_PROVIDERS_FILE,
        help=f"Providers JSON for --llm failover (default: {DEFAULT_PROVIDERS_FILE})",
    )
    parser.add_argument(
        "--no-fetch-models",
        action="store_true",
        help="Skip live /models fetch when --llm is enabled.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Show scan mode / resolved LLM failover queue and exit without scanning.",
    )
    return parser.parse_known_args(argv)


def main(argv: list[str] | None = None) -> int:
    ns, extra = parse_args(sys.argv[1:] if argv is None else argv)
    if not SKILLSPECTOR_EXE.exists():
        print(f"[skillspector-gate] ERROR: binary not found: {SKILLSPECTOR_EXE}", file=sys.stderr)
        return 1

    base_cmd = [str(SKILLSPECTOR_EXE), "scan", ns.target, "--format", ns.format, *extra]

    if not ns.llm:
        cmd = [*base_cmd, "--no-llm"]
        if ns.dry_run:
            print(f"[skillspector-gate] Mode: static (--no-llm) | Cmd: {' '.join(cmd)}")
            return 0
        code, out, err = run_scan(cmd, build_skillspector_env(None))
        if err:
            sys.stderr.write(err)
        if ns.report_out and out:
            ns.report_out.parent.mkdir(parents=True, exist_ok=True)
            ns.report_out.write_text(out, encoding="utf-8")
        if ns.format == "json" and out:
            print_json_summary(out)
        elif out:
            sys.stdout.write(out)
        return code

    sf = _load_shared_failover()
    queue = build_llm_queue(ns.providers_file, fetch_live=not ns.no_fetch_models)
    print(f"[skillspector-gate] Stage-2 LLM queue ({len(queue)} candidates):")
    for idx, cand in enumerate(queue, start=1):
        via = "openai" if cand.provider_name == "openai" else "openai_compatible"
        print(f"  {idx:>2}. score={cand.score:>5.1f}  [{cand.provider_name:<10} via {via:<17}] {cand.raw_model_id}")

    if ns.dry_run:
        return 0 if queue else 1

    if not queue:
        print("[skillspector-gate] ERROR: no API providers configured for --llm.", file=sys.stderr)
        return 1

    exhausted: set[str] = set()
    for idx, cand in enumerate(queue, start=1):
        if cand.provider_name in exhausted:
            continue
        print(f"[skillspector-gate] Attempt {idx}/{len(queue)}: {cand.provider_name} -> {cand.raw_model_id}", file=sys.stderr)
        code, out, err = run_scan(base_cmd, build_skillspector_env(cand))
        combined = (out or "") + "\n" + (err or "")
        if code == 0 or (ns.format == "json" and out.strip().startswith("{")):
            if ns.report_out and out:
                ns.report_out.parent.mkdir(parents=True, exist_ok=True)
                ns.report_out.write_text(out, encoding="utf-8")
            if ns.format == "json" and out:
                print_json_summary(out)
            elif out:
                sys.stdout.write(out)
            return code
        if sf.PROVIDER_FATAL_PATTERN.search(combined):
            exhausted.add(cand.provider_name)
            continue
        if sf.FAILOVER_PATTERN.search(combined):
            continue
        if err:
            sys.stderr.write(err)
        if out:
            sys.stdout.write(out)
        return code

    print("[skillspector-gate] ERROR: all LLM providers exhausted.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
