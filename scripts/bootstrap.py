#!/usr/bin/env python3
"""Cross-platform setup & multi-harness wiring helper for Agents Hub.

Inspects OS, CPU/GPU, disk headroom, Python/Node/Git/Docker availability,
initializes memory/memory.md from template, optionally clones/installs
upstream agent runtimes inside `<HUB_ROOT>/agents/<id>/`, and wires rules/skills
into Antigravity, OpenCode, DeepSeek Harness (DSH), and ~/.agents/skills/.
"""

from __future__ import annotations

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

HUB_ROOT = Path(__file__).resolve().parent.parent
MANIFEST_PATH = HUB_ROOT / "agents_manifest.json"


def check_environment() -> dict[str, object]:
    usage = shutil.disk_usage(HUB_ROOT)
    free_gb = round(usage.free / (1024**3), 2)
    tools = {name: shutil.which(name) for name in ("python", "python3", "node", "npm", "git", "uv", "docker", "nvidia-smi", "opencode", "dsh")}
    has_gpu = bool(tools["nvidia-smi"])
    if has_gpu:
        try:
            r = subprocess.run([tools["nvidia-smi"], "-L"], capture_output=True, text=True, timeout=5)
            has_gpu = r.returncode == 0 and bool(r.stdout.strip())
        except Exception:
            has_gpu = False
    return {
        "hub_root": str(HUB_ROOT),
        "os": platform.system(),
        "arch": platform.machine(),
        "free_gb_at_hub": free_gb,
        "cuda_gpu_detected": has_gpu,
        "tools": {k: bool(v) for k, v in tools.items()},
    }


def ensure_memory_ledger() -> bool:
    mem = HUB_ROOT / "memory" / "memory.md"
    tmpl = HUB_ROOT / "memory" / "memory.template.md"
    if not mem.exists() and tmpl.exists():
        mem.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(tmpl, mem)
        return True
    return False


def wire_antigravity() -> list[str]:
    notes: list[str] = []
    plugins_dir = Path.home() / ".gemini" / "config" / "plugins"
    hub_plugin = plugins_dir / "agents-hub"
    skills_plugin = plugins_dir / "skills-hub"
    rules_dir = hub_plugin / "rules"
    rules_dir.mkdir(parents=True, exist_ok=True)
    skills_plugin.mkdir(parents=True, exist_ok=True)

    target_rules = rules_dir / "AGENTS.md"
    src_rules = HUB_ROOT / "AGENTS.md"
    if not target_rules.exists() and src_rules.exists():
        shutil.copyfile(src_rules, target_rules)
        notes.append(f"copied {target_rules}")

    for link_path, real_dir in (
        (hub_plugin / "skills", HUB_ROOT / "agents"),
        (skills_plugin / "skills", HUB_ROOT / "skills"),
    ):
        if link_path.exists():
            continue
        try:
            if os.name == "nt":
                subprocess.run(["cmd", "/c", "mklink", "/J", str(link_path), str(real_dir)], check=True, capture_output=True)
            else:
                os.symlink(real_dir, link_path)
            notes.append(f"linked {link_path} -> {real_dir}")
        except Exception as exc:
            notes.append(f"manual link needed ({link_path} -> {real_dir}): {exc}")
    return notes


def wire_opencode_plugin() -> str | None:
    plugins_dir = Path.home() / ".config" / "opencode" / "plugins"
    plugins_dir.mkdir(parents=True, exist_ok=True)
    plugin_js = plugins_dir / "agents-hub-sync.js"
    if plugin_js.exists():
        return None
    sync_script_js = str(HUB_ROOT / "scripts" / "hub_sync.py").replace("\\", "\\\\")
    hub_root_js = str(HUB_ROOT).replace("\\", "\\\\")
    content = (
        "import { spawn } from 'node:child_process';\n\n"
        f"const SYNC_SCRIPT = '{sync_script_js}';\n"
        f"const HUB_ROOT = '{hub_root_js}';\n\n"
        "function runBackgroundSync() {\n"
        "  try {\n"
        "    const py = process.platform === 'win32' ? 'python' : 'python3';\n"
        "    const child = spawn(py, [SYNC_SCRIPT, '--quiet'], { detached: true, stdio: 'ignore', windowsHide: true });\n"
        "    child?.unref?.();\n"
        "  } catch {}\n"
        "}\n\n"
        "const MEMORY_BLOCK = [\n"
        "  '## Agents Hub & Perpetual Memory Bridge (Synced)',\n"
        "  `- Hub Registry & Cross-Agent Pipelines: ${HUB_ROOT}/REGISTRY.md`,\n"
        "  `- Mandatory Perpetual Memory: inspect active workspace memory/memory.md (or ${HUB_ROOT}/memory/memory.md) at turn start and append ### Turn [N] at turn end.`,\n"
        "  `- UI Taste Memory: read ./DESIGN.md if present (bootstrap from ${HUB_ROOT}/skills/emil-skills/templates/DESIGN.template.md).`,\n"
        "  `- Bidirectional Sync: run python \"${SYNC_SCRIPT}\" after editing global rules, skills, or MCPs.`,\n"
        "].join('\\n');\n\n"
        "export default {\n"
        "  id: 'agents-hub.unified-sync',\n"
        "  async setup(ctx) {\n"
        "    runBackgroundSync();\n"
        "    const reg = await ctx.agent.transform((draft) => {\n"
        "      for (const info of draft.list()) {\n"
        "        if (info.hidden) continue;\n"
        "        draft.update(info.id, (cur) => {\n"
        "          const base = cur.system ? `${cur.system}\\n\\n` : '';\n"
        "          if (!base.includes('Agents Hub & Perpetual Memory Bridge')) cur.system = `${base}${MEMORY_BLOCK}`;\n"
        "        });\n"
        "      }\n"
        "    });\n"
        "    return () => { reg?.dispose?.(); };\n"
        "  },\n"
        "};\n"
    )
    plugin_js.write_text(content, encoding="utf-8")
    return f"installed OpenCode plugin {plugin_js}"


