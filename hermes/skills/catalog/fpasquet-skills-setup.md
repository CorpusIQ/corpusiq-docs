---
title: "fpasquet Skills - Spec to Design System Workflow"
description: "fpasquet/skills: 2.8K combined installs across 5 indexed listings; French agent skills from UI specs to prototype, requirements, and design system."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/fpasquet-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-09"
tags: ["hermes skill", "agent skill", "skill setup", "design system", "ui specs", "react"]
---

# fpasquet Skills - Setup Guide

**Source:** [fpasquet/skills](https://www.skills.sh/fpasquet/skills) via skills.sh - 2.8K combined installs across 5 indexed listings; surfaced in the December 9, 2026 sweep

**GitHub:** [fpasquet/skills](https://github.com/fpasquet/skills), 0 stars, no LICENSE file, branch main, last pushed 2026-12-06, not archived. Five skills live under skills/<name>/SKILL.md, each with a README.md, a CHANGELOG.md, references, templates, and Node scripts; a validate-skills.mjs script and a CI workflow check the repository.

**Category:** French-language agent skills that take a product from mocked UI specs to a clickable prototype, a requirements document, and a React design system.

**Quality Tier:** 🟡 Yellow. 10 Pass, 5 Warn, 0 Fail across 5 sampled skills.

The repository is a five-skill chain for designing an application before development starts. specs-ui creates mocked UI specifications in HTML plus Tailwind (desktop and mobile screens, flows, rules); prototype-ui turns those into a clickable HTML plus Tailwind plus Alpine.js prototype with guided test scenarios; requirements-doc writes a full requirements document (the French cahier des charges) published as HTML and Markdown; design-system maintains a React design system (tokens, semantic classes, shadcn/ui, Storybook); and github-tickets creates, takes, finishes, and triages GitHub issues following the repo's own conventions.

Skills install with the vercel-labs skills CLI, which follows the Agent Skills specification. Documentation, instructions, and produced text are in French; the scripts are in English with French comments.

## Installation

With the skills CLI (source is <account>/skills from GitHub, or a local path):

```bash
npx skills add <source> --list
npx skills add <source> --skill specs-ui prototype-ui requirements-doc
npx skills add <source> --skill design-system requirements-doc
npx skills add <source> --skill specs-ui -a claude-code
npx skills add <source> --skill specs-ui -g
npx skills update
```

A project-scoped install writes a skills-lock.json at the repo root; commit that file, not the copies.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| requirements-doc | 904 | Write a full requirements document in Markdown and HTML with architecture, stack, costed lots, and risks. |
| design-system | 678 | Maintain a React design system: tokens, semantic classes, shadcn/ui on Radix, Storybook. |
| specs-ui | 604 | Create mocked UI specs in HTML plus Tailwind with desktop and mobile screens, flows, and rules. |
| prototype-ui | 340 | Turn specs into a clickable HTML plus Tailwind plus Alpine.js prototype with guided test scenarios. |
| github-tickets | 245 | Create, take, finish, and triage GitHub issues following the repo's own conventions. |

All 5 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

The chain encodes a design-before-code discipline: specs before prototype before requirements, so an agent commits to what it is building before writing it. Each skill keeps a short memory file (CONTEXTE.md, PROTOTYPE.md, REQUIREMENTS.md) so a later session resumes where the previous one stopped. The traceability pattern is notable: tests cite acceptance-criteria IDs, and a trace script measures coverage in CI. The validation discipline (folder name matches skill name, version matches CHANGELOG, and the description alone decides activation) is a concrete template for any skill author.

## Usage

| You say | What happens |
|---|---|
| Mock up my app before we build it | specs-ui produces annotated desktop and mobile screens in HTML plus Tailwind. |
| Make that clickable | prototype-ui wires the flows with Alpine.js and adds guided test scenarios. |
| Write the requirements for the dev team | requirements-doc produces a Markdown and HTML cahier des charges with costed lots. |
| Build the design system for the app | design-system sets up tokens, semantic classes, shadcn/ui, and Storybook. |
| Create a bug ticket | github-tickets creates the issue in the repo's template format, without duplicates. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/fpasquet/skills/main/skills/specs-ui/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/fpasquet/skills/main/skills/design-system/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/fpasquet/skills
```

Both SKILL.md paths and the skills.sh source page resolve (all three return 200).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-09) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| requirements-doc | Pass | Warn | Pass |
| design-system | Pass | Pass | Warn |
| specs-ui | Pass | Pass | Warn |
| prototype-ui | Pass | Pass | Warn |
| github-tickets | Pass | Pass | Warn |

requirements-doc carries a Socket Warn; four skills carry a Snyk Warn. 5 of 5 listings sampled.

## Limitations

- Snapshot data, verified 2026-12-09: 2,771 combined installs across 5 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-12-06. Counts drift over time.
- The repository has no LICENSE file, so confirm usage terms before adopting.
- Skills, documentation, and produced text are in French; non-French teams will need to translate the output.
- design-system and github-tickets run from a code agent, not the claude.ai chat; the chat path limits some features.

## Related

- [Super UX Skills - Product Behavior and UX Setup](/hermes/skills/catalog/super-ux-setup)
- [Design Project Skills - Design Systems and A11y Setup](/hermes/skills/catalog/thedesignproject-agent-skills-setup)
- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with npx skills add and commit the generated skills-lock.json so your team and CI get the same versions.
- Pin a commit or tag in the source to freeze versions; the lock then keeps a ref per skill.
- Run the three-skill chain in order: specs-ui, then prototype-ui, then requirements-doc.
- Copy the design-system tokens from specs with tokens.mjs; the audit flags a copy edited by hand.
- In CI, wire the trace script to measure acceptance-criteria coverage from your tests.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
