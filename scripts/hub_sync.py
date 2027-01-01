#!/usr/bin/env python3
"""Bidirectional sync engine between Antigravity Agents Hub and OpenCode.

Keeps rules, MCP servers, skills, subagents, and commands synchronized without
clobbering OpenCode's provider-managed `opencode.json`.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import sys
from pathlib import Path
from typing import Any

HUB_ROOT = Path(__file__).resolve().parent.parent
STATE_FILE = HUB_ROOT / ".hub-sync-state.json"


def _agent_path(agent: str, *parts: str) -> str:
    return str(HUB_ROOT / "agents" / agent / Path(*parts))


def _venv_bin(agent: str, win_rel: str, posix_rel: str) -> str:
    rel = win_rel if os.name == "nt" else posix_rel
    return str(HUB_ROOT / "agents" / agent / ".venv" / rel)

AGY_ROOT = Path.home() / ".gemini" / "config"
AGY_HUB_RULES = AGY_ROOT / "plugins" / "agents-hub" / "rules" / "AGENTS.md"
AGY_HUB_MCP = AGY_ROOT / "plugins" / "agents-hub" / "mcp_config.json"
AGY_GLOBAL_MCP = AGY_ROOT / "mcp_config.json"
AGY_SKILLS_DIR = AGY_ROOT / "skills"
AGY_PLUGINS_DIR = AGY_ROOT / "plugins"

OC_ROOT = Path.home() / ".config" / "opencode"
OC_CONFIG_JSON = OC_ROOT / "opencode.json"
OC_CONFIG_JSONC = OC_ROOT / "opencode.jsonc"
OC_RULES = OC_ROOT / "AGENTS.md"
OC_SKILLS_DIR = OC_ROOT / "skills"
OC_AGENTS_DIR = OC_ROOT / "agents"
OC_COMMANDS_DIR = OC_ROOT / "commands"

DSH_ROOT = Path(os.environ.get("DSH_HOME") or (Path.home() / ".dsh"))
DSH_SKILLS_DIR = DSH_ROOT / "skills"
DSH_RULES = DSH_ROOT / "AGENTS.md"
UNIVERSAL_SKILLS_DIR = Path(os.environ.get("DSH_AGENTS_HOME") or (Path.home() / ".agents")) / "skills"

CHROME_DEVTOOLS_ENTRY = (
    HUB_ROOT
    / "agents"
    / "ui-ux-pro-max"
    / "node_modules"
    / "chrome-devtools-mcp"
    / "out"
    / "Default"
    / "gen"
    / "src"
    / "bin"
    / "chrome-devtools-mcp.js"
)

HUB_SYNC_MARKER_RE = re.compile(r"<!--\s*hub-sync-source:\s*(.+?)\s*-->")


def strip_jsonc(raw: str) -> str:
    """Strip // comments, /* */ comments, and trailing commas from JSONC safely."""
    out: list[str] = []
    i = 0
    n = len(raw)
    in_str = False
    esc = False
    while i < n:
        ch = raw[i]
        if in_str:
            out.append(ch)
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            i += 1
            continue
        if ch == '"':
            in_str = True
            out.append(ch)
            i += 1
        elif ch == "/" and i + 1 < n and raw[i + 1] == "/":
            i += 2
            while i < n and raw[i] not in "\r\n":
                i += 1
        elif ch == "/" and i + 1 < n and raw[i + 1] == "*":
            i += 2
            while i + 1 < n and not (raw[i] == "*" and raw[i + 1] == "/"):
                i += 1
            i += 2
        else:
            out.append(ch)
            i += 1
    cleaned = "".join(out)
    return re.sub(r",(\s*[}\]])", r"\1", cleaned)


def load_jsonc(path: Path, default: Any = None) -> dict[str, Any]:
    if not path.exists():
        return dict(default or {})
    text = path.read_text(encoding="utf-8-sig", errors="replace").strip()
    if not text:
        return dict(default or {})
    return json.loads(strip_jsonc(text))


