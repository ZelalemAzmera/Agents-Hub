---
name: emil-skills
description: >-
  Emil Kowalski's 22 design-engineering & motion skills (emil-design-eng, animate,
  animate-expo, choreograph, gestures, animation-performance, animation-vocabulary,
  review-animations, improve-animations, find-animation-opportunities, remove-animations,
  apple-design, mobile-native, break-ui, fix-layout-shift, interrupt-ui, prototype,
  pick-ui-library, learn-taste, ask-emil, ask-sonner, write-swift) plus UI and
  performance cheatsheets. Pure skill pack globally exposed via skills-hub.
---

# Emil Kowalski Design Engineering & Motion Skills (`emil-skills`)

- **Source Repo**: `https://github.com/emilkowalski/skills` (`emil@1.0.0`, MIT)
- **Location**: `d:\Projects\Agents\skills\emil-skills\` (globally accessible from any workspace via `skills-hub`)
- **Quick Cheatsheets & Templates**: `./ui-cheatsheet.md` · `./performance-cheatsheet.md` · `./templates/DESIGN.template.md` · `./templates/swift-setup.md`

## How to Use From Any Workspace
1. **Load Project Taste First (`DESIGN.md`)**: Before building or editing UI, check if `./DESIGN.md` exists in the active project and read it (bootstrap one from `./templates/DESIGN.template.md` when starting).
2. Match the user's UI/motion task to **1** focused sub-skill below (read `./skills/<name>/SKILL.md` + any companion `RECIPES.md`/`AUDIT.md`/`CATALOG.md`/`STANDARDS.md`/`API.md`/`PICKER.md` before applying). For full routing help, read `./skills/ask-emil/SKILL.md`.
3. **Cross-Agent Collaboration (`ui-ux-pro-max` & `scroll-craft`):**
   - Build initial tokens/typography/layout with `agents/ui-ux-pro-max` (`shadcn` + `magic` MCP) or `agents/scroll-craft`.
   - Apply `./skills/emil-design-eng`, `./skills/animate`, `./skills/choreograph`, `./skills/gestures`, and `./skills/mobile-native` for motion physics, easing, interruptibility, and micro-details.
   - Verify layout stability & motion with `./skills/fix-layout-shift` using our preconfigured Slow-4G CLS + before/after video harness on `D:` (run multi-route checks anytime: `node "d:\Projects\Agents\agents\ui-ux-pro-max\scripts\cls-audit.mjs" --url "http://localhost:3000" --routes "/,/pricing" --label before` → fix → `--label after --compare`), `./skills/break-ui`, `./skills/interrupt-ui`, `./skills/review-animations`, and `ui-ux-pro-max/scripts/design-audit.mjs`.
   - **Host Storage Rule**: Keep browser/Playwright caches, temp profiles, and toolchains on `D:` (never write large artifacts to `C:`, which must retain Windows/Antigravity headroom).
   - Run `./skills/learn-taste` at the end of a UI session to capture user style corrections into `./DESIGN.md`.
   - For native Swift (`./skills/write-swift`), check `./templates/swift-setup.md` (`swift --version` >= `6.2`/`6.3`) before compiling: local `swift` is optional and not preinstalled on Windows — install Swift `6.3+` from `https://www.swift.org/install/windows/` onto `D:` (or use macOS/Linux DevContainers) when local compilation is needed.

## All 22 Bundled Sub-Skills (`./skills/`)

| Flow / Category | Sub-Skill | Purpose |
| :--- | :--- | :--- |
| **Router** | `ask-emil` | Pick the exact skill or sequence for a UI situation |
| **Foundation** | `emil-design-eng` | Core polish philosophy, Before/After table review, decision framework |
| **Foundation** | `apple-design` | WWDC Fluid Interfaces (velocity, springs, optical sizing, depth) for web |
| **Foundation** | `animation-vocabulary` | Exact motion terminology so prompts name the right physics/behavior |
| **Prototyping** | `prototype` | Multi-variant UI exploration behind an instant live switcher (`PICKER.md`) |
| **Library Choice** | `pick-ui-library` | Choose vetted primitives (toasts, dialogs, drawers, drag/drop, charts) |
| **Building Motion** | `animate` | Single web animations: whether to animate, curves, properties, exit (`RECIPES.md`) |
| **Building Motion** | `choreograph` | Staggers, hero entrances, view swaps, parallel vs sequenced motion (`RECIPES.md`) |
| **Building Motion** | `gestures` | 1:1 pointer-tracked drag, swipe, snap sheets, release velocity |
| **Building Motion** | `animate-expo` | React Native & Expo gestures, sheets, haptics, off-JS-thread motion (`RECIPES.md`) |
| **Building Motion** | `ask-sonner` | Sonner toast setup, styling, recipes, and fixes (`API.md`) |
| **Verification** | `review-animations` | Strict motion diff review against Emil's standards (`STANDARDS.md`) |
| **Verification** | `break-ui` | Worst-case stress data (long names, empty lists, counts, RTL/emoji) (`CATALOG.md`) |
| **Verification** | `fix-layout-shift` | Slow-4G + cold-cache CLS recording & cause fixes at 390/1440 (`CATALOG.md`) |
| **Verification** | `interrupt-ui` | Interrupt animations at 30%/70% mid-flight; fix jumps & blocked clicks |
| **Verification** | `mobile-native` | Fix sticky hover, 100vh, input zoom, tap flash, and safe areas |
| **Performance** | `animation-performance` | Fix dropped frames, composited props, React ref updates, blur cost |
| **Codebase Upkeep** | `improve-animations` | Read-only codebase motion audit + self-contained plans (`AUDIT.md`, `PLAN-TEMPLATE.md`) |
| **Codebase Upkeep** | `find-animation-opportunities` | Spot places that benefit from motion (and reject decorative clutter) |
| **Codebase Upkeep** | `remove-animations` | Strip unnecessary animations on high-frequency / keyboard flows |
| **Continuous Taste** | `learn-taste` | Turn session corrections into rules inside project `DESIGN.md` |
| **Native iOS** | `write-swift` | Modern Swift 6.3+ data-race-safe concurrency, value types, Swift Testing |
