# Design Plan Workflow (UI/UX Pro Max)

Before writing UI markup from any project workspace:

1. Generate the complete design system and machine-readable tokens:
```powershell
python "d:\Projects\Agents\agents\ui-ux-pro-max\skills\ui-ux-pro-max\scripts\search.py" "<product/industry + keywords>" --design-system --tokens css --persist --preview -p "<Project Name>" --output-dir "."
```
   - Optional expressive dials (`1-10`): `--variance <1-10> --motion <1-10> --density <1-10>`
   - Optional W3C Design Tokens JSON: `--tokens dtcg`
   - Optional RTL support check (Arabic/Hebrew/Persian/Urdu): `--rtl` (or `--rtl full`)

2. Pull domain specifics if needed:
   - `--domain color "<industry> <mood>"`
   - `--domain typography "<mood>"`
   - `--domain ux "<pattern>"`
   - `--stack <react|nextjs|html-tailwind|shadcn|vue|svelte|astro|...>`

3. Apply distinctive craft rules (`skills/design`, `skills/brand`, `skills/design-system`, and `scroll-craft` if building a scroll site): lock 1 clear aesthetic tone, typography pair, 6-role palette, spacing scale, and 1 memorable signature element before coding.
