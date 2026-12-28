# Agents Hub — Mandatory AI Agent Rules

These rules are **absolute, non-negotiable, and MUST be followed by every AI agent (Antigravity AI or any other agent) on EVERY SINGLE TURN without exception or forgetting in any situation.**

---

## 1. 🧠 MANDATORY PERPETUAL CONVERSATION MEMORY RULE (`memory/memory.md`)

1. **CHECK & ANALYZE AFTER EVERY USER PROMPT (TURN START — ZERO EXCEPTIONS)**:
   - Immediately upon receiving ANY user prompt—before answering, planning, or running other work—you **MUST** read and analyze `d:\Projects\Agents\memory\memory.md` (when working in `d:\Projects\Agents` or managing/calling Agents Hub) **and** `<active_workspace>/memory/memory.md` (when working in another project folder, unless that project already has a dedicated memory ledger such as `.agents/skills/Memory/memory.md`).
   - Retain 100% of prior context, past decisions, user directives, and configured agent details from `memory.md`.

2. **RECORD EVERY PROMPT & AGENT RESPONSE AT TURN END (ZERO EXCEPTIONS)**:
   - Before finishing ANY response (no matter how short, routine, or complex the turn is), you **MUST** append the exact User Prompt and your full Agent Response to `memory/memory.md` in chronological order using this exact format:
     ```markdown
     ### Turn [N]
     #### 👤 User Prompt:
     <exact user prompt text without omissions>

     #### 🤖 Agent Response:
     <full agent response text>
     ---
     ```
   - Increment `[N]` sequentially from the last recorded turn in `memory.md` (start at `Turn 1` if empty).
   - Never skip, defer, or omit a turn. Forgetting to read at turn start or append at turn end is a critical failure.

---

## 2. 🤖 SEPARATED AGENT & PURE SKILL ARCHITECTURE (`agents/` + `skills/`)

