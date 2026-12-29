---
title: "Blutui Context Skills - Canopy and Guidelines Setup"
description: "blutui/context: 0.2K combined installs across 3 listings; Blutui skills for Canopy blocks, project guidelines and new-site setup."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/blutui-context-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "blutui", "canopy", "cms"]
---

# Blutui Context Skills - Setup Guide

**Source:** [blutui/context](https://www.skills.sh/blutui/context) via skills.sh - 0.2K combined installs across 3 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-12-03, skills under `skills/<name>/SKILL.md`, 34 files.
**Category:** Blutui site development (Canopy block templates, project guidelines and new-site setup)
**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 9 Pass, 0 Warn, 0 Fail.

blutui/context is the engineering guidance repository for Blutui projects, published by the Blutui team. It ships three skills: project guidelines that an agent should load before touching any Blutui project, Canopy block templates for building editable page sections, and an interactive get-started skill for scaffolding a new site.

The guidelines skill is the backbone, carrying rules for templates, layouts, collections, forms, routing, Courier, Canopy and Cassettes. The Canopy blocks skill documents the block system in detail, including nested and parent blocks and the migration path off deprecated elements.

## Installation

Install the skills via skills.sh:

```bash
npx skills add blutui/context
```

The GitHub README is a single title line and carries no install commands; install through the skills.sh listing, and run the get-started skill from a project folder created with `courier create`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| blutui-project-guidelines | 103 | Follow Blutui guidelines for templates, collections, forms, routing and Courier. |
| blutui-canopy-blocks | 54 | Build and edit reusable Canopy block templates and block areas. |
| get-started | 21 | Interview the user and scaffold a new Blutui site, only on /get-started. |

No indexed listings fall below the table cutoff; all 3 appear above.

## Why This Matters for Hermes Agents

Framework-specific context is where generic agents produce the most subtle breakage: correct-looking templates that violate project conventions, forms wired the wrong way, or Canopy areas left uneditable. This suite loads the platform's own rules ahead of code, so an agent writes Blutui work that matches what the platform expects.

The Canopy blocks skill is a good example of the depth that matters: it covers block settings, nested and parent blocks, and migrating deprecated cms_* elements to blocks, which are exactly the details a generic agent would otherwise get wrong.

For Hermes builders, the three skills model a clean split: always-on guidelines, feature-specific reference, and an explicit opt-in setup flow that only runs when the user asks.

## Usage

| You say | What happens |
|---|---|
| "Set up a new Blutui site" | Loads get-started, interviews the user, then builds and pushes to staging. |
| "Add an editable section to this page" | Loads blutui-canopy-blocks and builds a Canopy block template. |
| "Wire up a form on my Blutui project" | Loads blutui-project-guidelines and follows the forms rules. |
| "Migrate these old Canopy elements to blocks" | Loads blutui-canopy-blocks and converts deprecated cms_* elements. |
| "Build a gallery with child blocks" | Loads blutui-canopy-blocks and uses the nested block config. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/blutui/context/main/skills/blutui-canopy-blocks/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/blutui/context/main/skills/blutui-project-guidelines/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| blutui-project-guidelines | Pass | Pass | Pass |
| blutui-canopy-blocks | Pass | Pass | Pass |
| get-started | Pass | Pass | Pass |

All 3 indexed listings carry clean Pass verdicts across all three scanners.

## Limitations

- Snapshot data, verified 2026-12-28: 178 combined installs across 3 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-12-03. Counts drift over time.
- The repository has no LICENSE file, so reuse terms are unspecified.
- The README is a single title line with no install or usage detail; everything lives in the skill files.
- The get-started skill is opt-in and should never be loaded automatically.
- The suite targets Blutui specifically, so it is only useful for Blutui projects.

## Related

- [Webflow Skills - Site Building for Agents Setup](/hermes/skills/catalog/webflow-skills-setup)
- [Webflow Agent Skills - Designer API and Components Setup](/hermes/skills/catalog/224-industries-webflow-skills-setup)
- [EmDash CMS Skills - Astro CMS Agent Suite](/hermes/skills/catalog/emdash-cms-skills-setup)
- [Astro Skills - Island Architecture for Agents](/hermes/skills/catalog/astrolicious-astro-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load blutui-project-guidelines before writing any Blutui code or config, even for small edits.
- Reserve get-started for the explicit /get-started request; never trigger it automatically.
- Keep the rules/ files with their SKILL.md when copying, since the guidelines reference them.
- Use the Canopy blocks skill for any nested or parent block work, where the child config is easy to get wrong.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
