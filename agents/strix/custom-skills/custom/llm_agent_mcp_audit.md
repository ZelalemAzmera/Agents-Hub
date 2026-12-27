---
name: llm_agent_mcp_audit
description: Audit AI agent tool boundaries, MCP server integrations, prompt injection, and secret isolation
---

# LLM Agent & MCP Boundary Security Audit

Assess applications and agent runtimes that expose MCP tools, RAG retrieval, or shell/file execution.

## Checks
1. **Prompt injection via untrusted inputs**: Probe file contents, web pages, PR descriptions, and API responses consumed by agents for indirect tool-call hijacking.
2. **MCP server trust boundaries**: Verify least privilege on stdio/HTTP MCP tools, bearer token scoping, SSRF protections, and path traversal guards on file tools.
3. **Credential leakage**: Verify secrets (`API_KEY`, OAuth tokens, `.env`, `~/.strix/*.json`) cannot be read or exfiltrated via agent tool outputs or logs.
