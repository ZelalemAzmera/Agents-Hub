# SEO Frameworks & Offline Skill Packs (`seo-frameworks`)

- **Agent ID**: `seo-frameworks`
- **Location**: `d:\Projects\Agents\agents\seo-frameworks\`
- **Skill Archive Path**: `d:\Projects\Agents\skills\legacy-seo\`
- **Classification**: Consolidated Agent Wrapper for 6 offline/methodology SEO & GEO skill packs (`84` specialized `SKILL.md` playbooks).

## Why This Exists
These 6 SEO/GEO packs were moved out of global plugin discovery so they do not flood Antigravity's `<skills>` context budget or collide with **`open-seo`** (`keyword-research`, `competitor-analysis`, `seo-audit`). Wrapping them here keeps all 84 playbooks cleanly callable from **any external project**.

## Included Packs (`d:\Projects\Agents\skills\legacy-seo\`)
1. **`aaron-he-zhu-seo-geo`** (20 skills): CORE-EEAT & CITE frameworks (`keyword-research`, `competitor-analysis`, `content-gap-analysis`, `content-quality-auditor`, `content-refresher`, `entity-optimizer`, `geo-content-optimizer`, `internal-linking-optimizer`, `meta-tags-optimizer`, `on-page-seo-auditor`, `schema-markup-generator`, `seo-content-writer`, `serp-analysis`, `technical-seo-checker`, `backlink-analyzer`, `domain-authority-auditor`, `rank-tracker`, `performance-reporter`, `alert-manager`, `memory-management`).
2. **`seranking-seo-skills`** (32 skills): Technical audits, content briefs, local GMB visibility, AI search share-of-voice, hreflang, schema, sitemap, agency proposals, and social distribution playbooks.
3. **`thesmokedev-geo-skills`** (29 skills + scripts): GEO/AI-search auditing (`geo-audit`, `geo-citability`, `geo-crawlers`, `geo-llmstxt`, `geo-schema`, `geo-technical`, `programmatic-seo`, `site-architecture`, `seo-audit`, `geo-report-pdf`, etc.).
4. **`staksoft-geo-seo-aeo`** (`web-optimization`)
5. **`yanivgoldenberg-seo-geo`** (`seo-geo-audit`)
6. **`willscott-geo-foundations`** (`geo-foundations`)

## How to Call from Any Workspace
1. Read `SKILL.md` in this folder to pick the matching pack/playbook.
2. Read the exact target playbook at `d:\Projects\Agents\skills\legacy-seo\<pack>\skills\<skill>\SKILL.md` (and any `scripts/` or `references/` inside that pack).
3. Execute inside the **active external project workspace**. When live paid keyword/SERP/GSC data is needed, prefer `open-seo`.