def write_json_utf8(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    if path.exists():
        existing = path.read_text(encoding="utf-8-sig", errors="replace")
        if existing == raw:
            return
    path.write_text(raw, encoding="utf-8")


def write_text_if_changed(path: Path, content: str) -> bool:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        try:
            if path.read_text(encoding="utf-8") == content:
                return False
        except OSError:
            pass
    path.write_text(content, encoding="utf-8")
    return True


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_obj(obj: Any) -> str:
    return sha256_bytes(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode("utf-8"))


def normalize_skill_name(raw: str) -> str:
    s = raw.strip().lower().replace("_", "-").replace(" ", "-")
    s = re.sub(r"[^a-z0-9-]+", "-", s)
    s = re.sub(r"-{2,}", "-", s).strip("-")
    return s[:64] or "custom-skill"


def parse_frontmatter(md_text: str) -> tuple[dict[str, str], str]:
    """Parse minimal YAML frontmatter block cleanly without requiring PyYAML."""
    if not md_text.startswith("---"):
        return {}, md_text
    lines = md_text.splitlines(keepends=True)
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return {}, md_text
    fm_raw = "".join(lines[1:end_idx])
    body = "".join(lines[end_idx + 1 :]).lstrip("\r\n")
    meta: dict[str, str] = {}
    key: str | None = None
    buf: list[str] = []
    for line in fm_raw.splitlines():
        if re.match(r"^[A-Za-z0-9_-]+\s*:", line) and not line.startswith((" ", "\t")):
            if key is not None:
                meta[key] = " ".join(x.strip() for x in buf if x.strip()).strip().strip('"\'')
            k, v = line.split(":", 1)
            key = k.strip()
            v = v.strip()
            buf = [] if v in (">-", "|", ">", "|-") else [v]
        elif key is not None and (line.startswith((" ", "\t")) or not line.strip()):
            buf.append(line.strip())
    if key is not None:
        meta[key] = " ".join(x.strip() for x in buf if x.strip()).strip().strip('"\'')
    return meta, body


def render_frontmatter(name: str, description: str) -> str:
    desc = " ".join(description.split())
    if len(desc) > 1024:
        desc = desc[:1021] + "..."
    if not desc:
        desc = f"Global hub skill for {name}."
    safe_desc = desc.replace("\\", "\\\\").replace('"', '\\"')
    return f'---\nname: {name}\ndescription: "{safe_desc}"\n---\n\n'


def agy_mcp_to_canonical(entry: dict[str, Any]) -> dict[str, Any] | None:
    if not isinstance(entry, dict):
        return None
    timeout_ms: int | None = None
    if isinstance(entry.get("timeoutSeconds"), (int, float)) and entry["timeoutSeconds"] > 0:
        timeout_ms = int(entry["timeoutSeconds"] * 1000)
    if "serverUrl" in entry or "url" in entry:
        url = str(entry.get("serverUrl") or entry.get("url") or "").strip()
        if not url:
            return None
        res: dict[str, Any] = {"type": "remote", "url": url}
        headers = entry.get("headers")
        if isinstance(headers, dict) and headers:
            res["headers"] = headers
        if timeout_ms is not None:
            res["timeout"] = timeout_ms
        return res
    if "command" in entry:
        cmd = str(entry.get("command") or "").strip()
        args = [str(a) for a in (entry.get("args") or [])]
        if not cmd:
            return None
        joined = " ".join([cmd, *args]).lower()
        if "sidecars/" in joined or "sidecars\\" in joined:
            return None
        res = {"type": "local", "command": [cmd, *args]}
        env = entry.get("env")
        if isinstance(env, dict) and env:
            res["environment"] = {str(k): str(v) for k, v in env.items()}
        if timeout_ms is not None:
            res["timeout"] = timeout_ms
        return res
    return None


def oc_mcp_to_canonical(entry: dict[str, Any]) -> dict[str, Any] | None:
    if not isinstance(entry, dict):
        return None
    t = entry.get("type")
    if t == "remote" and entry.get("url"):
        res: dict[str, Any] = {
            "type": "remote",
            "url": str(entry["url"]),
        }
        if entry.get("disabled"):
            res["disabled"] = True
        if isinstance(entry.get("headers"), dict) and entry["headers"]:
            res["headers"] = entry["headers"]
        if "oauth" in entry:
            res["oauth"] = entry["oauth"]
        for opt_k in ("timeout", "codemode", "enabled", "pool", "protocol"):
            if opt_k in entry:
                res[opt_k] = entry[opt_k]
        return res
    if t == "local" and isinstance(entry.get("command"), list) and entry["command"]:
        res = {
            "type": "local",
            "command": [str(x) for x in entry["command"]],
        }
        if entry.get("disabled"):
            res["disabled"] = True
        if isinstance(entry.get("environment"), dict) and entry["environment"]:
            res["environment"] = {str(k): str(v) for k, v in entry["environment"].items()}
        for opt_k in ("timeout", "cwd", "codemode", "enabled", "pool", "protocol"):
            if opt_k in entry:
                res[opt_k] = entry[opt_k]
        return res
    return None


def canonical_to_agy(entry: dict[str, Any]) -> dict[str, Any]:
    timeout_sec: int | None = None
    if isinstance(entry.get("timeout"), (int, float)) and entry["timeout"] > 0:
        timeout_sec = max(1, int(round(entry["timeout"] / 1000)))
    if entry["type"] == "remote":
        out: dict[str, Any] = {"serverUrl": entry["url"]}
        if entry.get("headers"):
            out["headers"] = entry["headers"]
        if timeout_sec is not None:
            out["timeoutSeconds"] = timeout_sec
        return out
    cmd_list = list(entry["command"])
    out = {"command": cmd_list[0], "args": cmd_list[1:]}
    if timeout_sec is not None:
        out["timeoutSeconds"] = timeout_sec
    if entry.get("environment"):
        out["env"] = entry["environment"]
    return out


def sync_rules(state: dict[str, Any], force_direction: str | None) -> list[str]:
    logs: list[str] = []
    rstate = state.setdefault("rules", {})
    agy_exists = AGY_HUB_RULES.exists()
    oc_exists = OC_RULES.exists()

    agy_hash = sha256_bytes(AGY_HUB_RULES.read_bytes()) if agy_exists else None
    oc_hash = sha256_bytes(OC_RULES.read_bytes()) if oc_exists else None
    prev_agy = rstate.get("agy_hash")
    prev_oc = rstate.get("oc_hash")

    winner: str | None = None
    if force_direction == "from-antigravity" and agy_exists:
        winner = "agy"
    elif force_direction == "from-opencode" and oc_exists:
        winner = "oc"
    elif agy_exists and not oc_exists:
        winner = "agy"
    elif oc_exists and not agy_exists:
        winner = "oc"
    elif not agy_exists and not oc_exists and (HUB_ROOT / "AGENTS.md").exists():
        OC_RULES.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(HUB_ROOT / "AGENTS.md", OC_RULES)
        logs.append("rules: Hub AGENTS.md -> OpenCode AGENTS.md")
    elif agy_exists and oc_exists and agy_hash != oc_hash:
        agy_changed = agy_hash != prev_agy
        oc_changed = oc_hash != prev_oc
        if oc_changed and not agy_changed:
            winner = "oc"
        elif agy_changed and not oc_changed:
            winner = "agy"
        else:
            winner = "oc" if OC_RULES.stat().st_mtime > AGY_HUB_RULES.stat().st_mtime else "agy"

    if winner == "agy":
        OC_RULES.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(AGY_HUB_RULES, OC_RULES)
        logs.append("rules: Antigravity -> OpenCode AGENTS.md")
    elif winner == "oc":
        AGY_HUB_RULES.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(OC_RULES, AGY_HUB_RULES)
        logs.append("rules: OpenCode -> Antigravity AGENTS.md")

    rstate["agy_hash"] = sha256_bytes(AGY_HUB_RULES.read_bytes()) if AGY_HUB_RULES.exists() else None
    rstate["oc_hash"] = sha256_bytes(OC_RULES.read_bytes()) if OC_RULES.exists() else None
    return logs


def sync_mcps(
    state: dict[str, Any],
    oc_cfg: dict[str, Any],
    force_direction: str | None,
) -> list[str]:
    logs: list[str] = []
    hub_raw = load_jsonc(AGY_HUB_MCP, {"mcpServers": {}})
    glob_raw = load_jsonc(AGY_GLOBAL_MCP, {"mcpServers": {}})
    hub_servers: dict[str, Any] = dict(hub_raw.get("mcpServers") or {})
    glob_servers: dict[str, Any] = dict(glob_raw.get("mcpServers") or {})

    # Read Antigravity domain plugin MCPs (read-only import into OpenCode)
    plugin_mcps: dict[str, dict[str, Any]] = {}
    for pname, key in (("figma", "figma"), ("vercel-plugin", "vercel")):
        pfile = AGY_PLUGINS_DIR / pname / "mcp_config.json"
        pdata = load_jsonc(pfile, {})
        srv = (pdata.get("mcpServers") or {}).get(key)
        c = agy_mcp_to_canonical(srv) if srv else None
        if c:
            plugin_mcps[key] = c

    agy_map: dict[str, tuple[str, dict[str, Any]]] = {}
    for k, v in plugin_mcps.items():
        agy_map[k] = ("plugin", v)
    for k, v in glob_servers.items():
        c = agy_mcp_to_canonical(v)
        if c:
            agy_map[k] = ("global", c)
    for k, v in hub_servers.items():
        c = agy_mcp_to_canonical(v)
        if c:
            agy_map[k] = ("hub", c)

    # Read OpenCode MCP servers from BOTH opencode.jsonc (`mcp.servers` or legacy flat) AND opencode.json (`opencode mcp add` writes there!)
    oc_mcp_block = dict(oc_cfg.get("mcp") or {})
    oc_mcp_raw: dict[str, Any] = dict(oc_mcp_block.get("servers") or {})
    if not oc_mcp_raw and isinstance(oc_mcp_block, dict):
        oc_mcp_raw = {k: v for k, v in oc_mcp_block.items() if isinstance(v, dict) and "type" in v}

    oc_json_raw: dict[str, Any] = {}
    oc_json_servers: dict[str, Any] = {}
    if OC_CONFIG_JSON.exists():
        oc_json_raw = load_jsonc(OC_CONFIG_JSON, {})
        oc_json_servers = dict(((oc_json_raw.get("mcp") or {}).get("servers")) or {})
        for k, v in oc_json_servers.items():
            oc_mcp_raw[k] = v

    oc_map: dict[str, dict[str, Any]] = {}
    for k, v in oc_mcp_raw.items():
        c = oc_mcp_to_canonical(v)
        if c:
            oc_map[k] = c

    prev_mcps: dict[str, Any] = state.setdefault("mcps", {})
    agy_mtime = max(
        AGY_HUB_MCP.stat().st_mtime if AGY_HUB_MCP.exists() else 0.0,
        AGY_GLOBAL_MCP.stat().st_mtime if AGY_GLOBAL_MCP.exists() else 0.0,
    )
    oc_mtime = max(
        OC_CONFIG_JSONC.stat().st_mtime if OC_CONFIG_JSONC.exists() else 0.0,
        OC_CONFIG_JSON.stat().st_mtime if OC_CONFIG_JSON.exists() else 0.0,
    )

    oc_only_names = {"chrome-devtools", "dsh-cua", "opencode-lsp", "opencode-office", "opencode-team-dag"}
    all_names = sorted(set(agy_map) | set(oc_map) | set(prev_mcps))
    new_prev: dict[str, Any] = {}
    hub_dirty = False
    glob_dirty = False

    for name in all_names:
        if name in oc_only_names:
            if name in oc_map:
                new_prev[name] = {"scope": "oc-only", "sig": sha256_obj(oc_map[name])}
            continue

        agy_entry = agy_map.get(name)
        oc_entry = oc_map.get(name)
        prev = prev_mcps.get(name) or {}
        prev_sig = prev.get("sig")
        agy_sig = sha256_obj(agy_entry[1]) if agy_entry else None
        oc_sig = sha256_obj(oc_entry) if oc_entry else None

        if agy_sig == oc_sig and agy_entry is not None:
            new_prev[name] = {"scope": agy_entry[0], "sig": agy_sig}
            continue

        # Determine direction
        agy_changed = agy_sig != prev_sig
        oc_changed = oc_sig != prev_sig

        pick = None
        if force_direction == "from-antigravity":
            pick = "agy" if agy_entry else "del-oc"
        elif force_direction == "from-opencode":
            pick = "oc" if oc_entry else "del-agy"
        elif agy_changed and not oc_changed:
            pick = "agy" if agy_entry else "del-oc"
        elif oc_changed and not agy_changed:
            pick = "oc" if oc_entry else "del-agy"
        else:
            if agy_entry and not oc_entry and not prev:
                pick = "agy"
            elif oc_entry and not agy_entry and not prev:
                pick = "oc"
            elif oc_mtime > agy_mtime:
                pick = "oc" if oc_entry else "del-agy"
            else:
                pick = "agy" if agy_entry else "del-oc"

        if pick == "agy" and agy_entry:
            scope, canon = agy_entry
            oc_cfg_entry = dict(canon)
            # Preserve user's disabled toggle if already present in OpenCode
            if name in oc_map and oc_map[name].get("disabled"):
                oc_cfg_entry["disabled"] = True
            oc_map[name] = oc_cfg_entry
            new_prev[name] = {"scope": scope, "sig": sha256_obj(oc_cfg_entry)}
            logs.append(f"mcp: {name} ({scope}) Antigravity -> OpenCode")
        elif pick == "del-oc":
            oc_map.pop(name, None)
            if name in oc_json_servers:
                oc_json_servers.pop(name, None)
            logs.append(f"mcp: removed {name} from OpenCode")
        elif pick == "oc" and oc_entry:
            scope = prev.get("scope") or (agy_entry[0] if agy_entry else "global")
            if scope == "plugin":
                scope = "global"
            agy_conv = canonical_to_agy(oc_entry)
            if scope == "hub":
                hub_servers[name] = agy_conv
                hub_dirty = True
            else:
                glob_servers[name] = agy_conv
                glob_dirty = True
            new_prev[name] = {"scope": scope, "sig": oc_sig}
            logs.append(f"mcp: {name} ({scope}) OpenCode -> Antigravity")
        elif pick == "del-agy":
            scope = prev.get("scope", "global")
            if scope == "hub" and name in hub_servers:
                hub_servers.pop(name, None)
                hub_dirty = True
                logs.append(f"mcp: removed {name} from Antigravity hub")
            elif name in glob_servers:
                glob_servers.pop(name, None)
                glob_dirty = True
                logs.append(f"mcp: removed {name} from Antigravity global")

    # Ensure OpenCode browser parity MCP (`chrome-devtools` on D:) exists by default
    if "chrome-devtools" not in oc_map and CHROME_DEVTOOLS_ENTRY.exists():
        oc_map["chrome-devtools"] = {
            "type": "local",
            "command": ["node", str(CHROME_DEVTOOLS_ENTRY)],
        }
        new_prev["chrome-devtools"] = {"scope": "oc-only", "sig": sha256_obj(oc_map["chrome-devtools"])}
        logs.append("mcp: added chrome-devtools (D:) to OpenCode for browser parity")

    if hub_dirty:
        hub_raw["mcpServers"] = hub_servers
        write_json_utf8(AGY_HUB_MCP, hub_raw)
    if glob_dirty:
        glob_raw["mcpServers"] = glob_servers
        write_json_utf8(AGY_GLOBAL_MCP, glob_raw)

    # Order cleanly under `mcp.servers` (matching rune-opencode v2.6.7 native schema!)
    oc_cfg["mcp"] = {"servers": {k: oc_map[k] for k in sorted(oc_map)}}
    state["mcps"] = new_prev
    return logs


def collect_antigravity_skills(include_science: bool = False) -> dict[str, tuple[str, Path]]:
    """Map normalized skill name -> (source_label, path_to_SKILL_md)."""
    skills: dict[str, tuple[str, Path]] = {}

    # 1. Domain plugin skills first (so hub agents/skills take precedence if names overlap)
    plugin_groups = ["figma", "supabase", "vercel-plugin", "android-cli-plugin"]
    if include_science:
        plugin_groups.extend(["chemistry", "genomics", "scientific-literature", "structural-biology", "science-overview"])

    for pgroup in plugin_groups:
        sdir = AGY_PLUGINS_DIR / pgroup / "skills"
        if not sdir.exists():
            continue
        root_md = sdir / "SKILL.md"
        if root_md.exists():
            meta, _ = parse_frontmatter(root_md.read_text(encoding="utf-8", errors="replace"))
            name = normalize_skill_name(meta.get("name") or pgroup.replace("-plugin", ""))
            skills[name] = (f"plugin:{pgroup}", root_md)
        for sub in sorted(sdir.iterdir()):
            if sub.is_dir() and (sub / "SKILL.md").exists():
                md = sub / "SKILL.md"
                meta, _ = parse_frontmatter(md.read_text(encoding="utf-8", errors="replace"))
                name = normalize_skill_name(meta.get("name") or sub.name)
                skills[name] = (f"plugin:{pgroup}", md)

    # 2. Markova Memory + any user skills in ~/.gemini/config/skills
    if AGY_SKILLS_DIR.exists():
        for sub in sorted(AGY_SKILLS_DIR.iterdir()):
            if sub.is_dir() and (sub / "SKILL.md").exists():
                md = sub / "SKILL.md"
                meta, _ = parse_frontmatter(md.read_text(encoding="utf-8", errors="replace"))
                name = normalize_skill_name(meta.get("name") or sub.name)
                skills[name] = ("agy-skill", md)

    # 3. Pure Skills in d:\Projects\Agents\skills\ (only active ones with root SKILL.md)
    pure_root = HUB_ROOT / "skills"
    if pure_root.exists():
        for sub in sorted(pure_root.iterdir()):
            if sub.name in {"legacy-seo", "legacy-loose"}:
                continue
            if sub.is_dir() and (sub / "SKILL.md").exists():
                md = sub / "SKILL.md"
                meta, _ = parse_frontmatter(md.read_text(encoding="utf-8", errors="replace"))
                name = normalize_skill_name(meta.get("name") or sub.name)
                skills[name] = ("skills-hub", md)

    # 4. Hub Agents in d:\Projects\Agents\agents\
    agents_root = HUB_ROOT / "agents"
    if agents_root.exists():
        for sub in sorted(agents_root.iterdir()):
            if sub.is_dir() and (sub / "SKILL.md").exists():
                md = sub / "SKILL.md"
                meta, _ = parse_frontmatter(md.read_text(encoding="utf-8", errors="replace"))
                name = normalize_skill_name(meta.get("name") or sub.name)
                skills[name] = ("agents-hub", md)

    return skills


def sync_skills(state: dict[str, Any], include_science: bool = False) -> list[str]:
    logs: list[str] = []
    OC_SKILLS_DIR.mkdir(parents=True, exist_ok=True)
    prev_oc_user = set(state.get("oc_user_skills") or [])

    # 1. Detect OpenCode user-created skills (without hub-sync-source marker) FIRST
    current_oc_user: dict[str, Path] = {}
    for child in sorted(OC_SKILLS_DIR.iterdir()):
        if not child.is_dir():
            continue
        md = child / "SKILL.md"
        if not md.exists():
            continue
        txt = md.read_text(encoding="utf-8", errors="replace")
        if not HUB_SYNC_MARKER_RE.search(txt):
            current_oc_user[child.name] = child

    reversed_count = 0
    removed_count = 0

    # Mirror deleted OpenCode user skills back to Antigravity ~/.gemini/config/skills/
    for gone_name in sorted(prev_oc_user - set(current_oc_user)):
        agy_gone = AGY_SKILLS_DIR / gone_name
        if agy_gone.exists() and agy_gone.is_dir():
            shutil.rmtree(agy_gone, ignore_errors=True)
            removed_count += 1

    # Mirror new/updated OpenCode user skills to Antigravity ~/.gemini/config/skills/
    for uname, udir in sorted(current_oc_user.items()):
        md = udir / "SKILL.md"
        agy_dest = AGY_SKILLS_DIR / uname
        if not agy_dest.exists():
            shutil.copytree(udir, agy_dest)
            reversed_count += 1
        else:
            dst_md = agy_dest / "SKILL.md"
            if not dst_md.exists() or md.stat().st_mtime > dst_md.stat().st_mtime:
                shutil.copytree(udir, agy_dest, dirs_exist_ok=True)
                reversed_count += 1

    state["oc_user_skills"] = sorted(current_oc_user)

    # 2. Collect Antigravity/Hub skills and mirror into OpenCode (preserving OpenCode user-owned dirs)
    target_skills = collect_antigravity_skills(include_science=include_science)

    synced_count = 0
    for name, (source_label, src_md) in sorted(target_skills.items()):
        if name in current_oc_user:
            continue
        raw = src_md.read_text(encoding="utf-8", errors="replace")
        meta, body = parse_frontmatter(raw)
        desc = meta.get("description") or f"{name} ({source_label})"
        src_dir = src_md.parent
        if source_label == "agents-hub":
            hub_role = f"Hub Agent (`agents/{name}/`) — also registered as OpenCode subagent `@{name}`"
        elif source_label == "skills-hub":
            hub_role = f"Pure Skill (`skills/{name}/`) — instruction pack (not a subagent)"
        else:
            hub_role = f"Plugin Skill (`{source_label}`)"
        header = (
            f"<!-- hub-sync-source: {src_md} -->\n"
            f"> **Hub Classification:** {hub_role}\n"
            f"> **Canonical Hub Directory:** `{src_dir}` *(resolve relative `./scripts/`, `./references/`, `./skills/`, `./templates/`, and `AGENT.md` paths from this folder)*\n\n"
        )
        rendered = render_frontmatter(name, desc) + header + body
        dest_md = OC_SKILLS_DIR / name / "SKILL.md"
        if write_text_if_changed(dest_md, rendered):
            synced_count += 1

    # 3. Remove orphaned hub-managed wrappers whose Antigravity/Hub source disappeared
    for child in sorted(OC_SKILLS_DIR.iterdir()):
        if not child.is_dir() or child.name in current_oc_user:
            continue
        md = child / "SKILL.md"
        if not md.exists():
            continue
        txt = md.read_text(encoding="utf-8", errors="replace")
        if HUB_SYNC_MARKER_RE.search(txt) and child.name not in target_skills:
            shutil.rmtree(child, ignore_errors=True)
            removed_count += 1

    if synced_count or removed_count or reversed_count:
        logs.append(f"skills: updated={synced_count}, removed={removed_count}, opencode->antigravity={reversed_count}, total_hub={len(target_skills)}")
    return logs


SUBAGENT_SPECS: list[dict[str, str]] = [
    {
        "id": "strix",
        "description": "Autonomous AI pentester, OWASP/API security auditor & autofix agent (Strix via strix_fallback.py + Strix Cloud).",
        "body": (
            f"Read `{_agent_path('strix', 'AGENT.md')}` and `SKILL.md` before running.\n"
            "Run local OSS failover scans with:\n"
            "```powershell\n"
            f'& "{_venv_bin("strix", "Scripts/python.exe", "bin/python")}" "{_agent_path("strix", "scripts", "strix_fallback.py")}" -n -t "<target>" --scan-mode quick\n'
            "```\n"
            "Or use `strix cloud` when Docker is offline."
        ),
    },
    {
        "id": "skillspector",
        "description": "Pre-install security gatekeeper (NVIDIA SkillSpector) for auditing skills, MCP manifests, and repos.",
        "body": (
            f"Read `{_agent_path('skillspector', 'AGENT.md')}` and `SKILL.md` before running.\n"
            "Always inspect target repos/skills using:\n"
            "```powershell\n"
            f'& "{_venv_bin("skillspector", "Scripts/python.exe", "bin/python")}" "{_agent_path("skillspector", "scripts", "skillspector_gate.py")}" "<path>"\n'
            "```\n"
            "Review any HIGH/CRITICAL/MEDIUM findings semantically in code rather than blindly trusting scores."
        ),
    },
    {
        "id": "ui-ux-pro-max",
        "description": "Design-system token generator, 7-skill design suite, shadcn/magic UI builder, 6-viewport WCAG auditor (design-audit.mjs), and Slow-4G CLS video auditor (cls-audit.mjs).",
        "body": (
            f"Read `<active_project>/DESIGN.md` (if present), `{_agent_path('ui-ux-pro-max', 'AGENT.md')}`, and `{_agent_path('ui-ux-pro-max', 'templates', 'cross-agent-pipeline.md')}`.\n"
            "Use `search.py --design-system --tokens css --persist --preview` for tokens, `shadcn`/`magic` MCPs for components, `chrome-devtools` MCP for live checks, and verify with `scripts/design-audit.mjs` + `scripts/cls-audit.mjs`."
        ),
    },
    {
        "id": "taste-skill",
        "description": "Taste Skill v2.5.1 website builder & Chrome CDP verification gate (start.mjs, photos.mjs, icons.mjs, copy-lint.mjs, consistency.mjs, gate.mjs).",
        "body": (
            f"Read `{_agent_path('taste-skill', 'AGENT.md')}` and `{_agent_path('taste-skill', 'skills', 'design-taste-frontend', 'SKILL.md')}`.\n"
            "Invoke scripts from the active project root using `scripts/run_taste.ps1` (Windows) or node scripts directly so `TASTE_SKILL_TMP` and `TASTE_SKILL_RECENT` stay inside the hub."
        ),
    },
    {
        "id": "scroll-craft",
        "description": "Scroll-driven interactive website & video-scrub hero world builder (8 page grammars, FFmpeg encode, shoot.mjs, kie.mjs).",
        "body": (
            f"Read `{_agent_path('scroll-craft', 'AGENT.md')}`, `SKILL.md`, and `<active_project>/DESIGN.md` / `brand-kit.md`.\n"
            f"Run preflight (`doctor.mjs --probe`, `workspace.mjs --ensure`) in the active project root and verify via `shoot.mjs` + `{_agent_path('ui-ux-pro-max', 'scripts', 'design-audit.mjs')}`."
        ),
    },
    {
        "id": "agent-reach",
        "description": "Read-only internet research agent across Web, YouTube transcripts, GitHub, X/Twitter, Reddit, Facebook, Instagram, and podcasts.",
        "body": (
            f"Read `{_agent_path('agent-reach', 'AGENT.md')}` and `SKILL.md` before executing.\n"
            f'Use `"{_venv_bin("agent-reach", "Scripts/agent-reach.exe", "bin/agent-reach")}"` or bundled channel tools; do not modify files outside the active workspace.'
        ),
    },
    {
        "id": "open-seo",
        "description": "SEO, GEO, keyword clustering, competitor analysis & audit specialist combining Hosted openseo MCP + 84 offline seo-frameworks playbooks.",
        "body": (
            f"Read `{_agent_path('open-seo', 'AGENT.md')}` and `{_agent_path('seo-frameworks', 'SKILL.md')}`.\n"
            "Use the `openseo` MCP for live DataForSEO/GSC/AI-visibility queries and `skills/legacy-seo/` for zero-credit GEO/schema/llms.txt checklists."
        ),
    },
    {
        "id": "graphify",
        "description": "Local AST & multi-modal knowledge graph builder + Hosted Graphify Cloud MCP.",
        "body": (
            f"Read `{_agent_path('graphify', 'AGENT.md')}` and `SKILL.md`.\n"
            f'Use `"{_venv_bin("graphify", "Scripts/graphify.exe", "bin/graphify")}"` for local code/doc/video graph generation or the `graphify` MCP.'
        ),
    },
    {
        "id": "omnivoice",
        "description": "600+ language zero-shot TTS, voice cloning & custom voice design engine.",
        "body": (
            f"Read `{_agent_path('omnivoice', 'AGENT.md')}` and `SKILL.md`.\n"
            f'Execute generation using `"{_venv_bin("omnivoice", "Scripts/python.exe", "bin/python")}"` from the active project workspace.'
        ),
    },
    {
        "id": "seo-frameworks",
        "description": "Offline SEO/GEO/AEO frameworks agent bundling 84 playbooks (schema, llms.txt, content briefs, audits) without external API credits.",
        "body": (
            f"Read `{_agent_path('seo-frameworks', 'AGENT.md')}` and `SKILL.md`.\n"
            f"Select matching playbooks from `{HUB_ROOT / 'skills' / 'legacy-seo'}` and run audits/checklists inside the active workspace."
        ),
    },
    {
        "id": "linkedin-skills",
        "description": "12-skill LinkedIn marketing & content ops agent (draft-only by default, optional Publora/Apify/Pixfaro/AI detectors per workspace).",
        "body": (
            f"Read `{_agent_path('linkedin-skills', 'AGENT.md')}` and `SKILL.md`.\n"
            "Run in draft-only mode cleanly by default; follow workspace `.env` setup instructions if Publora/Apify/Pixfaro publishing or analytics are configured."
        ),
    },
    {
        "id": "x-skills",
        "description": "9-skill X (Twitter) growth & content agent (posts, threads, replies, humanizer, hooks, planner, profile audit).",
        "body": (
            f"Read `{_agent_path('x-skills', 'AGENT.md')}` and `SKILL.md`.\n"
            "Run in draft-only mode cleanly by default; check active workspace `.env` before invoking optional Publora/Apify/Pixfaro integrations."
        ),
    },
    {
        "id": "instagram-skills",
        "description": "9-skill Instagram growth agent (captions, carousels, hashtags, humanizer, hooks, planner, profile audit).",
        "body": (
            f"Read `{_agent_path('instagram-skills', 'AGENT.md')}` and `SKILL.md`.\n"
            "Run in draft-only mode cleanly by default; check active workspace `.env` before invoking optional Publora/Apify/Pixfaro integrations."
        ),
    },
    {
        "id": "youtube-skills",
        "description": "9-skill YouTube growth agent (titles, thumbnail briefs, hooks, SEO descriptions, community posts, channel audit).",
        "body": (
            f"Read `{_agent_path('youtube-skills', 'AGENT.md')}` and `SKILL.md`.\n"
            "Run in draft-only mode cleanly by default; use `YOUTUBE_API_KEY` / Publora / Pixfaro only if configured in the active workspace."
        ),
    },
    {
        "id": "tiktok-skills",
        "description": "8-skill TikTok growth agent (3s hooks, trend mapping, captions, humanizer, planner, profile audit).",
        "body": (
            f"Read `{_agent_path('tiktok-skills', 'AGENT.md')}` and `SKILL.md`.\n"
            "Run in draft-only mode cleanly by default; check active workspace `.env` before invoking optional Publora/Apify/Pixfaro integrations."
        ),
    },
    {
        "id": "threads-skills",
        "description": "8-skill Meta Threads growth agent (posts, replies, hooks, humanizer, planner, profile audit).",
        "body": (
            f"Read `{_agent_path('threads-skills', 'AGENT.md')}` and `SKILL.md`.\n"
            "Run in draft-only mode cleanly by default; check active workspace `.env` before invoking optional Publora/Apify/Pixfaro integrations."
        ),
    },
    {
        "id": "facebook-skills",
        "description": "8-skill Facebook Page/Group marketing agent (posts, engagement, hooks, humanizer, Page audit).",
        "body": (
            f"Read `{_agent_path('facebook-skills', 'AGENT.md')}` and `SKILL.md`.\n"
            "Run in draft-only mode cleanly by default; check active workspace `.env` before invoking optional Publora/Apify/Pixfaro integrations."
        ),
    },
    {
        "id": "rea",
        "description": "Reverse Engineer Anything (`rea-agents@7.1.0`, skill v64): analyze shipped binaries, Electron/JS apps, APKs, WASM, PCAPs & AgentEnv captures.",
        "body": (
            f"Read `{_agent_path('rea', 'AGENT.md')}`, `skills/reverse-engineer-anything/SKILL.md`, `skills/kuna-decompiler/SKILL.md`, and `templates/cross-agent-multipliers.md`.\n"
            "Prefer connected `rea` MCP tools (`analyze_javascript_application`, `open_binary`, `inspect_web_page`, `inspect_android_package`, etc.) on Windows or `rea-wsl` MCP for Kali Linux/ELF, Kuna `1.1000`, GDB, Rizin, WABT, and TShark — or run CLI:\n"
            "```powershell\n"
            f'powershell -ExecutionPolicy Bypass -File "{_agent_path("rea", "scripts", "rea_run.ps1")}" <command> [args]\n'
            f'powershell -ExecutionPolicy Bypass -File "{_agent_path("rea", "scripts", "rea_wsl.ps1")}" <command> [args]\n'
            "```\n"
            "Pair with `strix`, `skillspector`, `graphify`, `prompt-master`, and `taste-skill` / `ui-ux-pro-max` via `cross-agent-multipliers.md`."
        ),
    },
    {
        "id": "brag",
        "description": "Launch Video Agent (latent-spaces/brag v0.6.0 + hyperframes@0.10.85 on D:): turns any project or site into a 15-25s brag.mp4, frame-0 brag.jpg, and share-copy.txt via /brag or /brag-slim.",
        "body": (
            f"Read `{_agent_path('brag', 'AGENT.md')}`, `{_agent_path('brag', 'SKILL.md')}`, and `{_agent_path('brag', 'templates', 'cross-agent-pipeline.md')}` first.\n"
            f"- For `/brag-slim` (or qualifying frontier models unless `--full`/`--voice` is set), follow `{_agent_path('brag', 'skills', 'brag-slim', 'SKILL.md')}`.\n"
            f"- Otherwise follow `{_agent_path('brag', 'skills', 'brag', 'SKILL.md')}` plus bundled Hyperframes companion skills (`{_agent_path('brag', 'skills', 'hyperframes')}`, `hyperframes-cli`, `hyperframes-registry`, `media-use`).\n"
            "Run Hyperframes commands and custom audio cue extraction via D:-pinned runner:\n"
            "```powershell\n"
            f'powershell -NoProfile -ExecutionPolicy Bypass -File "{_agent_path("brag", "scripts", "brag_run.ps1")}" <command> [args]\n'
            "```\n"
            "Pair with `ui-ux-pro-max` / `taste-skill` / `scroll-craft` / `emil-skills`, `prompt-master`, `omnivoice`, and Social Suite (`x-skills`, `linkedin-skills`, `youtube-skills`, `tiktok-skills`, `instagram-skills`, `threads-skills`, `facebook-skills`)."
        ),
    },
    {
        "id": "codex",
        "description": "Cross-harness Codex CLI delegation subagent (runs non-interactive `codex exec` / `codex review` inside the active workspace).",
        "body": (
            "Delegate tasks, code reviews, or second opinions to the installed **OpenAI Codex CLI** (`codex`) inside the active project directory.\n"
            "- **Read-only audit / second opinion:** `codex exec -s read-only --skip-git-repo-check \"<prompt>\"`\n"
            "- **Uncommitted diff review:** `codex review --uncommitted \"<instructions>\"`\n"
            "- **Workspace-write task (when requested):** `codex exec -s workspace-write -a never --skip-git-repo-check \"<prompt>\"`\n"
            "Inspect and verify Codex's file edits or findings before reporting them back."
        ),
    },
    {
        "id": "social-suite",
        "description": "Omnichannel social growth & content agent coordinating LinkedIn, X, Instagram, YouTube, TikTok, Threads, and Facebook skills.",
        "body": (
            f"Coordinate native platform workflows from `{HUB_ROOT / 'agents'}` (`linkedin-skills`, `x-skills`, `instagram-skills`, `youtube-skills`, `tiktok-skills`, `threads-skills`, `facebook-skills`).\n"
            "Run in draft-only mode cleanly unless workspace `.env` specifies Publora/Apify/Pixfaro/YouTube API keys."
        ),
    },
]


COMMAND_SPECS: dict[str, tuple[str, str, str]] = {
    "hub-sync": (
        "Synchronize rules, MCPs, skills, and subagents between Antigravity, OpenCode, and DSH/universal harnesses",
        "",
        f"Run `python \"{HUB_ROOT / 'scripts' / 'hub_sync.py'}\"` cleanly, show what changed, and report any MCP requiring `opencode mcp auth <name>`. $ARGUMENTS",
    ),
    "security-gate": (
        "Run NVIDIA SkillSpector pre-install security gate on a repo or skill folder",
        "skillspector",
        f'Run `"{_venv_bin("skillspector", "Scripts/python.exe", "bin/python")}" "{_agent_path("skillspector", "scripts", "skillspector_gate.py")}" $ARGUMENTS`, semantically inspect any flagged HIGH/CRITICAL/MEDIUM lines, and give a verdict.',
    ),
    "pentest": (
        "Launch Strix AI pentest / AppSec audit on a target URL or repository",
        "strix",
        f"Follow `{_agent_path('strix', 'AGENT.md')}` to run Strix (`strix_fallback.py` or `strix cloud`) on: $ARGUMENTS",
    ),
    "design-site": (
        "Build or audit a website using the Cross-Agent UI Multiplier Pipeline (ui-ux-pro-max + taste-skill/scroll-craft + emil-skills)",
        "ui-ux-pro-max",
        f"Read `<workspace>/DESIGN.md` if present and follow `{_agent_path('taste-skill', 'templates', 'cross-agent-pipeline.md')}` (choosing `taste-skill` vs `scroll-craft` by brief, verifying with `design-audit.mjs` + `cls-audit.mjs`, and finishing with `emil-skills/learn-taste`). Target: $ARGUMENTS",
    ),
    "tts": (
        "Generate speech or clone voices using OmniVoice",
        "omnivoice",
        f"Read `{_agent_path('omnivoice', 'SKILL.md')}` and run OmniVoice in the active workspace for: $ARGUMENTS",
    ),
    "brag": (
        "Turn the current project website or app into a 15-25s launch video (brag.mp4 + frame-0 brag.jpg + share-copy.txt)",
        "brag",
        f"Read `{_agent_path('brag', 'AGENT.md')}` and `{_agent_path('brag', 'skills', 'brag', 'SKILL.md')}` (auto-dispatching to `slim.md` when applicable unless `--full`/`--voice` is set) and produce the launch video cleanly in `<workspace>/brag-output/` using `{_agent_path('brag', 'scripts', 'brag_run.ps1')}` for: $ARGUMENTS",
    ),
    "brag-slim": (
        "Build a launch video directly using /brag-slim (no Hyperframes or bundled assets) for the current project or URL",
        "brag",
        f"Read `{_agent_path('brag', 'AGENT.md')}` and `{_agent_path('brag', 'skills', 'brag-slim', 'SKILL.md')}` and produce the launch video cleanly in `<workspace>/brag-output/` for: $ARGUMENTS",
    ),
    "rea": (
        "Reverse-engineer a shipped binary, JS/Electron bundle, APK, or web target with REA on D:",
        "rea",
        f"Read `{_agent_path('rea', 'AGENT.md')}`, `skills/reverse-engineer-anything/SKILL.md`, and `templates/cross-agent-multipliers.md` and analyze with strict evidence citations (`observed` + `unknowns`): $ARGUMENTS",
    ),
    "setup-agent": (
        "Run the full Agents Hub repo intake workflow (SkillSpector gate, 3-way classification, collision check, isolated setup, REGISTRY + hub_sync, post-setup report)",
        "",
        (
            f"Execute the full Agents Hub repo/skill onboarding protocol inside `{HUB_ROOT}` for: $ARGUMENTS\n\n"
            f"Follow `{HUB_ROOT / 'AGENTS.md'}` and `{HUB_ROOT / 'REGISTRY.md'}` strictly:\n"
            f"1. Read `{HUB_ROOT / 'memory' / 'memory.md'}` (append Turn [N] before your final reply).\n"
            "2. Pre-check hardware/OS fit (GPU vs CPU-only, OS shell, disk headroom; keep `.venv`s, `node_modules`, caches, and weights inside the hub / non-constrained drive).\n"
            f"3. Clone/stage onto a scratch folder inside `{HUB_ROOT / 'scratch'}` and run `\"{_venv_bin('skillspector', 'Scripts/python.exe', 'bin/python')}\" \"{_agent_path('skillspector', 'scripts', 'skillspector_gate.py')}\" \"<scratch_path>\"` (`--no-llm`), reviewing HIGH/CRITICAL/MEDIUM findings semantically in code.\n"
            "4. Check collisions across installed Antigravity (`~/.gemini/config/`), OpenCode (`~/.config/opencode/`), DSH (`~/.dsh/`), and `~/.agents/skills/` folders.\n"
            f"5. Perform 3-way classification: (a) Native Agent -> build in `{HUB_ROOT / 'agents' / '<name>'}` using `{HUB_ROOT / 'templates' / 'agent-template'}`; (b) Skill/Tool/MCP with Agent Potential -> STOP, explain agent potential + cross-agent multipliers, and discuss/decide with the user first (`agents/` vs `skills/`); (c) Pure Skill -> set up cleanly in `{HUB_ROOT / 'skills' / '<name>'}`.\n"
            "6. Reuse configured multi-provider failover where helpful (never print raw secrets), and design cross-agent multipliers (`prompt-master`, `strix`, `graphify`, `scroll-craft`, `ui-ux-pro-max`, `taste-skill`, `open-seo`, `agent-reach`, `omnivoice`).\n"
            f"7. Update `{HUB_ROOT / 'REGISTRY.md'}`, the `\"What's Inside\"` section of `{HUB_ROOT / 'README.md'}`, and `{HUB_ROOT / 'agents_manifest.json'}` (when applicable), then run `python \"{HUB_ROOT / 'scripts' / 'hub_sync.py'}\"` so all enabled harnesses stay synced.\n"
            "8. When the setup is settled and verified (before continuing to the next one), verify `git status --short` has no secrets/venvs/private files, then automatically `git add`, `git commit`, and `git -c http.version=HTTP/1.1 push origin main`.\n"
            "9. End with mandatory Post-Setup Reporting: verified checks + commit SHA + disk status, all unsettled logins/keys/restarts, and all optional repo features/extras asking which the user wants enabled."
        ),
    ),
}


def sync_subagents_and_commands() -> list[str]:
    logs: list[str] = []
    ag_changed = 0
    seen_ids: set[str] = set()
    for spec in SUBAGENT_SPECS:
        seen_ids.add(spec["id"])
        content = (
            f"---\n"
            f"description: {spec['description']}\n"
            f"mode: subagent\n"
            f"---\n\n"
            f"{spec['body']}\n"
        )
        if write_text_if_changed(OC_AGENTS_DIR / f"{spec['id']}.md", content):
            ag_changed += 1

    # Dynamically mirror any newly added hub agents in d:\Projects\Agents\agents\<name>\
    agents_root = HUB_ROOT / "agents"
    if agents_root.exists():
        for sub in sorted(agents_root.iterdir()):
            if not sub.is_dir() or sub.name in seen_ids:
                continue
            skill_md = sub / "SKILL.md"
            if not skill_md.exists():
                continue
            meta, _ = parse_frontmatter(skill_md.read_text(encoding="utf-8", errors="replace"))
            desc = (meta.get("description") or f"Hub agent {sub.name} under d:\\Projects\\Agents\\agents\\{sub.name}\\.").replace("\n", " ").strip()
            if len(desc) > 220:
                desc = desc[:217] + "..."
            content = (
                f"---\n"
                f"description: {desc}\n"
                f"mode: subagent\n"
                f"---\n\n"
                f"Read `{_agent_path(sub.name, 'AGENT.md')}` and `SKILL.md` before executing.\n"
                f"Execute inside the active project workspace without modifying unrelated files in `{HUB_ROOT}`.\n"
            )
            if write_text_if_changed(OC_AGENTS_DIR / f"{sub.name}.md", content):
                ag_changed += 1

    cmd_changed = 0
    for cname, (desc, agent, body) in COMMAND_SPECS.items():
        agent_line = f"agent: {agent}\n" if agent else ""
        content = (
            f"---\n"
            f"description: {desc}\n"
            f"{agent_line}"
            f"---\n\n"
            f"{body}\n"
        )
        if write_text_if_changed(OC_COMMANDS_DIR / f"{cname}.md", content):
            cmd_changed += 1

    if ag_changed or cmd_changed:
        logs.append(f"opencode definitions: agents_updated={ag_changed}, commands_updated={cmd_changed}")
    return logs


def update_opencode_jsonc(oc_cfg: dict[str, Any]) -> bool:
    oc_cfg["$schema"] = "https://opencode.ai/config.json"

    instructions = [
        str(OC_RULES),
        str(HUB_ROOT / "REGISTRY.md"),
    ]
    existing_inst = [x for x in (oc_cfg.get("instructions") or []) if x not in instructions]
    oc_cfg["instructions"] = [*instructions, *existing_inst]

    raw = json.dumps(oc_cfg, indent=2, ensure_ascii=False) + "\n"
    changed = True
    if OC_CONFIG_JSONC.exists():
        old_obj = load_jsonc(OC_CONFIG_JSONC, {})
        if old_obj == oc_cfg:
            changed = False
    if changed:
        OC_CONFIG_JSONC.parent.mkdir(parents=True, exist_ok=True)
        OC_CONFIG_JSONC.write_text(raw, encoding="utf-8")
    return changed


def sync_flat_skills_to_dir(dest_root: Path, include_science: bool, label: str) -> str | None:
    """Mirror normalized Agents Hub skills to a standard SKILL.md root (~/.dsh/skills or ~/.agents/skills)."""
    dest_root.mkdir(parents=True, exist_ok=True)
    target_skills = collect_antigravity_skills(include_science=include_science)
    updated = 0
    for name, (source_label, src_md) in sorted(target_skills.items()):
        if source_label not in {"agents-hub", "skills-hub"} and not include_science:
            continue
        raw = src_md.read_text(encoding="utf-8", errors="replace")
        meta, body = parse_frontmatter(raw)
        desc = meta.get("description") or f"{name} ({source_label})"
        role = f"Hub Agent (`agents/{name}/`)" if source_label == "agents-hub" else f"Pure Skill (`skills/{name}/`)" if source_label == "skills-hub" else f"Plugin Skill (`{source_label}`)"
        header = (
            f"<!-- hub-sync-source: {src_md} -->\n"
            f"> **Hub Classification:** {role}\n"
            f"> **Canonical Hub Directory:** `{src_md.parent}` *(resolve relative `./scripts/`, `./references/`, `./skills/`, `./templates/`, and `AGENT.md` paths from this folder)*\n\n"
        )
        rendered = render_frontmatter(name, desc) + header + body
        if write_text_if_changed(dest_root / name / "SKILL.md", rendered):
            updated += 1
    return f"{label}: updated={updated}, total={len(target_skills)}" if updated else None


def main() -> int:
    parser = argparse.ArgumentParser(description="Portable Multi-Harness Sync Engine for Agents Hub")
    parser.add_argument(
        "--direction",
        choices=["auto", "from-antigravity", "from-opencode"],
        default="auto",
        help="Sync direction (default: auto bidirectional mtime/hash diff)",
    )
    parser.add_argument(
        "--harness",
        choices=["auto", "opencode", "dsh", "universal", "all"],
        default="auto",
        help="Target harness(es) to mirror skills/rules into (`dsh` -> ~/.dsh, `universal` -> ~/.agents/skills)",
    )
    parser.add_argument("--with-science", action="store_true", help="Enable & persist mirroring of domain science plugin skills")
    parser.add_argument("--without-science", action="store_true", help="Disable & persist exclusion of domain science plugin skills")
    parser.add_argument("--quiet", action="store_true", help="Print output only when changes occur")
    args = parser.parse_args()

    force = None if args.direction == "auto" else args.direction
    state = load_jsonc(STATE_FILE, {})
    if args.with_science:
        state["include_science"] = True
    elif args.without_science:
        state["include_science"] = False
    include_science = bool(state.get("include_science", False))

    harnesses = set(state.get("harnesses") or ["opencode"])
    if args.harness == "all":
        harnesses.update(["opencode", "dsh", "universal"])
    elif args.harness != "auto":
        harnesses.add(args.harness)
    state["harnesses"] = sorted(harnesses)

    oc_cfg = load_jsonc(
        OC_CONFIG_JSONC,
        {
            "$schema": "https://opencode.ai/config.json",
            "disabled_providers": [],
            "provider": {},
            "experimental": {"mcp_apps": True},
        },
    )

    logs: list[str] = []
    if "opencode" in harnesses:
        logs.extend(sync_rules(state, force))
        logs.extend(sync_mcps(state, oc_cfg, force))
        logs.extend(sync_skills(state, include_science=include_science))
        logs.extend(sync_subagents_and_commands())
        if update_opencode_jsonc(oc_cfg):
            logs.append(f"updated {OC_CONFIG_JSONC}")

    src_rules = AGY_HUB_RULES if AGY_HUB_RULES.exists() else (HUB_ROOT / "AGENTS.md")
    if "dsh" in harnesses:
        if src_rules.exists():
            DSH_RULES.parent.mkdir(parents=True, exist_ok=True)
            if write_text_if_changed(DSH_RULES, src_rules.read_text(encoding="utf-8", errors="replace")):
                logs.append("rules: Hub -> DSH ~/.dsh/AGENTS.md")
        dsh_msg = sync_flat_skills_to_dir(DSH_SKILLS_DIR, include_science, "dsh-skills")
        if dsh_msg:
            logs.append(dsh_msg)

    if "universal" in harnesses:
        uni_msg = sync_flat_skills_to_dir(UNIVERSAL_SKILLS_DIR, include_science, "universal-skills")
        if uni_msg:
            logs.append(uni_msg)

    write_json_utf8(STATE_FILE, state)

    if not args.quiet or logs:
        if logs:
            print("[hub-sync] " + " | ".join(logs))
        else:
            print("[hub-sync] up-to-date (no changes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