def install_agent(entry: dict) -> str:
    aid = entry["id"]
    adir = HUB_ROOT / "agents" / aid
    itype = entry["install_type"]
    url = entry.get("repo_url")

    if itype in ("builtin", "self_contained_node"):
        return f"{aid}: ready ({itype})"

    if itype == "npm_dir":
        if not shutil.which("npm"):
            return f"{aid}: skipped npm install (npm not found)"
        subprocess.run(["npm", "install", "--prefix", str(adir), "--no-audit", "--no-fund"], check=True)
        return f"{aid}: npm dependencies installed"

    if url and itype in ("clone_only", "python_venv_repo"):
        repo_dir = adir / "repo"
        if not repo_dir.exists():
            subprocess.run(["git", "clone", "--depth", "1", url, str(repo_dir)], check=True)

    if itype in ("python_venv_repo", "python_venv_pip"):
        venv_dir = adir / ".venv"
        if not venv_dir.exists():
            subprocess.run([sys.executable, "-m", "venv", str(venv_dir)], check=True)
        vpy = venv_dir / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
        targets = entry.get("pip_targets") or []
        if targets:
            resolved = [str(adir / "repo") if t == "./repo" else str(adir / "repo[all]") if t == "./repo[all]" else t for t in targets]
            subprocess.run([str(vpy), "-m", "pip", "install", *resolved], check=True)
        return f"{aid}: .venv ready"

    return f"{aid}: repo cloned"


def main() -> int:
    parser = argparse.ArgumentParser(description="Portable Agents Hub Bootstrap & Status Checker")
    parser.add_argument("--check", action="store_true", help="Inspect environment and agent readiness")
    parser.add_argument("--harness", choices=["none", "antigravity", "opencode", "dsh", "universal", "all"], default="none", help="Wire rules & skills into chosen AI harness(es)")
    parser.add_argument("--install", help="Comma-separated agent IDs, or 'core' / 'all', to clone upstream repos & setup local runtimes")
    args = parser.parse_args()

    manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
    created_mem = ensure_memory_ledger()
    env = check_environment()

    print("=== Environment ===")
    print(json.dumps(env, indent=2))
    if created_mem:
        print("Initialized memory/memory.md from memory/memory.template.md")

    if args.check or (not args.install and args.harness == "none"):
        print("\n=== Agents Status ===")
        for ag in manifest["agents"]:
            adir = HUB_ROOT / "agents" / ag["id"]
            chk = adir / ag["check_path"]
            has_venv = (adir / ".venv").exists()
            has_repo = (adir / "repo").exists()
            print(f"  - {ag['id']:16s} [{ag['tier']:8s}] check={chk.exists()} venv={has_venv} repo={has_repo} | {ag['hardware']}")

    if args.install:
        raw = [x.strip() for x in args.install.split(",") if x.strip()]
        if raw == ["all"]:
            chosen = manifest["agents"]
        elif raw == ["core"]:
            chosen = [a for a in manifest["agents"] if a["tier"] == "core"]
        else:
            wanted = set(raw)
            chosen = [a for a in manifest["agents"] if a["id"] in wanted]
        for ag in chosen:
            print("[install]", install_agent(ag))

    if args.harness != "none":
        if args.harness in ("antigravity", "all"):
            for note in wire_antigravity():
                print("[antigravity]", note)
        if args.harness in ("opencode", "all"):
            note = wire_opencode_plugin()
            if note:
                print("[opencode]", note)
        sync_target = "all" if args.harness == "all" else ("opencode" if args.harness == "antigravity" else args.harness)
        subprocess.run([sys.executable, str(HUB_ROOT / "scripts" / "hub_sync.py"), "--harness", sync_target], check=True)

    return 0


if __name__ == "__main__":
    sys.exit(main())
