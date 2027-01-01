# Agents & Skills Registry

Master catalog of all specialized agents (`d:\Projects\Agents\agents\`, globally exposed via `agents-hub`) and pure skills (`d:\Projects\Agents\skills\`, globally exposed via `skills-hub`).

## Agents (`d:\Projects\Agents\agents\` — Global via `agents-hub`)

| Agent | Folder | Status | Description |
| :--- | :--- | :--- | :--- |
| `omnivoice` | `agents/omnivoice/` | Active (CPU, D:) | Multilingual zero-shot TTS, voice cloning, and voice design across 600+ languages (`k2-fsa/OmniVoice`). |
| `agent-reach` | `agents/agent-reach/` | Active (CLI, D:) | Read-only internet research across Web, YouTube, GitHub, X/Twitter, Reddit, Facebook, Instagram, V2EX (`Panniantong/Agent-Reach`). |
| `open-seo` | `agents/open-seo/` | Active (Hosted MCP) | Live SEO keyword research, competitor analysis, audits, GSC, and AI visibility via Hosted OpenSEO MCP (`every-app/open-seo`). |
| `seo-frameworks` | `agents/seo-frameworks/` | Active (Offline Packs) | Consolidated wrapper exposing 84 offline SEO/GEO/AEO skills from 6 packs in `d:\Projects\Agents\skills\legacy-seo\` to any workspace without collisions. |
| `graphify` | `agents/graphify/` | Active (`[all]` + Cloud MCP, D:) | Local AST & multi-modal knowledge graph builder (`[all]` extras: video, neo4j/falkordb/postgres, LLM backends, 40+ languages) + Hosted Graphify Cloud MCP (`Graphify-Labs/graphify`). |
| `strix` | `agents/strix/` | Active (`1.8.0`, D:) | Autonomous AI pentesting, AppSec, OWASP/API testing & autofix via Strix Cloud + Local Docker (`D:\DockerWSL`) with multi-provider LLM failover (`scripts/strix_fallback.py`), `graphify` MCP, `strix view`, and CI/API templates (`usestrix/strix`). |
| `linkedin-skills` | `agents/linkedin-skills/` | Active (`Draft-Ready, D:`) | 12-skill LinkedIn marketing & content ops agent (posts, comments, replies, humanizer, hooks, content planner, Story Bank memory) with optional Publora/Apify/Pixfaro/AI-detector support per workspace (`sergebulaev/linkedin-skills`). |
| `x-skills` | `agents/x-skills/` | Active (`Draft-Ready, D:`) | 9-skill X (Twitter) growth & content agent (posts, threads, replies, humanizer, hooks, planner, profile audit, Story Bank) with optional Publora/Apify/Pixfaro (`sergebulaev/x-skills`). |
| `instagram-skills` | `agents/instagram-skills/` | Active (`Draft-Ready, D:`) | 9-skill Instagram growth agent (captions, carousels, hashtags, humanizer, hooks, planner, profile audit) with optional Publora/Apify/Pixfaro (`sergebulaev/instagram-skills`). |
| `youtube-skills` | `agents/youtube-skills/` | Active (`Draft-Ready, D:`) | 9-skill YouTube growth agent (titles, thumbnail briefs, hooks, SEO descriptions, community posts, channel audit) with optional Publora/`YOUTUBE_API_KEY`/Pixfaro (`sergebulaev/youtube-skills`). |
| `tiktok-skills` | `agents/tiktok-skills/` | Active (`Draft-Ready, D:`) | 8-skill TikTok growth agent (3s hooks, trend mapping, captions, humanizer, planner, profile audit) with optional Publora/Apify/Pixfaro (`sergebulaev/tiktok-skills`). |
| `threads-skills` | `agents/threads-skills/` | Active (`Draft-Ready, D:`) | 8-skill Meta Threads growth agent (posts, replies, hooks, humanizer, planner, profile audit) with optional Publora/Apify/Pixfaro (`sergebulaev/threads-skills`). |
| `facebook-skills` | `agents/facebook-skills/` | Active (`Draft-Ready, D:`) | 8-skill Facebook Page/Group marketing agent (posts, engagement, hooks, humanizer, Page audit) with optional Publora/Apify/Pixfaro (`sergebulaev/facebook-skills`). |
| `scroll-craft` | `agents/scroll-craft/` | Active (`0.3.1, D:`) | Scroll-driven interactive website builder agent (8 page grammars, depth heroes, FFmpeg `encode.ps1`, Playwright visual verification `shoot.mjs`, optional `kie.ai` asset gen) (`nateherkai/scroll-craft`). |
| `skillspector` | `agents/skillspector/` | Active (`2.13.9, D:`) | NVIDIA LangGraph security scanner for AI agent skills, MCPs & repos (71 patterns, YARA, Tree-sitter AST, OSV.dev CVEs, `--no-llm` gatekeeper + multi-provider failover wrapper `scripts/skillspector_gate.py`) (`NVIDIA/SkillSpector`). |
| `ui-ux-pro-max` | `agents/ui-ux-pro-max/` | Active (`v2.5.0, D:`) | 7-skill UI/UX intelligence & design suite (`ui-ux-pro-max`, `brand`, `design`, `design-system`, `banner-design`, `slides`, `ui-styling`), Python BM25 design-system/token/preview generator, global `shadcn` MCP, optional `@21st-dev/magic` helper, and 6-viewport Playwright WCAG audit (`scripts/design-audit.mjs`) (`nextlevelbuilder/ui-ux-pro-max-skill`). |
| `taste-skill` | `agents/taste-skill/` | Active (`v2.5.1, D:`) | Website builder & Chrome DevTools verification agent (`design-taste-frontend` `v2.5.1`): trade-weighted palette/type dealing (`start.mjs`), Wikimedia/offline photos & full-colour icons, WebGL moments, `copy-lint.mjs`, 100+ real-browser checks (`consistency.mjs`), `gate.mjs`, and `D:` `TASTE_SKILL_TMP` + `TASTE_SKILL_RECENT` (`Leonxlnx/taste-skill`). |
| `rea` | `agents/rea/` | Active (`7.1.0, D: + WSL2`) | Reverse Engineer Anything agent (`rea-agents@7.1.0`, skill `v64`) with portable Node `v24.24.0`, Frida `17.23.2`, OpenJDK `25`, Ghidra `12.2`, and JADX `0.8.0` on `D:`, `kali-linux` WSL2 Linux/ELF/firmware/signal/JS stack (`scripts/rea_wsl.ps1`: Kuna `1.1000`, `gdb`, `rizin`, `binutils`, `strace`, `ltrace`, `wabt`, `yara`, `tshark`, `binwalk 3.1.0`, `unblob 26.6.4`, `sigrok-cli 0.7.2`, `wakaru 1.14.0`), dual global MCPs (`rea` Windows + `rea-wsl` Kali WSL2, `285` tools each), and Cross-Agent Multipliers (`morluto/rea`). |
| `brag` | `agents/brag/` | Active (`0.6.0, D:`) | Project launch video agent (`/brag` + `/brag-slim`) with local `hyperframes@0.10.85` + bundled `hyperframes`, `hyperframes-cli`, `hyperframes-registry`, and `media-use` skills, CC BY 4.0 music + 260 CC0 SFX, `whisper-cpp` (`b5907`) for `transcribe`, Python `.venv` (`librosa`/`numpy`/`scipy`/`soundfile`, `kokoro-onnx 0.7.0` `--voice`, CPU `torch` + `transformers` MusicGen), D:-pinned runner (`scripts/brag_run.ps1`), FFmpeg frame-0 poster bake, `share-copy.txt`, and `Website → brag → Social` pipeline (`templates/cross-agent-pipeline.md`) (`latent-spaces/brag`). |

## Pure Skills (`d:\Projects\Agents\skills\` — Global via `skills-hub`)

| Skill | Folder | Status | Description |
| :--- | :--- | :--- | :--- |
| `prompt-master` | `skills/prompt-master/` | Active (`v1.8.2`, Pure Skill) | Prompt optimization & decompilation: 9-dimension intent extraction, 14 tool templates (`A`–`N`), and 37 credit-killing patterns (`nidhinjs/prompt-master`). |
| `emil-skills` | `skills/emil-skills/` | Active (`v1.0.0`, Pure Skill Pack, `22` skills) | Emil Kowalski's 22 design-engineering & motion skills (`emil-design-eng`, `animate`, `choreograph`, `gestures`, `review-animations`, `improve-animations`, `fix-layout-shift`, `interrupt-ui`, `break-ui`, `mobile-native`, `apple-design`, `write-swift`, etc.) + UI/perf cheatsheets (`emilkowalski/skills`). |
| `kuna-decompiler` | `skills/kuna-decompiler/` | Active (`v1.1000`, Pure Skill) | Embedded `kuna 1.1000` CLI reversing & optimization skill (`decompile-project`, `decompile-all`, `strings`, `crypto`, `xrefs`, `--option` tuning, `--raw-image` recovery) extracted from `Noelo-Lab/kuna`. |
| `legacy-seo` | `skills/legacy-seo/` | Archived Pack (`84` skills) | 6 curated SEO/GEO/AEO skill packs exposed globally via `agents/seo-frameworks/`. |

## Agent ↔ Skill Collaboration (Any Workspace)
Agents and pure skills can freely work together on any task (sequentially, via `invoke_subagent`, shared workspace files, or MCPs):
- `prompt-master` ↔ Any Agent (`strix`, `agent-reach`, `open-seo`, `graphify`, `omnivoice`): craft/refine scan `--instruction` blocks, research queries, SEO briefs, or TTS scripts.
- `agent-reach` → `graphify`: turn web/YouTube/GitHub research into queryable knowledge graphs.
- `graphify` MCP → `strix`: wired in `~/.strix/mcp-servers.json` so security agents query codebase structure during pentests.
- `seo-frameworks` ↔ `open-seo`: pair offline GEO/schema/audit frameworks with live DataForSEO/GSC metrics.
- `agent-reach` / `open-seo` / `strix` → `omnivoice`: convert research briefs or reports into speech/audio.
- `agent-reach` / `open-seo` / `prompt-master` → Social Suite (`linkedin-skills`, `x-skills`, `instagram-skills`, `youtube-skills`, `tiktok-skills`, `threads-skills`, `facebook-skills`) → `omnivoice`: research trends/keywords, craft & cross-repurpose native social content, and voice audio/video scripts.
- `open-seo` / `seo-frameworks` + `prompt-master` → `scroll-craft` (`templates/cross-agent-pipeline.md` + `brand-kit.template.md`) → `strix` → `omnivoice` / Social Suite: full SEO + prompt-engineered scroll site build, Playwright/LAN verification, security audit, and launch distribution.
- `ui-ux-pro-max` + `taste-skill` (`v2.5.1`) / `scroll-craft` + `open-seo` + `prompt-master` → `emil-skills` → `gate.mjs` / `copy-lint.mjs` / `consistency.mjs` + `design-audit.mjs` + `cls-audit.mjs` → `strix` → `omnivoice`/Social Suite: choose `taste-skill` (company/SaaS/place sites) or `scroll-craft` (kinetic video scrollytelling) by brief, cross-pollinate `ui-ux-pro-max` tokens + `shadcn`/`magic` MCP, enforce `DESIGN.md` & `emil-skills` motion craft, verify via `gate.mjs` + `consistency.mjs` + `cls-audit.mjs`, and pentest (`strix`).
- `skillspector` → Hub Pre-Install Gatekeeper (`scripts/skillspector_gate.py`): audit newly cloned GitHub skills, MCP manifests, and npm lockfiles before adding them to `agents/` or `skills/`, complementing `strix` (live app/codebase pentesting).
- `rea` Cross-Agent Multipliers (`agents/rea/templates/cross-agent-multipliers.md`):
  - `rea` → `strix` / `skillspector`: extract compiled binary/Electron/APK/API surfaces first, then feed concrete targets to `strix` for AppSec pentesting or `skillspector` for script gating.
  - `rea` → `graphify`: turn recovered module maps and call paths into queryable knowledge graphs.
  - `rea` (`AgentEnv`) → `taste-skill` / `scroll-craft` / `ui-ux-pro-max`: inspect live web/app mechanics with evidence, then rebuild clean original UI following `DESIGN.md`.
  - `rea` + `prompt-master`: craft strict evidence-cited investigation briefs (`observed facts + unknowns`).
- `brag` Cross-Agent Multipliers (`agents/brag/AGENT.md`):
  - `ui-ux-pro-max` / `taste-skill` / `scroll-craft` / `emil-skills` → `brag`: convert built sites/UIs (`DESIGN.md` + real components/screenshots) into 15–25s launch videos (`brag.mp4` + frame-0 `brag.jpg`).
  - `brag` → Social Suite (`linkedin-skills`, `x-skills`, `instagram-skills`, `youtube-skills`, `tiktok-skills`, `threads-skills`, `facebook-skills`): export `landscape` / `vertical` / `square` cuts + `share-copy.txt` directly into multi-platform launch distribution.
  - `brag` + `prompt-master` + `omnivoice` (or `rea` `AgentEnv`): sharpen hooks/punchlines, add 600+ language TTS voiceovers, or showcase captured interactive app demos.

## Dual-IDE Unified Bridge (`Antigravity ↔ OpenCode v2.6+`)

- **Sync Engine (`scripts/hub_sync.py`)**: Bidirectional state-tracked sync (`d:\Projects\Agents\.hub-sync-state.json`) keeping Antigravity and OpenCode (`C:\Users\zelal\.config\opencode\`) mirrored without touching OpenCode's provider-managed `opencode.json`.
  - **Rules**: Syncs `C:\Users\zelal\.gemini\config\plugins\agents-hub\rules\AGENTS.md` ↔ `C:\Users\zelal\.config\opencode\AGENTS.md` (and `AGENTS.md` + `REGISTRY.md` via `opencode.jsonc` `instructions`).
  - **MCP Servers**: Maps Antigravity `mcp_config.json` + hub/plugin MCPs ↔ OpenCode `opencode.jsonc` (`mcp.servers`) plus OpenCode-only `chrome-devtools-mcp` (`D:\Projects\Agents\agents\ui-ux-pro-max\node_modules\chrome-devtools-mcp`).
  - **Skills / Subagents / Commands**: Mirrors `agents/` (`19`), active `skills/` (`prompt-master`, `emil-skills`, `kuna-decompiler`), Markova `memory`, installed domain plugins (`figma`, `supabase`, `vercel-plugin`, `android-cli-plugin`), and enabled science plugins (`chemistry`, `genomics`, `scientific-literature`, `structural-biology`, `science-overview` via `--with-science` persisted in `.hub-sync-state.json`) into `C:\Users\zelal\.config\opencode\skills\*/SKILL.md` with explicit Hub Agent vs. Pure Skill classification tags, mirrors OpenCode user-added skills back to `C:\Users\zelal\.gemini\config\skills\`, and auto-exposes all `agents/` directories + `codex` + `social-suite` coordinator (`21` OpenCode subagents in `agents/*.md`) alongside `9` global commands (`commands/*.md`: `/brag`, `/brag-slim`, `/setup-agent`, `/rea`, `/tts`, `/pentest`, `/security-gate`, `/design-site`, `/hub-sync`).
- **Auto-Sync Hooks**:
  - OpenCode startup & memory enforcement plugin: `C:\Users\zelal\.config\opencode\plugins\agents-hub-sync.js`.
  - Windows background scheduler: `AgentsHub-BiSync` (runs `pythonw.exe "d:\Projects\Agents\scripts\hub_sync.py" --quiet` every 2 minutes).

## How Other Agents Should Load This Registry

1. Read this `REGISTRY.md` to locate the target agent (`agents/<name>/`) or pure skill (`skills/<name>/`).
2. Read the target `SKILL.md` (and `AGENT.md` + `skills/` for agents) before executing the task in the active project workspace.
3. Follow all rules in `d:\Projects\Agents\AGENTS.md`, including the strict Perpetual Conversation Memory Protocol (`memory/memory.md`).
