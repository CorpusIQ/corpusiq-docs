---
title: "OpenHands Extensions - Agent Skills Registry Setup"
description: "openhands/extensions: 4.9K combined installs across 89 indexed listings. OpenHands extension registry with skills, plugins and apps for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/openhands-extensions-setup/"
robots: "index,follow"
last_updated: "2026-12-01"
tags: ["hermes skill", "agent skill", "skill setup", "openhands", "skill registry", "agent extensions"]
---

# OpenHands Extensions - Setup Guide

**Source:** [openhands/extensions](https://www.skills.sh/openhands/extensions) via skills.sh - 4.9K combined installs across 89 indexed listings; first seen 2026-12-01 (Dec 1 morning sweep)

**GitHub:** [openhands/extensions](https://github.com/openhands/extensions), 190 stars, MIT license, branch main, last pushed 2026-12-01, not archived. Skills live in skills/<name>/SKILL.md, one directory per skill; plugins live in plugins/<name>/ and apps in apps/.

**Category:** Agent Skills Registry - OpenHands extension registry with skills, plugins and Agent Canvas apps

**Quality Tier:** 🟠 Community tier. Of 20 sampled skills the three scanners returned 52 Pass, 7 Warn and 1 Fail cells; the lone Fail is vercel on Snyk, so treat the suite as community-grade.

openhands/extensions is the public extensions registry for OpenHands, the open-source AI software engineer. It collects reusable skills (Markdown guidelines with progressive disclosure), plugins (executable code with hooks and scripts) and Agent Canvas apps, and skills.sh indexes 89 listings for the repo. The README's auto-generated catalog counts 85 extensions across two marketplaces: 74 skills and 11 plugins.

Skills follow the AgentSkills-style layout, one directory per skill with a SKILL.md, and the registry data is published as both the @openhands/extensions npm package and the openhands-extensions Python package so other services read the same catalog without duplication. The repo has 190 stars, an MIT license and was last pushed 2026-12-01.

## Installation

This is a registry rather than an installable bundle: skills and plugins are consumed through OpenHands, and there is no single skill-install CLI in the README. Two package installs are documented for programmatic consumers. The Python catalog package:

```bash
pip install git+https://github.com/OpenHands/extensions.git
```

The npm catalog package (requires Node.js 18.20.0 or newer):

```js
import { AUTOMATION_CATALOG, INTEGRATION_CATALOG } from "@openhands/extensions";
```

To bring an individual skill into a workspace, use the add-skill skill, whose catalog description is "Add (import) an OpenHands skill from a GitHub repository into the current workspace."

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ssh | 1,281 | SSH connections, key generation, config and SCP transfers |
| code-review | 252 | Reviewing code for correctness, security and maintainability |
| docker | 127 | Running Docker commands and managing containers in a container environment |
| codereview-roasted | 119 | Roast-style code review command inside the code-review skill |
| jupyter | 108 | Reading, editing, executing and converting Jupyter notebooks |
| security | 98 | Secure coding, authentication, authorization and data protection |
| bitbucket | 98 | Bitbucket Cloud and Data Center integration hub |
| github-pr-review | 90 | Posting PR review comments via the GitHub API |
| agent-memory | 79 | Persisting repository knowledge in AGENTS.md files |
| github-actions | 77 | Creating, debugging and testing GitHub Actions workflows |
| vercel | 76 | Deploying and managing Vercel applications |
| skill-creator | 76 | Authoring new skills with best-practice structure |
| flarglebargle | 76 | Test skill responding to the magic word flarglebargle |
| readiness-report | 73 | Indexed listing with no directory counterpart in the current tree |
| openhands-api | 72 | OpenHands Cloud REST API reference |
| datadog | 72 | Querying Datadog logs, metrics, traces and monitors |

The remaining 73 indexed listings range from 1 to 68 installs.

## Why This Matters for Hermes Agents

openhands/extensions is the public registry pattern for agent skills, so it is a reference for how a mature agent platform organizes and distributes reusable capabilities. Skills follow the AgentSkills-style layout, one directory per skill with a SKILL.md and progressive disclosure, the same shape Hermes skills use. The catalog separates skills (Markdown guidance), plugins (executable hooks and scripts) and apps (Canvas UI), which is a clean taxonomy for deciding where a capability belongs. The registry is also published as npm and Python packages, so the same catalog data feeds multiple consumers without duplication. For a Hermes agent builder it shows how to ship a large skill library with per-skill security sampling and a marketplace JSON manifest, and it is a reminder that index names drift from the tree: readiness-report has no directory counterpart, and codereview-roasted is a command inside code-review.

## Usage

| You say | What happens |
|---|---|
| "Connect to the staging server" | The ssh skill guides key setup, configuration and file transfers |
| "Review this diff" | The code-review skill checks correctness, security and maintainability |
| "Deploy this app to Vercel" | The vercel skill walks through preview and production deployment |
| "Create a new skill" | The skill-creator skill guides structure and progressive disclosure |
| "Check our repo's agent readiness" | The onboarding plugin's agent-readiness-report skill scores the repository |
| "Query production errors in Datadog" | The datadog skill queries logs, metrics and traces via the API |

## Verification

Review a SKILL.md before relying on it (branch main):

```bash
curl -sL https://raw.githubusercontent.com/openhands/extensions/main/skills/ssh/SKILL.md
```

Skills live one directory per skill under skills/<name>/SKILL.md and are browsed from the OpenHands Skills page. The same catalog data ships as the @openhands/extensions npm package and the openhands-extensions Python package, so a successful import confirms the registry is intact.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ssh | Pass | Pass | Pass |
| code-review | Pass | Pass | Warn |
| docker | Warn | Pass | Warn |
| codereview-roasted | Pass | Pass | Pass |
| jupyter | Pass | Pass | Pass |
| security | Pass | Pass | Pass |
| bitbucket | Pass | Pass | Pass |
| github-pr-review | Pass | Pass | Warn |
| agent-memory | Pass | Pass | Pass |
| github-actions | Pass | Pass | Pass |
| vercel | Pass | Pass | Fail |
| skill-creator | Pass | Pass | Pass |
| flarglebargle | Pass | Pass | Pass |
| readiness-report | Pass | Pass | Warn |
| openhands-api | Pass | Pass | Pass |
| datadog | Pass | Pass | Warn |
| deno | Pass | Pass | Pass |
| discord | Pass | Pass | Pass |
| gitlab | Pass | Pass | Warn |
| frontend-design | Pass | Pass | Pass |

Of the 20 sampled skills, 52 of 60 verdict cells are Pass, 7 Warn and 1 Fail. The only Fail is vercel on Snyk. The repo carries an MIT license.

## Limitations

- Snapshot data, verified 2026-12-01: 4,863 combined installs across 89 indexed listings; 190 GitHub stars; MIT license; last pushed 2026-12-01. Counts drift over time.
- This is a registry, not an installable bundle: there is no single skill-install CLI in the README; skills are consumed through OpenHands and individual imports go through the add-skill skill.
- Index drift: readiness-report (73 installs) has no directory counterpart in the current tree (the tree ships agent-readiness-report under plugins/onboarding/skills/), and codereview-roasted is a command file under skills/code-review/commands/ rather than a standalone skill.
- The README catalog counts 85 extensions (74 skills, 11 plugins) against 89 indexed listings, so a few index names outrun the catalog.
- Security scanners sampled only 20 of 89 listings; one sampled skill (vercel) fails Snyk.
- The npm package requires Node.js 18.20.0 or newer.

## Related

- [skill-creator - Anthropic's Skill Creation Framework Setup](/hermes/skills/catalog/skill-creator-setup)
- [CaffeineLabs Extension Skills - Agent Platform Extensions Setup](/hermes/skills/catalog/caffeinelabs-extension-skills-setup)
- [Claude Code Extensions - Agents, Skills & Hooks Setup](/hermes/skills/catalog/nodnarbnitram-claude-code-extensions-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Browse skills/ in the repo to read each SKILL.md before enabling it in OpenHands.
- Use the add-skill skill to import a single skill from a GitHub URL instead of enabling the whole registry.
- Prefer the npm or Python package when you need catalog data in your own service rather than the agent workspace.
- Apps execute trusted JavaScript in the Agent Canvas browser context, so review an app's source and resolved revision before enabling it.
- Keep an eye on the drift between indexed listings and the skills/ tree when writing automation against the registry.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