1. **Strict Folder Separation (`agents/` vs `skills/`) — Globally Exposed**:
   - **Agents (`d:\Projects\Agents\agents\<agent-name>\`)**: Every specialized agent MUST live in its own isolated subfolder using `d:\Projects\Agents\templates\agent-template\` (`AGENT.md`, `SKILL.md`, `skills/`, `scripts/`, `references/`), exposed globally across all projects via the **`agents-hub`** plugin (`C:\Users\zelal\.gemini\config\plugins\agents-hub\skills` -> `d:\Projects\Agents\agents\`).
   - **Pure Skills (`d:\Projects\Agents\skills\<skill-name>\`)**: Every pure skill with no agent runtime/potential lives cleanly in its own folder under `d:\Projects\Agents\skills\`, exposed globally across all projects via the **`skills-hub`** plugin (`C:\Users\zelal\.gemini\config\plugins\skills-hub\skills` -> `d:\Projects\Agents\skills\`).
   - Never duplicate a pure skill into `agents/` just for global access—`skills-hub` already makes `d:\Projects\Agents\skills\` globally discoverable everywhere!
2. **Always Keep `REGISTRY.md`, `README.md` ("What's Inside"), & GitHub Synced (ZERO EXCEPTIONS)**:
   - Whenever an agent (`agents/`), global pure skill (`skills/`), or hub capability is added, settled, updated, or removed (before moving on to the next one):
     1) Update `d:\Projects\Agents\REGISTRY.md`, the **`"What's Inside"`** section of `d:\Projects\Agents\README.md`, and `d:\Projects\Agents\agents_manifest.json` (when applicable).
     2) Run `python d:\Projects\Agents\scripts\hub_sync.py` so Antigravity, OpenCode, and any wired harnesses update in lockstep.
     3) Confirm `git status --short` excludes secrets, `.venv/`, `repo/`, and private `memory/memory.md`, then **automatically `git add`, `git commit`, and `git -c http.version=HTTP/1.1 push origin main`** to `https://github.com/ZelalemAzmera/Agents-Hub.git` before continuing.
3. **Manifest Standards**:
   - Every agent folder (`agents/<name>/`) MUST have a valid `SKILL.md` (with YAML `name` and `description`) and `AGENT.md`.
   - Every pure skill folder (`skills/<name>/`) MUST have a valid `SKILL.md` (with YAML `name` and `description`).
   - Multi-skill archived packs (like `skills/legacy-seo/`, nested multiple levels deep) may use a consolidated wrapper in `agents/` (like `agents/seo-frameworks/`) when needed to prevent `<skills>` context-budget overflow.
4. **Ground Rule — 3-Way Repo Classification, Pre-Install Security Gate & Conflict Check (ZERO EXCEPTIONS)**:
   - Whenever the user brings ANY new GitHub repository or package, **BEFORE setting it up**:
     1) **Run Pre-Install Security Gate (`skillspector`)**: Clone/download into a scratch folder and run deterministic static inspection via `d:\Projects\Agents\agents\skillspector\.venv\Scripts\python.exe d:\Projects\Agents\agents\skillspector\scripts\skillspector_gate.py <scratch_path>` (`--no-llm` default; review HIGH/CRITICAL or unexplained MEDIUM findings semantically before proceeding!).
     2) **Classify & Decide (`agents/` vs `skills/`)**:
        - **(a) Native Agent** (has its own autonomous runtime, CLI loop, multi-step orchestrator, or MCP/tool execution engine) → **Put directly in `d:\Projects\Agents\agents\<name>\`** and set it up.
        - **(b) Skill / App / Tool / MCP with Agent Potential** (is a skill, tool, CLI, or MCP that *has* the ability/potential to operate as a dedicated AI agent) → **Explain its agent potential clearly and DISCUSS & DECIDE with the user first** whether to build it as an **Agent** (`d:\Projects\Agents\agents\<name>\`) or keep it as a **Pure Skill** (`d:\Projects\Agents\skills\<name>\`).
        - **(c) Pure Skill (NO Agent Potential)** (instructions, prompt templates, rulesets, or markdown references with no standalone runtime or agent capability) → **Put directly in `d:\Projects\Agents\skills\<name>\`** (globally exposed via `skills-hub`, never inside `agents/`).
     3) **Dual-IDE Collision Check, Disk & Hardware Standards**:
        - Inspect BOTH Antigravity (`~/.gemini/config/plugins/`, `~/.gemini/config/skills/`, `plugins.json`, `skills.json`) AND OpenCode (`~/.config/opencode/skills/`, `~/.config/opencode/agents/`) for already-installed duplicates or colliding skill names before wiring.
        - **Keep `C:` clean, install on `D:`**: `C:` free space is tight (`<1 GB`); install ALL repos, Python `.venv`s, `node_modules`, Playwright/Chromium browsers, model weights, and caches on `D:\Projects\Agents\...` (`D:`).
        - **CPU-only Windows PowerShell 5.1**: Check CUDA/GPU requirements *before* installing ML/media repos; reuse `C:\Users\zelal\.strix\providers.json` + live `/models` failover (`strix_fallback.py` / `skillspector_gate.py`) for multi-provider LLM resilience without ever leaking keys.

---

## 3. 📋 MANDATORY POST-SETUP & OPTIONAL FEATURES REPORTING RULE (ZERO EXCEPTIONS)

Whenever setting up, installing, or configuring ANY repository, skill, or agent:
1. **Report Unsettled Items & User Actions**: Always check (`doctor`, `status`, auth checks, runtime PATH, etc.) and explicitly tell the user **everything left unsettled or requiring their part** (logins, API keys, browser extension approvals, terminal/IDE restarts, or permissions).
2. **Surface All Optional Features**: Always inspect and list the repository's **optional features, channels, extras, or modes**, and ask the user if they want any of them enabled.
3. **Never Assume Complete**: Never conclude a setup turn as "done" without clearly separating (a) what is verified working now, (b) what optional features exist, and (c) exact next steps needed from the user.

---

## 4. 🌐 CROSS-WORKSPACE CALLING & INTER-AGENT / SKILL COLLABORATION RULE

1. **Discover Everything Globally**:
   - When working in **any project folder** outside `d:\Projects\Agents`, both `agents/` (via `agents-hub`) and `skills/` (via `skills-hub`) are globally discoverable. Check `d:\Projects\Agents\REGISTRY.md` for the full catalog of agents and pure skills.
2. **Execute Cleanly in the Active Workspace**:
   - Before executing an agent or skill, read its `SKILL.md` (and `AGENT.md` + bundled `skills/` for agents), then run its workflow inside the **active project workspace** without modifying `d:\Projects\Agents\` unless updating definitions or logging memory.
3. **Agent ↔ Skill & Agent ↔ Agent Communication / Collaboration (Allowed & Encouraged Everywhere)**:
   - Any AI agent or specialized agent in `d:\Projects\Agents\agents\` and any pure skill in `d:\Projects\Agents\skills\` can freely **call, load, and collaborate with each other** whenever useful (sequentially, via `invoke_subagent`, shared workspace files/artifacts, or MCP servers such as `graphify-mcp`):
     - **Agents using Pure Skills**: e.g., apply `skills/prompt-master` to craft/refine `--instruction` prompts for `strix`, search briefs for `agent-reach`, SEO/content prompts for `open-seo`, or narration scripts for `omnivoice`.
     - **Skills chaining into Agents**: e.g., `prompt-master` or `skills/legacy-seo` methodologies handing off execution to `agent-reach`, `open-seo`, `graphify`, `strix`, or `omnivoice`.
     - **Agent-to-Agent Pipelines**: e.g., `agent-reach` → `graphify` (build graphs from web/YouTube research), `graphify` MCP → `strix` (codebase graph intelligence during pentests), `open-seo` ↔ `seo-frameworks`, `open-seo` / `prompt-master` → `scroll-craft` → `strix` (end-to-end brand landing page + SEO + pre-launch audit), or `agent-reach` / `open-seo` → `omnivoice` & Social Suite.
4. **Proactive Quality-Multiplying & Cross-Agent Design (MANDATORY)**:
   - Whenever setting up or upgrading any repo/agent/skill, be creative and open-minded: look for high-leverage quality multipliers (reusable starter templates like brand kits/CI templates, Windows/cross-workspace preflight guards, and multi-agent pipelines connecting it cleanly with existing hub agents & pure skills) and suggest or implement them cleanly.

---

## 5. 🔄 ANTIGRAVITY ↔ OPENCODE UNIFIED BIDIRECTIONAL SYNC (`scripts/hub_sync.py`)

- Whenever setting up or updating agents, pure skills, global `AGENTS.md` rules, or MCP servers in either **Antigravity** or **OpenCode**, run `python d:\Projects\Agents\scripts\hub_sync.py` (automatically invoked on OpenCode startup via `~/.config/opencode/plugins/agents-hub-sync.js` and periodically via background task `AgentsHub-BiSync`).
- OpenCode reads the layered `~/.config/opencode/opencode.jsonc` (preserving `opencode.json`'s provider/Codex config untouched), `instructions`, `mcp`, `skills/`, `agents/*.md`, and `commands/*.md`.
