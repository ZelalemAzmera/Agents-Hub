# REA Cross-Agent Quality Multipliers

Combine **`rea`** with other specialized Agents Hub agents and pure skills inside any active project workspace:

## 1. `rea` → `strix` / `skillspector` (Binary & AppSec Surface Discovery)
- **When to use:** Auditing a compiled web bundle, Electron app, Android APK, or packaged service before running live pentests or security reviews.
- **Pipeline:**
  1. Run `rea` (`analyze-javascript-application`, `inspect-electron-fuses`, `inspect-android-package`, or `inspect-web-network-capture`) to extract real API routes, IPC channels, auth flows, and hidden endpoints.
  2. Hand extracted URLs/routes/schemas directly to **`strix`** (`agents/strix/scripts/strix_fallback.py` or `strix cloud`) for OWASP/API security testing, or scan unpacked scripts/skills via **`skillspector`** (`agents/skillspector/scripts/skillspector_gate.py`).

## 2. `rea` → `graphify` (Recovered Evidence → Queryable Knowledge Graph)
- **When to use:** Studying large obfuscated bundles, multi-module Electron/JVM/Android architectures, or reconstructed call paths.
- **Pipeline:**
  1. Export REA module imports, call paths, or recovered JavaScript sources (`recover_javascript_sources`, `project_android_application_graph`, `build_call_path`) into a local workspace folder.
  2. Run **`graphify`** on those recovered artifacts to cluster subsystems, identify god nodes, and trace dependencies across sessions.

## 3. `rea` (`AgentEnv`) → `taste-skill` / `scroll-craft` / `ui-ux-pro-max` (Clean Original UI Reconstruction)
- **When to use:** Studying how an existing web/app interaction, layout timing, or state machine behaves in the browser, then building an **original** implementation for your own product.
- **Pipeline:**
  1. Use **`rea`** (`capture_browser_scenario`, `inspect_web_page`, `inspect_web_event_listeners`) to document exact state transitions, timing curves, and data flow with citations.
  2. Pass your product requirements + behavioral notes to **`ui-ux-pro-max`** (tokens & `MASTER.md`), **`taste-skill`** or **`scroll-craft`** (original build guided by `<workspace>/DESIGN.md` & `emil-skills`), then verify visually via `design-audit.mjs` + `cls-audit.mjs`.

## 4. `rea` + `prompt-master` (Evidence-Cited Investigation Prompts)
- **When to use:** Complex reverse-engineering questions where vague prompts waste tokens or cause speculative claims.
- **Pipeline:**
  1. Invoke **`skills/prompt-master`** to turn a rough question into a strict **Evidence + Unknowns** investigation brief.
  2. Execute that brief through **`rea`** (`@rea` in OpenCode or `rea` skill + MCP in Antigravity), enforcing citations of exact offsets, module names, and explicit `record_unknown` gaps.
