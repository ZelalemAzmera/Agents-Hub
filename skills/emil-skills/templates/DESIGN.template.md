# Project UI Design & Taste Rules (`DESIGN.md`)

> Place a filled copy at `./DESIGN.md` at the root of your active project.
> **Rule:** Before building or editing UI in this project, read `./DESIGN.md` alongside any `MASTER.md` / `brand-kit.md`.
> After finishing a UI session where the user corrected styling, motion, or layout details, run `emil-skills` (`skills/learn-taste/SKILL.md`) to turn each confirmed correction into a concrete rule below.

## Surfaces
- <!-- Example: **Raised surfaces (cards, popovers, menus) use `shadow-raised`, never a solid border.**
  Why: solid borders look flat and heavy; shadows adapt cleanly across light/dark surfaces.
  2026-12-15: "quote from user" -->

## Color
- <!-- Tie surface, text, border, and accent roles to generated tokens (`tokens.css` / `tokens.json`). -->

## Typography
- <!-- Document optical sizing, tracking (`-0.02em` headings), body measure (`max-width: 65ch`), and `tabular-nums` for changing numbers. -->

## Spacing & layout
- <!-- Fixed container bounds, explicit `img`/`Avatar` dimensions (zero CLS), and responsive breakpoints (`360/390/768/1024/1440/1920`). -->

## Motion
- <!-- Easing tokens (`ease-out` under 300ms, never `ease-in` on dropdowns/popovers), interruptibility, and no animations on 100+/day keyboard actions. -->

## Interaction
- <!-- Instant `:active` press feedback (`scale(0.97)`), `transform-origin: var(--transform-origin)` on popovers, ≥44×44px mobile tap targets, visible focus rings. -->

## Copy
- <!-- Date formatting (>7 days → absolute), `Intl.PluralRules` counts, prohibited buzzwords/patterns. -->
