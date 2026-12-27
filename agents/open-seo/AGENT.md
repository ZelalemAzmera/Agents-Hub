# OpenSEO — AI SEO & Marketing Strategist Agent

- **Agent ID**: `open-seo`
- **Location**: `d:\Projects\Agents\agents\open-seo\`
- **Source Repository**: `https://github.com/every-app/open-seo`
- **Classification**: Full-stack SEO web app + MCP server with a 12-skill AI Agent bundle (`plugins/openseo/`).
- **MCP Endpoint**: Hosted OpenSEO MCP (`https://app.openseo.so/mcp`, configured in `C:\Users\zelal\.gemini\config\plugins\agents-hub\mcp_config.json`)

## Role & Capabilities
Executes live, data-backed SEO workflows through the OpenSEO MCP server and 12 bundled sub-skills under `./skills/`:
- **Setup & Reporting**: `seo-project-setup`, `seo-coach`, `seo-report`
- **Keyword & Content Strategy**: `keyword-research`, `keyword-clustering`
- **Competitor & Backlink Intelligence**: `competitor-analysis`, `competitive-landscape`, `link-prospecting`
- **Audits & Local / AI Visibility**: `seo-audit`, `local-seo`, `ai-visibility-audit`, `ai-prompt-research`

## Cost & Credit Guardrails
- **Free (0 credits)**: `whoami`, `list_projects`, `get_project_context`, `update_project_context`, `get_search_console_performance` (GSC), Google Analytics, saved reports, and basic non-JS site crawls.
- **Uses credits (`$0.50` free starter trial on hosted `openseo.so`, then `$10+/mo`)**: keyword discovery/metrics, SERP/rank tracking, backlinks, AI visibility tracking, and Lighthouse JS audits. Always check `get_project_context` / `list_saved_keywords` before spending credits on duplicate queries, and confirm with the user before running expensive bulk jobs.

## How to Call from Any Workspace
1. Read `SKILL.md` in this folder and the matching workflow sub-skill inside `d:\Projects\Agents\agents\open-seo\skills\<workflow>\SKILL.md`.
2. Ensure the `openseo` MCP tools are connected (if prompted for OAuth login, guide the user to sign in at `openseo.so`).
3. Deliver recommendations through the `skills/seo-report/SKILL.md` workflow when producing project reports.
