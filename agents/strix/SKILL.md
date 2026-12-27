---
name: strix
description: >-
  Autonomous AI penetration testing, code security review, OWASP Top 10/API testing, vulnerability remediation, and CI security scanning using Strix (d:\Projects\Agents\agents\strix\.venv\Scripts\strix.exe). Supports both Managed Strix Cloud (`strix cloud`, no Docker/LLM key needed) and Local Docker OSS (`strix -n -t ...`). Use when asked to pentest, security-audit, scan for vulnerabilities, or fix findings in any workspace.
---

# Strix Security & Pentesting Agent (`d:\Projects\Agents\agents\strix`)

## Paths
- **CLI Binary**: `d:\Projects\Agents\agents\strix\.venv\Scripts\strix.exe`
- **Multi-Provider Fallback Runner**: `d:\Projects\Agents\agents\strix\.venv\Scripts\python.exe d:\Projects\Agents\agents\strix\scripts\strix_fallback.py` (queries live `/models` on every run and fails over across ranked models/providers)
- **CI Workflow Installer**: `d:\Projects\Agents\agents\strix\scripts\install_ci_workflow.ps1 -TargetRepo <path> -Mode both`
- **Custom Strix Skills (`STRIX_SKILLS_DIR`)**: `d:\Projects\Agents\agents\strix\custom-skills\` (`custom/api_multi_tenant_idor`, `custom/llm_agent_mcp_audit`)
- **User Configs (`C:\Users\zelal\.strix\`)**:
  - `cli-config.json` — Default `STRIX_LLM` (`chatgpt/gpt-5.4`) and `STRIX_SKILLS_DIR`
  - `providers.json` — API keys + live `/models` discovery config (`chatgpt`, `openrouter`, `openai`, `gemini`, `deepseek`, `groq`)
  - `mcp-servers.json` — External MCP servers exposed to Strix agents (`graphify` stdio enabled)
- **Templates (`./templates/`)**:
  - `strix-pr-scan-oss.yml` & `strix-pr-scan-cloud.yml` — GitHub Actions CI/CD PR scanning workflows
  - `mcp-servers.example.json` — Bearer-authenticated HTTP & stdio MCP server examples
  - `api-testing-guide.md` — OpenAPI / Swagger / Postman / GraphQL / gRPC scan commands
- **Local Web Viewer**: `d:\Projects\Agents\agents\strix\.venv\Scripts\strix.exe view [RUN]` (built-in UI verified ready)
- **Agent Profile**: `d:\Projects\Agents\agents\strix\AGENT.md`
- **Sub-Skills (`./skills/`)**:
  - `penetration-testing-with-strix` — Local OSS headless CLI pentest (`strix -n -t ...`, requires Docker + LLM)
  - `managed-pentesting-with-strix` — Managed `app.strix.ai` Cloud scans (`strix cloud ...`, no Docker/LLM key)
  - `fix-security-vulnerabilities-with-strix` — Triage, patch root causes, and re-verify findings
  - `ci-security-scanning-with-strix` — GitHub Actions / CI security scanning
  - `application-security-testing` — Whole-product AppSec review
  - `web-app-penetration-testing` — Black-box web app pentest
  - `api-security-testing` — REST/GraphQL & OWASP API Top 10
  - `owasp-top-10-testing` — Systematic OWASP Top 10 assessment
  - `find-security-vulnerabilities-in-code` — White-box code review

Read the matching sub-skill at `d:\Projects\Agents\agents\strix\skills\<sub-skill>\SKILL.md` before running a scan.

## Quick Commands

```powershell
$strix = "d:\Projects\Agents\agents\strix\.venv\Scripts\strix.exe"

# Check auth & version
& $strix --version
& $strix auth status
& $strix cloud whoami

# Managed Cloud (no Docker / no LLM key needed)
& $strix cloud login --scope-profile recommended
& $strix cloud scans start --source . --dry-run --show-files --json

# Local Open-Source Docker mode with live /models discovery + automatic failover
& "d:\Projects\Agents\agents\strix\.venv\Scripts\python.exe" "d:\Projects\Agents\agents\strix\scripts\strix_fallback.py" -n -t . --scan-mode quick --max-budget 10

# Or direct Strix CLI (Docker Desktop data lives on D:\DockerWSL)
& $strix -n -t . --scan-mode quick --max-budget 10
```

## Guardrails
- **Authorized use only**: Only scan apps, URLs, or repos owned or explicitly authorized by the user.
- **Check prerequisites first**:
  - For **Local OSS**: confirm Docker Desktop is running (`docker info`, data lives on `D:\DockerWSL`) and prefer `strix_fallback.py` (uses `providers.json` + live `/models` discovery + multi-provider failover and injects `STRIX_SKILLS_DIR` automatically; bare `strix.exe` needs a fresh shell/IDE session to inherit User `STRIX_SKILLS_DIR`).
  - For **Cloud**: confirm `strix cloud whoami` is authenticated; run `--dry-run --show-files` before uploading local source.

## Cross-Workspace Operational Playbook (For External Projects)
- **Per-Repo CI/CD Workflows**:
  Install workflows into any target git repo with:
  ```powershell
  powershell -ExecutionPolicy Bypass -File "d:\Projects\Agents\agents\strix\scripts\install_ci_workflow.ps1" -TargetRepo "D:\path\to\repo" -Mode both
  ```
  Then configure GitHub repo secrets (`STRIX_LLM` + `LLM_API_KEY` for OSS; `STRIX_API_TOKEN` secret + `STRIX_INSTALLATION_ID` variable for Cloud). Note: `strix cloud tokens list` requires `tokens:write` scope — create `STRIX_API_TOKEN` in `https://app.strix.ai` under **Settings -> API Access**, or re-run `strix cloud login --scope-profile full`.
- **Live Postman Collections (`POSTMAN_API_KEY`)**:
  Check `[bool]$env:POSTMAN_API_KEY` before running against `postman://<collection-uuid>` targets; if unset, ask the user to set:
  ```powershell
  [Environment]::SetEnvironmentVariable("POSTMAN_API_KEY", "<YOUR_POSTMAN_API_KEY>", "User")
  ```
- **HTTP Bearer MCP Servers (`C:\Users\zelal\.strix\mcp-servers.json`)**:
  Local `graphify` (`stdio`) is active. Note that OpenSEO and Graphify Cloud in `agents-hub` use interactive OAuth, whereas Strix OSS HTTP MCP configs only accept static `Bearer` tokens (`d:\Projects\Agents\agents\strix\templates\mcp-servers.example.json`) — add any HTTP MCP server issuing a static Bearer token directly to `mcp-servers.json`.
