---
name: rea
description: >-
  Reverse engineer shipped native binaries, Electron/JavaScript bundles, websites, APKs, .NET/WASM artifacts, PCAPs, and recorded runtime captures with morluto/rea (`rea-agents@7.1.0` on D:), and build AgentEnv practice captures. Use when an investigation requires shipped-artifact or runtime evidence rather than ordinary source inspection.
---

# REA — Reverse Engineer Anything (`rea-agents@7.1.0`)

## Paths
- **Agent Profile**: `d:\Projects\Agents\agents\rea\AGENT.md`
- **Detailed Skill Guide (`v64`)**: `d:\Projects\Agents\agents\rea\skills\reverse-engineer-anything\SKILL.md`
- **Reference Guides**: `d:\Projects\Agents\agents\rea\skills\reverse-engineer-anything\references\`
- **Portable Node Runtime**: `d:\Projects\Agents\agents\rea\runtime\node.exe` (`v24.24.0`, satisfies `^22.23.4 || ^24.22.1 || >=26.12.1`)
- **Decompilers & Hooking (`D:` `tools/`)**: Frida `17.23.2`, OpenJDK `25.0.5.1` (`JAVA_HOME`), Ghidra `12.2` (`GHIDRA_INSTALL_DIR`), JADX Headless MCP `0.8.0` (`REA_JADX_MCP_JAR`)
- **CLI / MCP Runners**: `d:\Projects\Agents\agents\rea\scripts\rea_run.ps1` (Windows `rea` MCP) & `d:\Projects\Agents\agents\rea\scripts\rea_wsl.ps1` (`kali-linux` `rea-wsl` MCP)
- **Standalone Kuna Skill**: `d:\Projects\Agents\skills\kuna-decompiler\SKILL.md` (embedded `kuna 1.1000` CLI optimization & reversing guide)
- **Cross-Agent Multipliers**: `d:\Projects\Agents\agents\rea\templates\cross-agent-multipliers.md`

## Workflow
1. Check if the task is about a **shipped binary, compiled package, Electron app, Android APK, WASM, PCAP, SQLite DB, or live website/browser behavior** rather than plain source code you already control. (For ordinary repo source code, use normal code tools or `graphify`.)
2. Read `skills\reverse-engineer-anything\SKILL.md` (`v64`) for evidence-contract rules (cite observations, record Evidence artifacts, and explicitly list remaining `unknowns`).
3. Prefer calling the already-connected `rea` MCP tools (or `rea-wsl` MCP for Linux/ELF, Kuna `1.1000`, GDB, Rizin, WABT, and TShark), or invoke the CLI cleanly from the active workspace:
   ```powershell
   powershell -ExecutionPolicy Bypass -File "d:\Projects\Agents\agents\rea\scripts\rea_run.ps1" --help
   powershell -ExecutionPolicy Bypass -File "d:\Projects\Agents\agents\rea\scripts\rea_run.ps1" inspect-artifact "<path-to-artifact>" --json
   powershell -ExecutionPolicy Bypass -File "d:\Projects\Agents\agents\rea\scripts\rea_run.ps1" doctor --json
   ```
4. For Linux/ELF binaries, firmware (`binwalk 3.1.0`, `unblob 26.6.4`), logic-analyzer recordings (`sigrok-cli 0.7.2`), JS unbundling (`wakaru 1.14.0`), or Kuna (`1.1000`) decompilation in `kali-linux` WSL2 (also with `gdb`, `rizin`, `binutils`, `strace`, `ltrace`, `wabt`, `yara`, `tshark`), invoke the `rea-wsl` MCP server, `powershell -NoProfile -ExecutionPolicy Bypass -File "d:\Projects\Agents\agents\rea\scripts\rea_wsl.ps1" ...`, or `wsl -d kali-linux -- kuna ...` (paired with `skills/kuna-decompiler/SKILL.md`).
5. Pair with `strix`, `skillspector`, `graphify`, `prompt-master`, and the UI suite (`ui-ux-pro-max`, `taste-skill`, `scroll-craft`) via `templates\cross-agent-multipliers.md` when moving from reverse engineering into security testing, knowledge graphs, or original UI reconstruction.
