"""Run Strix OSS CLI with live /models discovery and multi-provider failover.

On every run (unless ``--no-fetch-models`` is passed), queries each ready
provider's live ``/models`` endpoint, filters out non-chat/non-agentic models
(audio, image, TTS, embeddings, guardrails, dated duplicates), ranks every
available model by capability/generation tier, and executes Strix using the
best available model. If a model hits a rate/credit/quota limit, automatically
fails over to the next-best model or provider (auto-resuming partial runs).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

import requests


DEFAULT_STRIX_EXE = Path(r"d:\Projects\Agents\agents\strix\.venv\Scripts\strix.exe")
DEFAULT_PROVIDERS_FILE = Path.home() / ".strix" / "providers.json"
SUBSCRIPTION_AUTH_FILE = Path.home() / ".strix" / "subscription-auth.json"
DEFAULT_CUSTOM_SKILLS_DIR = Path(r"d:\Projects\Agents\agents\strix\custom-skills")

PROVIDER_ENV_KEYS_TO_CLEAR = (
    "STRIX_LLM",
    "LLM_API_KEY",
    "OPENAI_API_KEY",
    "OPENROUTER_API_KEY",
    "GEMINI_API_KEY",
    "GOOGLE_API_KEY",
    "DEEPSEEK_API_KEY",
    "GROQ_API_KEY",
    "LLM_API_BASE",
)

STANDARD_ENV_BY_PROVIDER = {
    "openrouter": "OPENROUTER_API_KEY",
    "openai": "OPENAI_API_KEY",
    "gemini": "GEMINI_API_KEY",
    "deepseek": "DEEPSEEK_API_KEY",
    "groq": "GROQ_API_KEY",
}

# Strix returns 0 (clean) or 2 (vulnerabilities found) on completed scans.
SUCCESS_EXIT_CODES = frozenset({0, 2})

PROVIDER_FATAL_PATTERN = re.compile(
    r"(insufficient[_\s-]?quota|exceeded.*quota|billing|credit|payment\s*required|"
    r"402\b|401\b|invalid[_\s-]?api[_\s-]?key|incorrect\s+api\s+key|"
    r"authentication|unauthorized|account.*deactivated|subscription.*expired|"
    r"missing[_\s-]?end[_\s-]?user[_\s-]?auth)",
    re.IGNORECASE,
)

FAILOVER_PATTERN = re.compile(
    r"(insufficient[_\s-]?quota|exceeded.*quota|quota|credit|billing|"
    r"payment\s*required|rate[_\s-]?limit|too\s*many\s*requests|429\b|402\b|401\b|"
    r"404\b|usage[_\s-]?limit|capacity|overloaded|service\s*unavailable|503\b|"
    r"invalid[_\s-]?api[_\s-]?key|incorrect\s+api\s+key|authentication|"
    r"unauthorized|subscription.*expired|model[_\s-]?not[_\s-]?found|"
    r"does\s+not\s+exist|context[_\s-]?length)",
    re.IGNORECASE,
)

ENV_NAME_RE = re.compile(r"^[A-Z][A-Z0-9_]{2,}$")
DATED_SUFFIX_RE = re.compile(r"-\d{4}-\d{2}-\d{2}$")
VERSION_RE = re.compile(
    r"(?:gpt-|claude-(?:opus|sonnet|haiku|fable)-|gemini-|deepseek-v|qwen|llama-|gemma-|nemotron-)(\d+(?:\.\d+)?)",
    re.IGNORECASE,
)
PARAM_SIZE_RE = re.compile(r"[-/](\d+(?:\.\d+)?)b\b", re.IGNORECASE)

GLOBAL_EXCLUDE_TOKENS = (
    "whisper",
    "tts",
    "transcribe",
    "audio",
    "realtime",
    "dall-e",
    "image",
    "sora",
    "embedding",
    "moderation",
    "diarize",
    "babbage",
    "davinci",
    "nano-banana",
    "lyria",
    "robotics",
    "computer-use",
    "deep-research",
    "prompt-guard",
    "safeguard",
    "orpheus",
    "playai",
    "-healthcare",
    "codex-mini",
    ":batch",
    ":exacto",
    "antigravity-preview",
)

OPENAI_ALLOWED_PREFIXES = ("gpt-4", "gpt-5", "gpt-6", "gpt-7", "o1", "o3", "o4", "chatgpt-")
GEMINI_ALLOWED_PREFIXES = ("gemini-", "gemma-")

PROVIDER_TIE_WEIGHT = {
    "chatgpt": 8.0,
    "openai": 6.0,
    "openrouter": 5.0,
    "gemini": 4.0,
    "deepseek": 3.0,
    "groq": 2.0,
}


@dataclass(frozen=True)
class ModelCandidate:
    """One ranked provider + model invocation candidate."""

    provider_name: str
    provider_order: int
    strix_model: str
    raw_model_id: str
    score: float
    source: str
    discovery_note: str
    api_key: str | None
    api_key_env: str | None
    extra_env: dict[str, Any]


def load_providers(path: Path) -> list[dict[str, Any]]:
    """Load provider entries from JSON config."""
    if not path.exists():
        raise FileNotFoundError(f"Providers config not found: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    providers = data.get("providers") if isinstance(data, dict) else data
    if not isinstance(providers, list):
        raise ValueError(f"Invalid providers list in {path}")
    return [p for p in providers if isinstance(p, dict)]


def subscription_ready() -> bool:
    """Return True when ~/.strix/subscription-auth.json exists and holds tokens."""
    if not SUBSCRIPTION_AUTH_FILE.exists():
        return False
    try:
        data = json.loads(SUBSCRIPTION_AUTH_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return False
    return isinstance(data, dict) and bool(data)


def resolve_provider_credential(entry: dict[str, Any]) -> tuple[bool, str, str | None, str | None]:
    """Return (is_ready, source_label, secret_or_none, env_name_or_none) without exposing secrets."""
    if not entry.get("enabled", True):
        return False, "disabled", None, None

    name = str(entry.get("name") or "").lower()
    auth_type = str(entry.get("auth_type", "api_key")).lower()
    if auth_type == "subscription":
        if subscription_ready():
            return True, "subscription-auth.json", None, None
        return False, "missing subscription login", None, None

    raw_env_field = str(entry.get("api_key_env") or "").strip()
    std_env = STANDARD_ENV_BY_PROVIDER.get(name, "")
    if ENV_NAME_RE.match(raw_env_field):
        env_name = raw_env_field
        misplaced_key = ""
    else:
        env_name = std_env
        misplaced_key = raw_env_field if raw_env_field and not raw_env_field.startswith("<") else ""

    if env_name:
        env_val = os.environ.get(env_name, "").strip()
        if env_val:
            return True, f"env:{env_name}", env_val, env_name

    file_val = str(entry.get("api_key") or "").strip() or misplaced_key
    if file_val and not file_val.startswith("<"):
        return True, "providers.json", file_val, env_name or None

    return False, f"missing ({env_name or 'api_key'})", None, env_name or None


def is_excluded_model(model_id: str, extra_excludes: list[str] | None = None) -> bool:
    """Return True when a model ID looks non-chat, media-only, or excluded."""
    low = model_id.lower()
    if any(tok in low for tok in GLOBAL_EXCLUDE_TOKENS):
        return True
    if extra_excludes and any(str(tok).lower() in low for tok in extra_excludes):
        return True
    return False


def score_model(provider_name: str, model_id: str, meta: dict[str, Any] | None = None) -> float:
    """Compute a dynamic capability score so newest/strongest models rank first."""
    low = model_id.lower()
    base = 30.0

    # Family baseline parity so GPT-6 / Claude-5 / Gemini-4 / DeepSeek-v4 stay comparable.
    if "gpt-oss" in low:
        base += 14.0
    elif "claude" in low:
        base += 24.0
    elif "gpt-" in low or low.startswith(("o3", "o4")):
        base += 22.0
    elif "gemini" in low:
        base += 20.0
    elif "deepseek" in low:
        base += 18.0
    elif "qwen" in low or "llama" in low or "nemotron" in low:
        base += 14.0
    elif "gemma" in low:
        base += 10.0

    # Parse generation version numbers immediately after the model name token.
    ver_match = VERSION_RE.search(low)
    if ver_match and "gpt-oss" not in low:
        try:
            ver = float(ver_match.group(1))
            base += min(ver, 12.0) * 4.5
        except ValueError:
            pass

    # Parameter scale bonus when exposed in open-weight IDs (e.g. 550b, 120b, 31b, 27b).
    param_match = PARAM_SIZE_RE.search(low)
    if param_match:
        try:
            params = float(param_match.group(1))
            base += min(params / 30.0, 10.0)
        except ValueError:
            pass

    # Tier & capability modifiers.
    boosts = {
        "opus": 14.0,
        "astra": 12.0,
        "sonnet": 11.0,
        "neon": 10.0,
        "sol": 9.0,
        "terra": 8.0,
        "luna": 7.0,
        "v4-pro": 10.0,
        "reasoner": 9.0,
        "customtools": 8.0,
        "ultra": 8.0,
        "codex": 7.0,
        "max": 6.0,
        "hydrogen": 5.0,
        "carbon": 4.0,
        "argon": 3.0,
        "pro": 5.0,
    }
    for tok, pts in boosts.items():
        if tok in low:
            base += pts

    penalties = {
        "1.7b": -18.0,
        "7b": -12.0,
        "8b": -10.0,
        "nano": -14.0,
        "lite": -12.0,
        "mini": -9.0,
        "flash": -6.0,
        "haiku": -6.0,
        "instant": -6.0,
        "preview": -1.5,
        "latest": -0.5,
        ":free": -8.0,
        "openrouter/free": -14.0,
    }
    for tok, pts in penalties.items():
        if tok in low:
            base += pts

    # OpenRouter -pro on OpenAI often hits high-cost tiers; keep slightly below base flagship.
    if provider_name == "openai" and low.endswith("-pro"):
        base -= 6.0

    # Slight context length bonus if metadata is provided.
    if meta:
        ctx = meta.get("context_length") or meta.get("inputTokenLimit") or 0
        if isinstance(ctx, (int, float)) and ctx >= 100_000:
            base += min(ctx / 200_000.0, 4.0)

    base += PROVIDER_TIE_WEIGHT.get(provider_name, 0.0)
    return round(base, 2)


def _dedupe_dated_openai_models(ids: list[str]) -> list[str]:
    """Drop YYYY-MM-DD dated snapshots when the canonical alias exists."""
    id_set = set(ids)
    kept: list[str] = []
    for mid in ids:
        stripped = DATED_SUFFIX_RE.sub("", mid)
        if stripped != mid and stripped in id_set:
            continue
        kept.append(mid)
    return kept


def _fetch_openrouter_models(api_key: str, *, include_unfunded: bool, excludes: list[str]) -> tuple[list[tuple[str, dict[str, Any]]], str]:
    headers = {"Authorization": f"Bearer {api_key}"}
    has_paid_credits = False
    credit_note = "free-tier"

    try:
        rc = requests.get("https://openrouter.ai/api/v1/credits", headers=headers, timeout=5)
        if rc.ok:
            cdata = rc.json().get("data") or {}
            remaining = float(cdata.get("total_credits", 0) or 0) - float(cdata.get("total_usage", 0) or 0)
            if remaining > 0.001:
                has_paid_credits = True
                credit_note = f"credits=${remaining:.2f}"
    except Exception:
        pass

    resp = requests.get("https://openrouter.ai/api/v1/models", headers=headers, timeout=10)
    resp.raise_for_status()
    items = resp.json().get("data") or []

    filtered: list[tuple[str, dict[str, Any]]] = []
    for item in items:
        if not isinstance(item, dict):
            continue
        mid = str(item.get("id") or "")
        if not mid or is_excluded_model(mid, excludes):
            continue
        params = item.get("supported_parameters") or []
        if "tools" not in params:
            continue
        pricing = item.get("pricing") or {}
        is_free = mid.endswith(":free") or mid == "openrouter/free" or (
            str(pricing.get("prompt")) == "0" and str(pricing.get("completion")) == "0"
        )
        if not has_paid_credits and not include_unfunded and not is_free:
            continue
        filtered.append((mid, item))

    return filtered, f"live /models ({credit_note}, {len(filtered)} tool models)"


def _fetch_openai_models(api_key: str, excludes: list[str]) -> tuple[list[tuple[str, dict[str, Any]]], str]:
    resp = requests.get(
        "https://api.openai.com/v1/models",
        headers={"Authorization": f"Bearer {api_key}"},
        timeout=8,
    )
    resp.raise_for_status()
    raw_ids = [
        str(item["id"])
        for item in (resp.json().get("data") or [])
        if isinstance(item, dict) and item.get("id")
    ]
    candidates = [
        mid
        for mid in raw_ids
        if mid.lower().startswith(OPENAI_ALLOWED_PREFIXES) and not is_excluded_model(mid, excludes)
    ]
    deduped = _dedupe_dated_openai_models(candidates)
    return [(mid, {}) for mid in deduped], f"live /models ({len(deduped)} chat models)"


def _fetch_gemini_models(api_key: str, excludes: list[str]) -> tuple[list[tuple[str, dict[str, Any]]], str]:
    resp = requests.get(
        "https://generativelanguage.googleapis.com/v1beta/models",
        headers={"x-goog-api-key": api_key},
        timeout=8,
    )
    resp.raise_for_status()
    items = resp.json().get("models") or []
    filtered: list[tuple[str, dict[str, Any]]] = []
    for item in items:
        if not isinstance(item, dict):
            continue
        if "generateContent" not in (item.get("supportedGenerationMethods") or []):
            continue
        mid = str(item.get("name") or "").removeprefix("models/")
        if not mid or not mid.lower().startswith(GEMINI_ALLOWED_PREFIXES):
            continue
        if is_excluded_model(mid, excludes):
            continue
        filtered.append((mid, item))
    return filtered, f"live /models ({len(filtered)} generateContent models)"


def _fetch_deepseek_models(api_key: str, excludes: list[str]) -> tuple[list[tuple[str, dict[str, Any]]], str]:
    resp = requests.get(
        "https://api.deepseek.com/models",
        headers={"Authorization": f"Bearer {api_key}"},
        timeout=8,
    )
    resp.raise_for_status()
    filtered = [
        (str(item["id"]), item)
        for item in (resp.json().get("data") or [])
        if isinstance(item, dict) and item.get("id") and not is_excluded_model(str(item["id"]), excludes)
    ]
    return filtered, f"live /models ({len(filtered)} models)"


def _fetch_groq_models(api_key: str, excludes: list[str]) -> tuple[list[tuple[str, dict[str, Any]]], str]:
    resp = requests.get(
        "https://api.groq.com/openai/v1/models",
        headers={"Authorization": f"Bearer {api_key}"},
        timeout=8,
    )
    resp.raise_for_status()
    filtered = [
        (str(item["id"]), item)
        for item in (resp.json().get("data") or [])
        if isinstance(item, dict) and item.get("id") and not is_excluded_model(str(item["id"]), excludes)
    ]
    return filtered, f"live /models ({len(filtered)} models)"


def discover_provider_models(
    entry: dict[str, Any],
    api_key: str | None,
    *,
    fetch_live: bool,
    include_unfunded: bool,
) -> tuple[list[tuple[str, str, dict[str, Any]]], str]:
    """Return ([(strix_model, raw_id, meta), ...], discovery_note) for one provider."""
    name = str(entry.get("name") or "").lower()
    default_model = str(entry.get("model") or "").strip()
    extra_fallbacks = [str(m) for m in (entry.get("fallback_models") or []) if m]
    excludes = [str(x) for x in (entry.get("exclude_patterns") or [])]

    def static_list(note: str) -> tuple[list[tuple[str, str, dict[str, Any]]], str]:
        raw_list = [m for m in [default_model, *extra_fallbacks] if m]
        return [(m, m.split("/", 1)[-1], {}) for m in raw_list], note

    if str(entry.get("auth_type", "api_key")).lower() == "subscription":
        return static_list("subscription static list")

    if not fetch_live or not entry.get("auto_discover", True) or not api_key:
        return static_list("static config")

    try:
        if name == "openrouter":
            raw_models, note = _fetch_openrouter_models(api_key, include_unfunded=include_unfunded, excludes=excludes)
        elif name == "openai":
            raw_models, note = _fetch_openai_models(api_key, excludes=excludes)
        elif name == "gemini":
            raw_models, note = _fetch_gemini_models(api_key, excludes=excludes)
        elif name == "deepseek":
            raw_models, note = _fetch_deepseek_models(api_key, excludes=excludes)
        elif name == "groq":
            raw_models, note = _fetch_groq_models(api_key, excludes=excludes)
        else:
            return static_list("static config (unsupported live discovery)")
    except Exception as exc:
        return static_list(f"live fetch fallback ({type(exc).__name__})")

    if not raw_models:
        return static_list("live /models empty -> static fallback")

    prefix = name + "/"
    formatted = [
        (m_id if m_id.startswith(prefix) else f"{prefix}{m_id}", m_id, meta)
        for m_id, meta in raw_models
    ]
    return formatted, note


def build_candidate_queue(
    providers: list[dict[str, Any]],
    *,
    fetch_live: bool = True,
    mode: str = "best-global",
    max_per_provider: int | None = None,
    include_unfunded: bool = False,
) -> tuple[list[str], list[ModelCandidate]]:
    """Discover, score, and order all runnable model candidates across providers."""
    status_lines: list[str] = []
    candidates: list[ModelCandidate] = []

    for order_idx, entry in enumerate(providers):
        name = str(entry.get("name") or f"provider-{order_idx + 1}").lower()
        ready, source, secret, env_name = resolve_provider_credential(entry)
        if not ready:
            status_lines.append(f"  [SKIP ] {name:<10} ({source})")
            continue

        discovered, note = discover_provider_models(
            entry,
            secret,
            fetch_live=fetch_live,
            include_unfunded=include_unfunded,
        )
        per_cap = max_per_provider or int(entry.get("max_models_per_provider") or 6)
        extra_env = entry.get("extra_env") if isinstance(entry.get("extra_env"), dict) else {}

        per_provider: list[ModelCandidate] = []
        seen_models: set[str] = set()
        for strix_model, raw_id, meta in discovered:
            if strix_model in seen_models:
                continue
            seen_models.add(strix_model)
            per_provider.append(
                ModelCandidate(
                    provider_name=name,
                    provider_order=order_idx,
                    strix_model=strix_model,
                    raw_model_id=raw_id,
                    score=score_model(name, raw_id, meta),
                    source=source,
                    discovery_note=note,
                    api_key=secret,
                    api_key_env=env_name,
                    extra_env=extra_env,
                )
            )

        per_provider.sort(key=lambda c: c.score, reverse=True)
        selected = per_provider[:per_cap]
        top_label = selected[0].strix_model if selected else "-"
        status_lines.append(f"  [READY] {name:<10} {source:<22} -> {note}; top={top_label} (kept {len(selected)})")
        candidates.extend(selected)

    if mode == "best-global":
        candidates.sort(key=lambda c: (-c.score, c.provider_order))
    else:
        candidates.sort(key=lambda c: (c.provider_order, -c.score))

    return status_lines, candidates


def build_attempt_env(candidate: ModelCandidate | dict[str, Any], api_key: str | None = None) -> dict[str, str]:
    """Build an isolated environment dict for one Strix invocation."""
    env = os.environ.copy()
    for key in PROVIDER_ENV_KEYS_TO_CLEAR:
        env.pop(key, None)

    if isinstance(candidate, ModelCandidate):
        model = candidate.strix_model
        key_val = candidate.api_key
        env_name = candidate.api_key_env
        extra_env = candidate.extra_env
    else:
        model = str(candidate["model"])
        key_val = api_key
        raw_env = str(candidate.get("api_key_env") or "")
        env_name = raw_env if ENV_NAME_RE.match(raw_env) else None
        extra_env = candidate.get("extra_env") or {}

    env["STRIX_LLM"] = model
    if not env.get("STRIX_SKILLS_DIR") and DEFAULT_CUSTOM_SKILLS_DIR.is_dir():
        env["STRIX_SKILLS_DIR"] = str(DEFAULT_CUSTOM_SKILLS_DIR)

    if key_val:
        env["LLM_API_KEY"] = key_val
        if env_name:
            env[env_name] = key_val
        if env_name == "GEMINI_API_KEY":
            env["GOOGLE_API_KEY"] = key_val

    if isinstance(extra_env, dict):
        for k, v in extra_env.items():
            env[str(k)] = str(v)

    return env


def snapshot_runs(runs_dir: Path) -> set[str]:
    """Return existing run folder names under ./strix_runs."""
    if not runs_dir.is_dir():
        return set()
    return {p.name for p in runs_dir.iterdir() if p.is_dir()}


def find_new_incomplete_run(runs_dir: Path, before: set[str]) -> str | None:
    """Return newly created run dir name if its run.json is not completed."""
    after = snapshot_runs(runs_dir)
    created = sorted(after - before)
    if not created:
        return None
    candidate = runs_dir / created[-1]
    run_json = candidate / "run.json"
    if not run_json.exists():
        return candidate.name
    try:
        status = json.loads(run_json.read_text(encoding="utf-8")).get("status")
    except (OSError, json.JSONDecodeError):
        return candidate.name
    return None if status == "completed" else candidate.name


def strip_target_flags(args: list[str]) -> list[str]:
    """Remove fresh-run target flags when switching to --resume."""
    cleaned: list[str] = []
    skip_next = False
    value_flags = {"-t", "--target", "--target-list", "-r", "--resume"}
    for token in args:
        if skip_next:
            skip_next = False
            continue
        if token in value_flags:
            skip_next = True
            continue
        if token.startswith(("--target=", "--target-list=", "--resume=")):
            continue
        cleaned.append(token)
    return cleaned


def run_with_capture(cmd: list[str], env: dict[str, str]) -> tuple[int, str]:
    """Execute Strix while streaming output live and capturing tail text."""
    lines: list[str] = []
    proc = subprocess.Popen(
        cmd,
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8",
        errors="replace",
        bufsize=1,
    )
    assert proc.stdout is not None
    for line in proc.stdout:
        sys.stdout.write(line)
        sys.stdout.flush()
        lines.append(line)
        if len(lines) > 400:
            lines.pop(0)
    code = proc.wait()
    return code, "".join(lines)


def parse_args(argv: list[str]) -> tuple[argparse.Namespace, list[str]]:
    """Parse wrapper arguments and leave all Strix arguments intact."""
    parser = argparse.ArgumentParser(
        prog="strix_fallback.py",
        description="Run Strix OSS CLI with live /models discovery and automatic failover.",
        allow_abbrev=False,
    )
    parser.add_argument(
        "--providers-file",
        type=Path,
        default=DEFAULT_PROVIDERS_FILE,
        help=f"Providers config JSON (default: {DEFAULT_PROVIDERS_FILE})",
    )
    parser.add_argument(
        "--strix-exe",
        type=Path,
        default=DEFAULT_STRIX_EXE,
        help=f"Path to strix executable (default: {DEFAULT_STRIX_EXE})",
    )
    parser.add_argument(
        "--mode",
        choices=("best-global", "by-provider"),
        default="best-global",
        help="Model ranking order: 'best-global' across all providers (default) or 'by-provider'.",
    )
    parser.add_argument(
        "--max-per-provider",
        type=int,
        default=None,
        help="Maximum top models kept per provider (default: per-provider config or 6).",
    )
    parser.add_argument(
        "--no-fetch-models",
        action="store_true",
        help="Skip live /models API discovery and use static fallback entries in providers.json.",
    )
    parser.add_argument(
        "--include-unfunded",
        action="store_true",
        help="Include OpenRouter paid models even when credits are zero.",
    )
    parser.add_argument(
        "--list-models",
        action="store_true",
        help="Fetch live /models, print the ranked queue, and exit.",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Alias for --list-models; shows live provider status, ranked queue, and forwarded args.",
    )
    parser.add_argument(
        "--fallback-on-any-error",
        action="store_true",
        help="Fall over on any non-0/2 exit code, not only quota/credit/rate/auth errors.",
    )
    parser.add_argument(
        "--no-auto-resume",
        action="store_true",
        help="Do not pass -r <run_name> automatically if a failed model left a partial run.",
    )
    return parser.parse_known_args(argv)


def main(argv: list[str] | None = None) -> int:
    ns, strix_args = parse_args(sys.argv[1:] if argv is None else argv)
    if strix_args and strix_args[0] == "--":
        strix_args = strix_args[1:]

    providers = load_providers(ns.providers_file)
    status_lines, queue = build_candidate_queue(
        providers,
        fetch_live=not ns.no_fetch_models,
        mode=ns.mode,
        max_per_provider=ns.max_per_provider,
        include_unfunded=ns.include_unfunded,
    )

    print(f"[strix-fallback] Providers config: {ns.providers_file} (mode={ns.mode})")
    for line in status_lines:
        print(line)

    print(f"[strix-fallback] Ranked failover queue ({len(queue)} candidates):")
    for idx, cand in enumerate(queue, start=1):
        print(f"  {idx:>2}. score={cand.score:>5.1f}  [{cand.provider_name:<10}] {cand.strix_model}")

    if ns.dry_run or ns.list_models:
        if strix_args:
            print(f"[strix-fallback] Would forward args: {' '.join(strix_args)}")
        return 0 if queue else 1

    if not queue:
        print(
            "[strix-fallback] ERROR: No ready models/providers found. Sign in with "
            "`strix auth login chatgpt` or add API keys to ~/.strix/providers.json.",
            file=sys.stderr,
        )
        return 1

    if not strix_args:
        print("[strix-fallback] Pass Strix arguments after flags, e.g.: -n -t ./ --max-budget 5", file=sys.stderr)
        return 1

    if not ns.strix_exe.exists():
        print(f"[strix-fallback] ERROR: Strix binary not found at {ns.strix_exe}", file=sys.stderr)
        return 1

    runs_dir = Path.cwd() / "strix_runs"
    resume_run: str | None = None
    exhausted_providers: set[str] = set()

    for attempt_idx, cand in enumerate(queue, start=1):
        if cand.provider_name in exhausted_providers:
            continue

        run_args = list(strix_args)
        if resume_run:
            run_args = [*strip_target_flags(run_args), "-r", resume_run]

        print(
            f"\n[strix-fallback] Attempt {attempt_idx}/{len(queue)}: "
            f"{cand.strix_model} (provider={cand.provider_name}, score={cand.score:.1f})"
        )
        before_runs = snapshot_runs(runs_dir)
        env = build_attempt_env(cand)
        code, output_tail = run_with_capture([str(ns.strix_exe), *run_args], env)

        if code in SUCCESS_EXIT_CODES:
            return code

        if not ns.no_auto_resume and not resume_run:
            resume_run = find_new_incomplete_run(runs_dir, before_runs)

        if PROVIDER_FATAL_PATTERN.search(output_tail):
            exhausted_providers.add(cand.provider_name)
            print(
                f"\n[strix-fallback] Provider '{cand.provider_name}' hit billing/auth/quota limit; "
                "skipping its remaining models and failing over...",
                file=sys.stderr,
            )
            continue

        should_failover = ns.fallback_on_any_error or bool(FAILOVER_PATTERN.search(output_tail))
        if should_failover:
            print(
                f"\n[strix-fallback] Model {cand.strix_model} failed (exit={code}); failing over to next best model...",
                file=sys.stderr,
            )
            continue

        return code

    print("[strix-fallback] ERROR: All ranked models/providers were exhausted without completing the scan.", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
