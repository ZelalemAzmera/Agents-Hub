# SkillSpector — AI Agent Skill & Repo Security Gatekeeper (`skillspector`)

- **Agent ID**: `skillspector`
- **Classification**: **Native Agent** *(Category (a) — LangGraph autonomous security scanner agent + YARA/Tree-sitter/AST/OSV.dev engine + optional MCP server)*
- **Location**: `d:\Projects\Agents\agents\skillspector\`
- **Source Repository**: `https://github.com/NVIDIA/SkillSpector` (`v2.13.9`, Apache-2.0)
- **Repo Path**: `d:\Projects\Agents\agents\skillspector\repo\`
- **CLI Binary**: `d:\Projects\Agents\agents\skillspector\.venv\Scripts\skillspector.exe`
- **Gatekeeper Wrapper**: `d:\Projects\Agents\agents\skillspector\scripts\skillspector_gate.py`
- **Batch Scanner Wrapper**: `d:\Projects\Agents\agents\skillspector\scripts\batch_scan_hub.ps1`
- **Installed Extras (`[mcp,langgraph-dev]`)**: `skillspector.exe mcp` (wired as `skillspector` `stdio` server in `C:\Users\zelal\.strix\mcp-servers.json`) + `langgraph.exe dev` inside `repo\`

## Capabilities
- **71 Vulnerability Patterns across 17 Categories**: prompt injection, data exfiltration, privilege escalation, supply-chain tampering (`--inspect-dependencies`), excessive agency, memory/system-prompt poisoning, AST/taint analysis (Python, Bash, JS/TS), YARA signatures, MCP least-privilege (`LP1`–`LP4`), and MCP tool-poisoning (`TP1`–`TP4`).
- **Two-Stage Architecture**:
  - **Stage 1 (`--no-llm`, default)**: Deterministic, zero-cost, offline static + AST + YARA scan (works with zero API keys).
  - **Stage 2 (optional `--llm`)**: LangGraph semantic triage across 13+ providers (`nv_build`, `openai`, `openai_compatible`, `anthropic`, `gemini`, `bedrock`, `ollama`, `claude_cli`, `gemini_cli`, `opencode_cli`). `scripts/skillspector_gate.py --llm` also bridges directly to `C:\Users\zelal\.strix\providers.json` with live `/models` discovery and failover!
- **Note on Extracted Repo on Windows**: `tests/` fixtures (`sc2_curl_bash.txt`, `sc3_base64_exec.txt`) trigger Windows Defender AV locks and were excluded when extracting `repo\`; the full `src\skillspector`, `skills\`, `contrib\`, `docs\`, and `extensions\` are intact.

## Windows Usage Rules (Critical)
- **Do NOT pass `--output` to `skillspector scan` on Windows**: Safe file output fails with exit code `2` on Windows. Use `scripts\skillspector_gate.py --report-out <path>` OR capture stdout via `[IO.File]::WriteAllText(...)` (BOM-free UTF-8).
- **Exact Artefact Pinning**: Scan exact tagged/pinned commits or local unpacked skill subsets rather than unpinned default branches.

## Cross-Agent & Skill Collaboration (Pre-Install Gatekeeper)
- **Mandatory Pre-Install Security Gate**: Before setting up any untrusted GitHub repo, skill folder, or MCP server in `d:\Projects\Agents` (or external workspaces), run `skillspector_gate.py <path>` first for an `APPROVE` / `CAUTION` / `REJECT` audit.
- **Pairs with `strix`**: Use **`skillspector`** for pre-install inspection of AI agent skills, prompts, MCP manifests, and npm lockfiles; use **`strix`** for autonomous pentesting & exploit PoCs on live apps, APIs, and codebases.
