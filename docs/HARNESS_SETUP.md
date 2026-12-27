# Multi-Harness Setup Guide

Agents Hub works identically across **Antigravity IDE**, **OpenCode (`v2.6+`)**, **DeepSeek Harness (`DSH` / `@deepseek-ai/dsh`)**, and **universal `~/.agents/skills/` harnesses** (Claude Code, OpenAI Codex CLI, Cursor, Gemini CLI).

Choose the path for your harness — or let your AI agent run it for you using the setup prompt in [README.md](../README.md).

---

## 0. Preflight & Runtime Bootstrap (All Harnesses)

Clone the repository onto a drive with comfortable free space (for example, `D:\Projects\Agents` on Windows or `~/Agents-Hub` on macOS/Linux):

```bash
git clone https://github.com/ZelalemAzmera/Agents-Hub.git
cd Agents-Hub
python scripts/bootstrap.py --check
```

- `bootstrap.py --check` checks your OS, CPU vs CUDA GPU, Python/Node/Git/Docker availability, initializes `memory/memory.md` from `memory/memory.template.md` (gitignored so private logs stay local), and shows which agents are ready out of the box vs need upstream repo/runtime installs.
- Install only the modules you want (everything installs isolated inside `agents/<name>/.venv` or `node_modules` — never polluting global Python/system paths):
  ```bash
  python scripts/bootstrap.py --install core
  # or install specific agents:
  python scripts/bootstrap.py --install skillspector,strix,ui-ux-pro-max,omnivoice
  ```

---

## 1. Antigravity IDE

Antigravity discovers global agents and pure skills cleanly when split into two local plugin links under `~/.gemini/config/plugins/`:

```bash
python scripts/bootstrap.py --harness antigravity
```

What that sets up:
1. `~/.gemini/config/plugins/agents-hub/skills` -> `<HUB_ROOT>/agents/` (`17` specialized agents, including `seo-frameworks`)
2. `~/.gemini/config/plugins/skills-hub/skills` -> `<HUB_ROOT>/skills/` (pure skill packs like `prompt-master` and `emil-skills`)
3. `~/.gemini/config/plugins/agents-hub/rules/AGENTS.md` -> global rule enforcing perpetual memory, pre-install security checks, and `DESIGN.md`

> Ensure `agents-hub` and `skills-hub` are enabled in Antigravity Plugins settings if you manage `plugins.json` manually.

---

## 2. OpenCode (`v2.6+` / Rune Desktop & CLI)

OpenCode supports **subagents**, **skills**, **global slash commands**, **MCP servers**, and **JS startup plugins**:

```bash
python scripts/bootstrap.py --harness opencode
```

What gets wired inside `~/.config/opencode/` (leaving your provider/auth `opencode.json` untouched):
- **`AGENTS.md`** synced bidirectionally with Antigravity
- **`opencode.jsonc`** loading `AGENTS.md` + `REGISTRY.md` under `instructions`, plus normalized `mcp.servers`
- **`skills/*/SKILL.md`** flattened wrappers with explicit **Hub Agent vs. Pure Skill** badges and canonical hub directory pointers
- **`agents/*.md`** dedicated `mode: subagent` personas for every agent folder under `<HUB_ROOT>/agents/` (`@strix`, `@skillspector`, `@ui-ux-pro-max`, `@taste-skill`, `@scroll-craft`, `@omnivoice`, etc.)
- **`commands/*.md`** slash commands: `/setup-agent`, `/design-site`, `/pentest`, `/security-gate`, `/tts`, `/hub-sync`
- **`plugins/agents-hub-sync.js`** startup plugin that syncs quietly on boot and injects perpetual `memory/memory.md` + `DESIGN.md` reminders

If you use OAuth-backed remote MCPs in OpenCode (`openseo`, `graphify`, `figma`, `supabase`, `vercel`, etc.), authenticate cleanly from CLI:
```bash
opencode mcp auth <server-name>
```

---

## 3. DeepSeek Harness (`DSH` / `@deepseek-ai/dsh`)

DeepSeek Harness reads workspace instructions via `@deepseek-ai/dsh-agent-instructions` (`AGENTS.md`) and discovers local skills via `@deepseek-ai/dsh-skill-filesystem` from:
- `<project>/.dsh/skills/` and `<project>/.agents/skills/` (project level)
- `~/.dsh/skills/` (`$DSH_HOME/skills/`) and `~/.agents/skills/` (`$DSH_AGENTS_HOME/skills/`) (user global level)

Wire DSH automatically:
```bash
python scripts/bootstrap.py --harness dsh
# or sync both ~/.dsh and ~/.agents/skills:
python scripts/hub_sync.py --harness all
```

Optional `cordis.yml` override if you prefer pointing DSH directly at `<HUB_ROOT>` instead of copying skill wrappers:
```yaml
- name: '@deepseek-ai/dsh-skill-filesystem'
  config:
    customSkillDirs:
      - '<HUB_ROOT>/agents'
      - '<HUB_ROOT>/skills'
```

---

## 4. Claude Code, Codex CLI, Cursor, Gemini CLI & Other Harnesses

Almost every modern coding harness now reads `~/.agents/skills/` and/or `AGENTS.md`:

```bash
python scripts/bootstrap.py --harness universal
```

- **Universal Skills Root:** Populates `~/.agents/skills/<name>/SKILL.md` with explicit Hub Agent vs. Pure Skill badges and absolute `<HUB_ROOT>` references.
- **Claude Code:** Also reads `AGENTS.md` if referenced from `~/.claude/CLAUDE.md` (add `@<HUB_ROOT>/AGENTS.md` or copy core sections) and supports symlinking `~/.claude/skills` -> `~/.agents/skills`.
- **Codex CLI / Cursor / Gemini CLI:** Automatically discover `~/.agents/skills/` and `<project>/AGENTS.md` when invoked from `<HUB_ROOT>` or any external project once added to your global rule file.

---

## 5. Adding Any New GitHub Repo Safely (Works Across Every Harness)

1. **Stage & Scan First (`SkillSpector`):**
   Clone untrusted repos into `scratch/<tmp-name>` and run static analysis (`--no-llm` works offline at zero API cost) before wiring anything:
   ```bash
   agents/skillspector/.venv/bin/python agents/skillspector/scripts/skillspector_gate.py scratch/<tmp-name>
   ```
2. **3-Way Classification:**
   - **(a) Native Agent** (has its own CLI, workflow loop, or runtime) -> `agents/<name>/` (copy from `templates/agent-template/`)
   - **(b) Skill / Tool / MCP with Agent Potential** -> decide upfront whether to build it as an Agent (`agents/`) or keep it lightweight (`skills/`)
   - **(c) Pure Skill** (Markdown methodology, checklists, prompt templates) -> `skills/<name>/`
3. **Register & Sync:**
   Add a row to `REGISTRY.md` and run `python scripts/hub_sync.py`. Every wired harness updates automatically.
