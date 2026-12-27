---
name: open-seo
description: >-
  Run live SEO research, keyword research/clustering, competitor analysis, site audits, link prospecting, local SEO, AI visibility audits, and Google Search Console analysis using the Hosted OpenSEO MCP (https://app.openseo.so/mcp) and the 12 bundled workflows in d:\Projects\Agents\agents\open-seo\skills\. Use when the user asks for SEO audits, keyword research, competitor analysis, rank tracking, or AI search visibility.
---

# OpenSEO Agent (`d:\Projects\Agents\agents\open-seo`)

## Paths & MCP
- **Agent Profile**: `d:\Projects\Agents\agents\open-seo\AGENT.md`
- **Workflow Sub-Skills**: `d:\Projects\Agents\agents\open-seo\skills\<workflow>\SKILL.md`
- **MCP Server**: `openseo` (`https://app.openseo.so/mcp`, bundled in `agents-hub/mcp_config.json`)

## Available Sub-Skills (`./skills/`)
Read the matching sub-skill before running a workflow:
- `seo-project-setup` — Initialize project scope, goals, competitors, key pages, and GSC intake (**free**)
- `keyword-research` — Discover keywords, metrics, SERPs, and GSC striking-distance terms
- `keyword-clustering` — Group keywords into target pages/clusters
- `competitor-analysis` — Analyze a competitor domain's keywords, traffic, and gaps
- `competitive-landscape` — Map broader SERP competitors in your niche
- `seo-audit` — Run technical/on-page SEO site audits
- `ai-visibility-audit` — Audit brand visibility in AI answers
- `ai-prompt-research` — Research prompts to track in AI search
- `link-prospecting` — Find backlink opportunities and link gaps
- `local-seo` — Local pack, Maps, and Google Business Profile SEO
- `seo-coach` — Guided SEO prioritization and check-ins
- `seo-report` — Format and save HTML reports into OpenSEO (`save_report`)

## Mandatory Execution Rules
1. **Verify MCP first**: Check `whoami` / `list_projects` (free, 0 credits). If `openseo` MCP is unauthenticated or not yet loaded in this session, tell the user to sign in via OAuth (`openseo.so`) or reload/restart if the MCP server was just added.
2. **Reuse existing project data before spending credits**: Call `get_project_context(projectId)` first and check recent reports/research log (reuse research < 30 days old).
3. **Never spend credits recklessly**: Summarize estimated credit-consuming actions when running large keyword/AI-visibility sweeps, and never call `save_keywords` or `set_report_sharing(public=true)` without explicit user confirmation.
4. **Legacy SEO archive**: Additional offline/framework SEO skills (non-OpenSEO) are archived at `d:\Projects\Agents\skills\legacy-seo\` if ever needed for reference.
