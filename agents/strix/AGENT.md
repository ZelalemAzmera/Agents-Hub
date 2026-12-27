# Strix — Autonomous AI Penetration Testing Agent (`strix`)

- **Agent ID**: `strix`
- **Location**: `d:\Projects\Agents\agents\strix\`
- **Source Repository**: `https://github.com/usestrix/strix` (`strix-agent 1.8.0`)
- **CLI Binary**: `d:\Projects\Agents\agents\strix\.venv\Scripts\strix.exe`
- **Sub-Skills Directory**: `d:\Projects\Agents\agents\strix\skills\` (9 specialized workflows)

## Execution Modes (Both Configured)
1. **Managed Strix Cloud (`strix cloud ...` on `app.strix.ai`)**:
   - No local Docker, no sandbox disk usage, and no LLM API key required.
   - Sign in once via `strix cloud login` (token stored in `~/.strix/platform-auth.json`).
2. **Local Open-Source Docker Mode (`strix -n -t <target>`)**:
   - Free, fully local engine; pulls Strix's Docker sandbox image into Docker Desktop's `DataFolder` (verified already set to `D:\DockerWSL` on this machine, so images stay off `C:`).
   - Default config in `C:\Users\zelal\.strix\cli-config.json` sets `STRIX_LLM=chatgpt/gpt-5.4` and `STRIX_SKILLS_DIR=d:\Projects\Agents\agents\strix\custom-skills`.
   - **Live `/models` & Multi-Provider Fallback Runner**: `d:\Projects\Agents\agents\strix\scripts\strix_fallback.py` queries live `/models` endpoints on every run across `openrouter`, `openai`, `gemini`, `deepseek`, `groq` (plus `chatgpt` subscription via `subscription-auth.json`), filters out non-chat/unfunded models, ranks all candidates by best-available capability (`--mode best-global`), and automatically fails over (marking provider-fatal quota/billing errors as exhausted and auto-resuming via `-r <run_name>`) if a model hits a limit.

## Optional Features Configured
1. **Custom MCP Servers (`C:\Users\zelal\.strix\mcp-servers.json`)**: Wired `graphify` (`stdio` via `D:\Projects\Agents\agents\graphify\.venv\Scripts\graphify-mcp.exe`). See `templates\mcp-servers.example.json` for adding bearer-authenticated HTTP MCP servers.
2. **Local Web Viewer (`strix view`)**: Built-in UI verified ready (`strix.exe view [<run>]` serves `./strix_runs/` locally).
3. **CI/CD PR Scanning**: Reusable GitHub Actions workflows in `templates\strix-pr-scan-oss.yml` and `templates\strix-pr-scan-cloud.yml`, plus installer `scripts\install_ci_workflow.ps1`.
4. **OpenAPI / Swagger / Postman Testing**: See `templates\api-testing-guide.md` and `skills\api-security-testing\SKILL.md` (`POSTMAN_API_KEY` supported for live `postman://...` targets).
5. **Custom Strix Skills Directory (`STRIX_SKILLS_DIR`)**: Active at `d:\Projects\Agents\agents\strix\custom-skills\` (`custom/api_multi_tenant_idor.md`, `custom/llm_agent_mcp_audit.md`) and wired in `cli-config.json`.
6. **Strix Cloud Git App Integrations**: Generate GitHub App install URL via `strix cloud integrations install github --no-browser`, or connect GitLab/Bitbucket via `strix cloud integrations connect <provider>`.

## Safety & Authorization Rules
- **Authorized Targets Only**: Only test systems, repos, or URLs the user owns or has explicit permission to test.
- **No Credential Leakage**: Never log, print, or commit `~/.strix/platform-auth.json`, `STRIX_API_TOKEN`, or `LLM_API_KEY`.

## How to Call from Any Workspace
1. Read `SKILL.md` in this folder and the matching sub-skill inside `d:\Projects\Agents\agents\strix\skills\<workflow>\SKILL.md`.
2. For **Local OSS scans**, ensure Docker Desktop is started (`D:\DockerWSL`) and prefer `d:\Projects\Agents\agents\strix\.venv\Scripts\python.exe d:\Projects\Agents\agents\strix\scripts\strix_fallback.py ...` (auto-fetches live `/models`, injects `STRIX_SKILLS_DIR`, and fails over across providers). If invoking bare `strix.exe` directly, open a fresh terminal/IDE session so it inherits the User `STRIX_SKILLS_DIR` environment variable.
3. For **Per-Repo CI/CD**, run `powershell -ExecutionPolicy Bypass -File "d:\Projects\Agents\agents\strix\scripts\install_ci_workflow.ps1" -TargetRepo "<repo>" -Mode both` and prompt the user to set GitHub secrets (`STRIX_LLM` + `LLM_API_KEY` for OSS; `STRIX_API_TOKEN` from `app.strix.ai` **Settings -> API Access** or `strix cloud login --scope-profile full`, plus `STRIX_INSTALLATION_ID` variable for Cloud).
4. For **Live Postman targets (`postman://...`)**, verify `$env:POSTMAN_API_KEY` is set (or ask the user to set it via `[Environment]::SetEnvironmentVariable("POSTMAN_API_KEY", "<YOUR_POSTMAN_API_KEY>", "User")`).
5. For **HTTP MCP servers**, local `graphify` (`stdio`) is active in `C:\Users\zelal\.strix\mcp-servers.json`; Strix OSS HTTP MCPs only accept static `Bearer` tokens (`templates\mcp-servers.example.json`), not interactive OAuth (used by OpenSEO / Graphify Cloud in `agents-hub`).
6. Artifacts from local OSS scans are saved to `strix_runs/<run-name>/` (`penetration_test_report.md`, `vulnerabilities.json`, `findings.sarif`, `run.json`).
