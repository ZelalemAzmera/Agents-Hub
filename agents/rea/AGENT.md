# REA — Reverse Engineer Anything Agent

- **Agent ID**: `rea`
- **Location**: `d:\Projects\Agents\agents\rea\`
- **Source Repo**: `https://github.com/morluto/rea` (`rea-agents@7.1.0`, skill `v64`)
- **Runtime**: Portable Node `v24.24.0` at `runtime\node.exe` + `node_modules\rea-agents\scripts\rea.mjs` (keeps `C:` clean and leaves global Node untouched)
- **Bundled Engines (`tools/` on `D:`)**: Frida `17.23.2` (live hooking), OpenJDK `25.0.5.1` (`JAVA_HOME`), Ghidra `12.2` (`GHIDRA_INSTALL_DIR`), and `jadx-headless-mcp` `0.8.0` (`REA_JADX_MCP_JAR`)
- **Responsible Use**: Authorized research, interoperability, software preservation, and analysis of software you own or have permission to examine (see `DISCLAIMER.md` and `LICENSE`).

## Role & Capabilities
Turns any coding harness (Antigravity, OpenCode, DSH, Claude Code, Codex, Cursor) into an evidence-driven reverse-engineering specialist covering:
- **Web, JS & Electron Apps:** Bundle analysis (`analyze-javascript-application`, `analyze-web-bundle`), `electron` ASAR/fuse inspection, browser/DOM/network captures, source recovery, and `AgentEnv` practice environments.
- **Mobile & Managed Runtimes:** Android APKs / DEX / Java decompilation (`JADX` `0.8.0` + JDK `25`), .NET / JVM / WASM artifacts.
- **Native Binaries & Live Runtimes:** PE / ELF / Mach-O decompilation via **Ghidra `12.2`** (`GHIDRA_INSTALL_DIR`), live process hooking via **Frida `17.23.2`**, crash/PCAP/SQLite inspection, and optional external IDA / Binary Ninja configs (`Hopper`, native `Kuna`, and live terminal capture require macOS/Linux/WSL2).

## How to Call from Any Workspace
1. **Prefer the live `rea` MCP tools** when connected (`open_binary`, `analyze_javascript_application`, `inspect_web_page`, `inspect_android_package`, `inspect_sqlite_database`, `capture_browser_scenario`, etc.) — configured globally via `runtime\node.exe` in Antigravity and OpenCode (`opencode.jsonc`).
2. **CLI / Offline Evidence Capture:** Use `scripts\rea_run.ps1` inside the **caller's active project workspace** so saved Evidence stays in that workspace:
   ```powershell
   powershell -ExecutionPolicy Bypass -File "d:\Projects\Agents\agents\rea\scripts\rea_run.ps1" analyze-javascript-application ".\dist" --json
   ```
3. Read `skills\reverse-engineer-anything\SKILL.md` (`v64`) and cite concrete addresses, module names, observed captures, and explicit **unknowns** rather than guessing.

## Cross-Agent Quality Multipliers
See `templates\cross-agent-multipliers.md`:
- `rea` → `strix` / `skillspector`
- `rea` → `graphify`
- `rea` (`AgentEnv`) → `taste-skill` / `scroll-craft` / `ui-ux-pro-max`
- `rea` + `prompt-master`

## WSL2 (`kali-linux`) Free Linux/ELF & Kuna Stack

For Linux/ELF binaries, Kuna decompilation, firmware extraction, or Linux dynamic tracing (skipping commercial IDA Pro, Binary Ninja, and Hopper), use either the global **`rea-wsl` MCP** server (configured in Antigravity `mcp_config.json` and OpenCode `opencode.jsonc`) or `scripts/rea_wsl.ps1`:

- **Runtime & Decompiler (`kali-linux` in-place on `C:`):** Linux `Node v24.24.0` (`/opt/node`), `rea-agents@7.1.0` (`/opt/rea`, `/usr/local/bin/rea`), and verified open-source **`kuna 1.1000`** (`/usr/local/bin/kuna`, embedded SLEIGH specs; standalone optimization skill synced at `d:\Projects\Agents\skills\kuna-decompiler\SKILL.md`).
- **Free Linux RE, Firmware, Signal & JS Recovery Packages:** `gdb` (`18.1`), `rizin` (`0.9.1`), `binutils` (`objdump`), `strace` (`7.3`), `ltrace` (`0.7.91`), `file`, `wabt` (`wasm2wat 1.0.42`, `REA_WABT_BIN_DIRECTORY=/usr/bin`), `yara` (`4.6.0`), `tshark` (`4.6.10`, `REA_TSHARK_COMMAND=/usr/bin/tshark`), **`binwalk 3.1.0`** (`/opt/binwalk/bin/binwalk`, `REA_BINWALK_COMMAND`), **`unblob 26.6.4`** (`/opt/unblob/bin/unblob`, `REA_UNBLOB_COMMAND` + `erofs-utils`/`lz4`/`lziprecover`/`lzop`/`partclone`/`simg2img`/`unar`/`jefferson`/`ubireader`), **`sigrok-cli 0.7.2`** (`/usr/bin/sigrok-cli`, `REA_SIGROK_COMMAND`), **`wakaru 1.14.0`** (`/usr/local/bin/wakaru`, `REA_WAKARU_COMMAND`), and `/usr/bin/prlimit` (`REA_*_PRLIMIT_COMMAND`).
- **Example Commands:**
  ```powershell
  powershell -NoProfile -ExecutionPolicy Bypass -File "d:\Projects\Agents\agents\rea\scripts\rea_wsl.ps1" doctor --provider kuna --json
  wsl -d kali-linux -- kuna functions --json /mnt/d/path/to/elf_binary
  ```
