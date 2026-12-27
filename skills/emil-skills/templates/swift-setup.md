# Swift 6.3+ Pre-Flight & Environment Guide (`write-swift`)

`d:\Projects\Agents\skills\emil-skills\skills\write-swift\SKILL.md` targets **Swift 6.3** (with `6.4` preview notes and Swift `6.2` concurrency semantics).

## 1. Check Toolchain Availability in the Active Workspace
Before compiling or running `swift test` in a Swift workspace:
```powershell
swift --version
```
- **Current Hub Machine Status**: `swift` / `swiftc` is **not installed on PATH** (Windows host, `C:` has very low free space). Pure code authoring/review with `write-swift` works anywhere immediately; compilation requires installing Swift in the target environment.

## 2. Enabling Swift 6.3+ Later (Only If You Build Swift Locally)
- **Windows (installs ~2+ GB — strictly target `D:` so `C:` keeps Windows/Antigravity headroom)**:
  - Install Swift `6.3+` from <https://www.swift.org/install/windows/> onto **`D:`** (or use macOS/Linux DevContainers + CI runners for native iOS/macOS `Xcode` / `swift test`).
- **Baseline Check**: Verify `swift --version` reports `6.2+` / `6.3+` before relying on `@concurrent` and main-actor-by-default rules (`write-swift` §3).
