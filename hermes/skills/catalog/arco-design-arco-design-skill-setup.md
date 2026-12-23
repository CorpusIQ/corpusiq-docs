---
title: "Arco Design Skill - React and Vue Component Reference Setup"
description: "arco-design/arco-design-skill: 0.4K combined installs across 3 listings; complete Arco Design reference for React and Vue, for AI agents building UIs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/arco-design-arco-design-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "arco design", "react", "vue", "component library"]
---

# Arco Design Skill - Setup Guide

**Source:** [arco-design/arco-design-skill](https://www.skills.sh/arco-design/arco-design-skill) via skills.sh - 0.4K combined installs across 3 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 79 stars, MIT, `main` branch, last pushed 2026-06-03, entry SKILL.md plus component, overview and pattern references for React and Vue, 172 files.
**Category:** UI component library reference (React and Vue)
**Quality Tier:** 🟢 Green. 3 of 3 sampled skills, 3 scanners each: 9 Pass, 0 Warn, 0 Fail.

arco-design/arco-design-skill is a complete skill set for the Arco Design component libraries, so AI agents can use Arco accurately when building React or Vue applications. The React skill covers `@arco-design/web-react` (70 components, 5 overview guides, 5 pattern guides and 2 hooks references); the Vue skill covers `@arco-design/web-vue` (74 components, 5 overview guides and 5 pattern guides).

Each entry skill carries critical conventions (import patterns, controlled mode, sub-component access and Arco-specific differences from Ant Design), a categorized component index, and pattern references for complex scenarios. All sub-skills are marked `user-invocable: false`, so agents load them automatically based on description matching.

## Installation

The README carries no install command of its own; it documents the skill file structure and entry points. The skills.sh listing command is:

```bash
npx skills add arco-design/arco-design-skill
```

The two skills live in `skills/arco-design/` (React) and `skills/arco-design-vue/` (Vue), each an entry SKILL.md with component, overview, pattern and hooks references.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| arco-design | 250 | React reference for @arco-design/web-react: all 70 components with API, code examples, theming, i18n and patterns. |
| arco-design-vue | 141 | Vue 3 reference for @arco-design/web-vue: 74 components plus overview and pattern guides. |
| arco-design-skills | 1 | No counterpart in the current skills/ tree (the repo ships arco-design and arco-design-vue). |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Component-library answers are where agents hallucinate the most: a prop name, an import path or a controlled-mode convention from a different library. These skills pin the Arco API surface to the actual packages, so an agent writes runnable TSX or Vue instead of an Ant-Design-flavored guess.

Because the sub-skills are auto-loaded on description matching, a Hermes agent does not need to know which reference file to open; it loads the right component, overview or pattern reference for the task at hand.

## Usage

| You say | What happens |
|---|---|
| "Build a dashboard with Arco React" | Loads the React reference with component APIs, import patterns and theming. |
| "Write a Vue form with validation" | Loads the Vue reference for Form, useForm and pattern guides. |
| "Use a Table with remote data" | Applies the table-patterns guide for remote data and virtual scroll. |
| "Theme my app to dark mode" | Applies the theming guide (CSS variables, Less, dark mode). |
| "Switch my locale to Chinese" | Applies the internationalization guide for locale switching. |

## Verification

Confirm the two entry skills exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/arco-design/arco-design-skill/main/skills/arco-design/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/arco-design/arco-design-skill/main/skills/arco-design-vue/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| arco-design | Pass | Pass | Pass |
| arco-design-vue | Pass | Pass | Pass |
| arco-design-skills | Pass | Pass | Pass |

The sample covers all 3 indexed listings and all nine scanner cells are Pass. These are reference-only skills (Markdown component docs) with no executable code, so the flagged risk is negligible.

## Limitations

- Snapshot data, verified 2026-12-23: 392 combined installs across 3 indexed listings; 79 GitHub stars; MIT; last pushed 2026-06-03. Counts drift over time.
- The arco-design-skills listing has no counterpart directory in the current tree; the repo ships only arco-design and arco-design-vue.
- The repository has not been pushed since June 2026, so component APIs may lag newer Arco releases.
- The Vue entry skill description is written in Chinese; agents may need the React entry for English-first coverage.
- Reference files are component-granular, so a whole-suite install pulls many small files rather than one document.

## Related

- [Better Web UI - Frontend Design Skills Setup Guide](/hermes/skills/catalog/aladicf-better-web-ui-setup)
- [Design Engineering Skills - UI Craft for Agents](/hermes/skills/catalog/agentsorg-design-engineering-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Bklit UI - React Charts Skill Suite Setup](/hermes/skills/catalog/bklit-bklit-ui-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Point React work at arco-design and Vue work at arco-design-vue; the entry skills are separate on purpose.
- Let the auto-loading sub-skills handle component selection instead of hand-picking reference files.
- Use the pattern guides (form, table, modal) for complex scenarios before writing code from scratch.
- Check the controlled vs uncontrolled guide, since Arco differs from Ant Design on some conventions.
- Read the frontmatter `description` of the entry skills to confirm the trigger wording before relying on auto-load.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
