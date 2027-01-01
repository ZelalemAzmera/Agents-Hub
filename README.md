# Agents Hub

> **Turn scattered GitHub repos, prompts, and MCP tools into one organized, security-scanned, multi-harness AI workforce.**

Most AI setups fall apart the same way: you clone a cool repo, paste a giant system prompt, blow past your context window, forget what worked last week, and then have to rebuild everything from scratch when you switch from **Antigravity** to **OpenCode**, **DeepSeek Harness (`DSH`)**, **Claude Code**, **Codex**, or **Cursor**.

**Agents Hub** solves that cleanly. Install once inside this hub, invoke any agent from **any project folder** on your machine, chain them together into quality-multiplying pipelines, and keep every IDE/harness synchronized automatically.

---

## Why This Exists (The 5 Core Ideas)

1. **Strict `agents/` vs. `skills/` Separation (Zero Context Bloat)**
   - **`agents/` (`17` autonomous specialists):** Heavy CLI/MCP/script workers (security pentesting, voice cloning, AST code graphs, Playwright UI audits, SEO telemetry, social growth).
   - **`skills/` (Pure instruction packs):** Lightweight Markdown methodologies (`prompt-master`, Emil Kowalski's 22 `emil-skills`, `84` offline SEO/GEO/AEO frameworks) that never impersonate subagents or crowd out your context limit.
2. **Security-First Onboarding (`SkillSpector` Gate)**
   Every new GitHub skill or MCP repo runs through NVIDIA **SkillSpector** static analysis (YARA + Tree-sitter + OSV CVE audit) *before* touching your global IDE config.
3. **Works From Any Project, With Cross-Agent Multipliers**
   Build a web app in `~/Projects/my-startup` while calling:
   - `open-seo` + `prompt-master` → research keywords & write sharp creative briefs
   - `ui-ux-pro-max` + `taste-skill` / `scroll-craft` + `emil-skills` → generate tokens, build kinetic/editorial UI, verify across 6 viewports & Slow-4G CLS
   - `strix` + `graphify` → run graph-assisted AppSec & OWASP testing before launch
   - `omnivoice` + Social Suite → generate 600+ language voiceovers & omnichannel launch assets
4. **Universal Multi-Harness Sync (`scripts/hub_sync.py`)**
   One canonical hub mirrors rules, skills, subagents, slash commands, and MCP configs across **Antigravity**, **OpenCode (`v2.6+`)**, **DeepSeek Harness (`DSH`)**, and universal **`~/.agents/skills/`** harnesses (`Claude Code`, `Codex CLI`, `Cursor`, `Gemini CLI`).
5. **Perpetual Memory (`memory/memory.md`) + UI Taste Memory (`DESIGN.md`)**
   Agents read prior turn history at turn start, log every turn cleanly at turn end (kept local via `.gitignore`), and persist confirmed UI design/motion preferences per project in `DESIGN.md`.

---

## ⚡ 60-Second Setup: Paste This Prompt to Your AI Agent

Works in **Antigravity**, **OpenCode**, **DeepSeek Harness (`DSH`)**, **Claude Code**, **Codex**, **Cursor**, or **any CLI agent**:

```text
Clone and set up `https://github.com/ZelalemAzmera/Agents-Hub.git` for my machine and my current AI harness.

Follow these steps carefully:
1. Check my OS, CPU vs CUDA GPU availability, Python/Node/Git/Docker tools, and free disk space first. Recommend or choose an install path with comfortable disk headroom (never fill a tight OS/system drive with `.venv`s, `node_modules`, Playwright browsers, or model weights).
2. Clone the repo into `<CHOSEN_HUB_DIR>` and read `README.md`, `AGENTS.md`, `REGISTRY.md`, and `docs/HARNESS_SETUP.md`.
3. Run `python scripts/bootstrap.py --check` to inspect readiness and initialize local `memory/memory.md` from `memory/memory.template.md`.
4. Ask me (or detect automatically) which harness(es) I want wired (`antigravity`, `opencode`, `dsh`, `universal`, or `all`) and which optional agent runtimes from `agents_manifest.json` I want installed locally (`core`, specific agents like `skillspector,strix,ui-ux-pro-max,taste-skill,scroll-craft,graphify`, or all).
   - If my machine has no CUDA GPU, warn me before installing GPU-heavy audio/ML weights (`omnivoice`) and configure CPU-safe paths.
5. Run `python scripts/bootstrap.py --harness <chosen>` (and `--install <chosen_agents>` if requested) plus `python scripts/hub_sync.py --harness <chosen>` so my rules, skills, subagents, slash commands, and MCP templates are wired cleanly without clobbering existing provider keys.
6. Verify the setup and finish with a clear report listing:
   - What is verified working right now (harness wiring, live skills/subagents, disk free space)
   - Any optional API keys, OAuth logins (`opencode mcp auth <name>`), Docker runtimes, or `.env` files left for me to add in external projects
   - Any optional features or extras I can enable next.
```

---

## Manual Quickstart

```bash
git clone https://github.com/ZelalemAzmera/Agents-Hub.git
cd Agents-Hub

# 1. Inspect OS, GPU/CPU, disk headroom & agent readiness
python scripts/bootstrap.py --check

# 2. Wire your harness(es): antigravity | opencode | dsh | universal | all
python scripts/bootstrap.py --harness all

# 3. (Optional) Clone upstream agent repos & create isolated agent .venvs
python scripts/bootstrap.py --install skillspector,strix,ui-ux-pro-max,graphify
```

See **[docs/HARNESS_SETUP.md](docs/HARNESS_SETUP.md)** for full instructions covering **Antigravity IDE**, **OpenCode (`v2.6+`)**, **DeepSeek Harness (`DSH`)**, and **`~/.agents/skills/`** harnesses.

---

## What's Inside

### Specialized Agents (`agents/`)

| Category | Agent | Upstream Source | What It Does |
| :--- | :--- | :--- | :--- |
| **Security Gate** | `skillspector` | [NVIDIA/SkillSpector](https://github.com/NVIDIA/SkillSpector) | Pre-install YARA + Tree-sitter + OSV CVE gatekeeper for auditing agent skills, MCPs & repos. |
| **AppSec / Pentest** | `strix` | [usestrix/strix](https://github.com/usestrix/strix) | Autonomous AI pentester & OWASP/API auditor (Cloud + Local Docker + live `/models` failover). |
| **Reverse Eng.** | `rea` | [morluto/rea](https://github.com/morluto/rea) | Reverse-engineer shipped binaries, Electron/JS bundles, websites, APKs, WASM, firmware, signals & PCAPs (`rea` + `rea-wsl` MCPs & CLI: Frida, Ghidra 12.2, JADX 0.8.0, Kuna 1.1000, `binwalk 3.1`, `unblob`, `sigrok-cli`, `wakaru` & `AgentEnv`). |
| **UI / Design System** | `ui-ux-pro-max` | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | BM25 design-system & token generator, 7 design skills, `shadcn`/`magic` MCP wiring, 6-viewport WCAG & Slow-4G CLS audits. |
| **Web Craft** | `taste-skill` | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill) | Trade-weighted company/SaaS/product web builder (`start.mjs`, `copy-lint.mjs`, 100+ browser checks in `consistency.mjs`, `gate.mjs`). |
| **Scrollytelling** | `scroll-craft` | [nateherkai/scroll-craft](https://github.com/nateherkai/scroll-craft) | Interactive scroll-driven hero worlds, 8 page grammars, FFmpeg video scrubbing, Playwright visual checks. |
| **SEO / GEO** | `open-seo` | [every-app/open-seo](https://github.com/every-app/open-seo) | Live DataForSEO / GSC / AI search visibility audits via OpenSEO MCP. |
| **SEO Offline** | `seo-frameworks` | `skills/legacy-seo/` | Consolidates 84 zero-credit SEO/GEO/AEO, schema, and `llms.txt` playbooks cleanly without skill collisions. |
| **Code Knowledge** | `graphify` | [Graphify-Labs/graphify](https://github.com/Graphify-Labs/graphify) | AST, document & video knowledge graph builder + Graphify Cloud MCP. |
| **Web Research** | `agent-reach` | [Panniantong/Agent-Reach](https://github.com/Panniantong/Agent-Reach) | Read-only research across Web, YouTube transcripts, GitHub, X, Reddit, Facebook, Instagram & podcasts. |
| **Voice / TTS** | `omnivoice` | [k2-fsa/OmniVoice](https://github.com/k2-fsa/OmniVoice) | Zero-shot voice cloning, voice design & multilingual TTS across 600+ languages. |
| **Launch Video** | `brag` | [latent-spaces/brag](https://github.com/latent-spaces/brag) | Turn any project or website into a 15–25s launch video (`/brag` with Hyperframes + CC0/CC-BY audio + `librosa` cues + Kokoro `--voice` + `whisper-cpp` + MusicGen, or `/brag-slim`), frame-0 `brag.jpg`, `share-copy.txt` & `Website → brag → Social` pipeline. |
| **Social Growth (7)** | `linkedin-skills`, `x-skills`, `instagram-skills`, `youtube-skills`, `tiktok-skills`, `threads-skills`, `facebook-skills` | `sergebulaev/*` | Draft-ready platform marketers, humanizers, hook extractors & content planners (zero keys needed; optional Publora/Apify/Pixfaro). |

### Pure Skills (`skills/`)

| Skill Pack | Upstream Source | What It Does |
| :--- | :--- | :--- |
| **`prompt-master`** | [nidhinjs/prompt-master](https://github.com/nidhinjs/prompt-master) | 9-dimension intent extraction & optimized prompt builder across 14 AI tool families (`A`–`N`). |
| **`emil-skills`** | [emilkowalski/skills](https://github.com/emilkowalski/skills) | Emil Kowalski's 22 design-engineering & motion craft skills + persistent `DESIGN.md` workflow (`learn-taste`). |
| **`kuna-decompiler`** | [Noelo-Lab/kuna](https://github.com/Noelo-Lab/kuna) | Embedded `kuna 1.1000` CLI reversing & decompilation playbook (`decompile-project`, `decompile-all`, `strings`, `crypto`, `xrefs`, `--option` tuning). |
| **`legacy-seo`** | Curated 6-pack archive | 84 SEO/GEO/AEO playbooks exposed collision-free via `agents/seo-frameworks/`. |

---

## Repository Layout

```text
Agents-Hub/
├── AGENTS.md                  # Global operating rules, 3-way classification & security gate
├── GEMINI.md                  # Antigravity / Gemini entrypoint rule
├── REGISTRY.md                # Master catalog of all agents, pure skills & cross-agent pipelines
├── agents_manifest.json       # Machine-readable install & hardware manifest for bootstrap.py
├── agents/                    # Isolated specialized agents (AGENT.md + SKILL.md + scripts + local .venv)
├── skills/                    # Global pure skills (Markdown packs + references, never subagents)
├── scripts/
│   ├── bootstrap.py           # Cross-platform preflight, installer & harness wirer
│   └── hub_sync.py            # Bidirectional sync engine (Antigravity ↔ OpenCode ↔ DSH ↔ ~/.agents/skills)
├── templates/agent-template/  # Starter skeleton for new specialized agents
├── memory/memory.template.md  # Starter template for perpetual conversation memory (memory.md is gitignored)
└── docs/HARNESS_SETUP.md      # Detailed setup guide for Antigravity, OpenCode, DSH & universal harnesses
```

---

## Privacy & Security By Design

- **No Secrets Committed:** `.env` files, API keystores (`providers.json`, `detectors.env`), and private `memory/memory.md` chat logs are excluded via [`.gitignore`](.gitignore).
- **Lightweight Git Footprint:** Heavy `.venv/`, `node_modules/`, `hf_cache/`, browser downloads, and cloned upstream `agents/*/repo/` directories stay strictly local on your machine and are recreated on demand via `scripts/bootstrap.py`.
- **License:** Hub scripts, templates, and documentation are released under the [MIT License](LICENSE). Upstream repositories cloned locally retain their respective licenses.
