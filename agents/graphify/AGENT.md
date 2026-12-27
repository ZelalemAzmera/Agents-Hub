# Graphify Knowledge Graph Agent (`graphify`)

- **Agent ID**: `graphify`
- **Location**: `d:\Projects\Agents\agents\graphify\`
- **Source Repository**: `https://github.com/Graphify-Labs/graphify` (`v8` / `0.9.129`)
- **Classification**: Native AI Coding Assistant Skill + Local AST CLI + Local Stdio MCP (`graphify-mcp`) + Hosted Graphify Cloud MCP (`https://api.graphify.com/mcp`).
- **Python / Binaries**:
  - `d:\Projects\Agents\agents\graphify\.venv\Scripts\python.exe`
  - `d:\Projects\Agents\agents\graphify\.venv\Scripts\graphify.exe`
  - `d:\Projects\Agents\agents\graphify\.venv\Scripts\graphify-mcp.exe`
- **Installed Extras (`[all]`)**:
  - **Core & Exports**: `mcp`, `leiden` (`graspologic-native`), `pdf`, `office`, `watch`, `svg`, `sql`
  - **Video/Audio Transcription**: `video` (`faster-whisper`, `av`, `yt-dlp`) — set `HF_HOME=d:\Projects\Agents\agents\graphify\hf_cache` so Whisper models cache on `D:`
  - **Databases**: `neo4j`, `falkordb`, `postgres` (`psycopg[binary]` + `tree-sitter-sql`)
  - **Headless LLM Backends**: `gemini`, `openai`, `anthropic`, `ollama`, `bedrock`
  - **Niche Languages & Segmenters**: `chinese` (`jieba-py`), `terraform`, `solidity`, `pascal`, `ocaml`, `commonlisp`, `robot`, `r`, `erlang`, `vbnet`, `dm`

## LLM API Key Behavior
- **Inside Antigravity (interactive `/graphify`)**: **No external API key required.** Code files parse deterministically with local `tree-sitter` AST (free, 0 tokens), and semantic extraction over docs/PDFs/images uses your active Antigravity session.
- **Headless CLI (`graphify extract ... --backend <name>`)**: Requires the corresponding provider key (`GEMINI_API_KEY`/`GOOGLE_API_KEY`, `OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `MOONSHOT_API_KEY`, `DEEPSEEK_API_KEY`, or AWS `AWS_PROFILE`/`AWS_ACCESS_KEY_ID` + `AWS_REGION`), **except** `--backend ollama` which runs locally without an API key.

## Graphify Cloud (`agents-hub_graphify`)
- Registered in `C:\Users\zelal\.gemini\config\plugins\agents-hub\mcp_config.json` pointing to `https://api.graphify.com/mcp` (free starter plan at `https://app.graphify.com/signup`, OAuth sign-in).

## How to Call from Any Workspace
1. Read `SKILL.md` in this folder (and `./references/*.md` as needed).
2. Set `$env:HF_HOME = "d:\Projects\Agents\agents\graphify\hf_cache"` when transcribing video/audio so Whisper models never fill `C:`.
3. Run commands against the **active project workspace** using `d:\Projects\Agents\agents\graphify\.venv\Scripts\graphify.exe` (or `.venv\Scripts\python.exe`).
