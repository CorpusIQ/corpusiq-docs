---
title: "Replica Skill - App Cloning Suite Setup"
description: "jakeschincariol/replica-skill: 22.6K combined installs. Eleven Claude skills that reverse-engineer, rebuild, test and rebrand any app."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jakeschincariol-replica-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-01"
tags: ["hermes skill", "agent skill", "skill setup", "app cloning", "reverse engineering", "clean-room rebuild"]
---

# Replica Skill - Setup Guide

**Source:** [jakeschincariol/replica-skill](https://www.skills.sh/jakeschincariol/replica-skill) via skills.sh - 22.6K combined installs across 11 indexed listings; first seen 2026-12-01 (Dec 1 morning sweep)

**GitHub:** [jakeschincariol/replica-skill](https://github.com/jakeschincariol/replica-skill), 11,091 stars, MIT license, branch main, last pushed 2026-10-03, not archived. Eleven skills live in replica-<name>/SKILL.md directories at the repo root, with a .claude-plugin/ folder for the plugin install and a tests/ folder for the Python tool suite.

**Category:** App Cloning - clean-room reverse engineering, rebuild, test and rebrand workflow

**Quality Tier:** 🟡 Yellow. 11 of 11 skills sampled: 31 Pass, 2 Warn, 0 Fail verdicts across the three scanners.

jakeschincariol/replica-skill publishes eleven Claude skills that clone any app end to end. replica-recon reverse-engineers the target into a recon map; replica-architect, replica-design, replica-build and replica-backend plan and construct the clone; replica-test and replica-diff verify it; and replica-entrepreneur, replica-brand, replica-launch and replica-deploy turn it into something the user can sell. The suite is free, MIT licensed, with no signup and no API key.

The skills run in order, each reading what the previous one wrote into a replica/ folder in your project. It rebuilds functionality and UX patterns clean-room style and never copies the original's code, assets, logo or copy. Six standard-library Python tools do the mechanical checks with nothing to pip install; the tools need Python 3.8 or newer.

## Installation

Paste this into Claude to install the skill:

```
https://github.com/Jakeschincariol/replica-skill

install skill
```

Or install as a Claude Code plugin:

```
/plugin marketplace add Jakeschincariol/replica-skill
/plugin install replica-skill@replica-skill
```

Claude Code namespaces plugin skills, so they show up as /replica-skill:replica-recon and so on. Copy the folders instead for plain /replica-recon:

```bash
git clone https://github.com/Jakeschincariol/replica-skill.git
cp -r replica-skill/replica-* ~/.claude/skills/
```

Project-local instead of global: copy the same folders into your repo's .claude/skills/. No Claude Code at all? Paste any single SKILL.md at the top of a chat and it runs as a mode, though you lose the Python tools.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| replica-recon | 2,152 | Reverse-engineers any app into a recon map: screens, flows, components, data model and feature matrix |
| replica-entrepreneur | 2,067 | Reads public user reviews and ranks what users hate into a fix plan and positioning angle |
| replica-design | 2,064 | Rebuilds the design system as tokens: colour, type, spacing, components, with a WCAG contrast check |
| replica-diff | 2,063 | Scores clone parity against the original plus a layout diff that ignores colour |
| replica-test | 2,056 | Clicks through every flow and tests for bugs, with Playwright e2e tests and fixed-format bug reports |
| replica-build | 2,048 | Rebuilds the app screen by screen from the recon map, ticking off the feature matrix |
| replica-architect | 2,047 | Plans the stack, database schema and API for the clone |
| replica-brand | 2,040 | Names and rebrands the clone, with a sweep tool for anything of the original left in the code |
| replica-deploy | 2,032 | Ships the clone live on your own domain after a preflight gate |
| replica-launch | 2,027 | Writes the landing page, pricing and App Store and Google Play listing |
| replica-backend | 2,024 | Builds auth, database, payments with Stripe and integrations |

All 11 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

The Replica suite is a worked example of turning a whole build pipeline into a chain of skills that pass artifacts to each other through a shared folder. Each skill has a narrow job and a stated trigger, so an agent can run any one in isolation or the full recon-to-deploy chain. The parity and diff tools give a numeric score rather than a vibe, which is exactly the kind of verifiable signal a Hermes agent builder wants before claiming a clone is done. The sweep and listing tools encode compliance checks (nothing of the original left, store copycat rules) as deterministic scripts an agent can run instead of trusting its own judgment. For a Hermes agent it is a reference for clean-room reconstruction discipline: rebuild the function, never the content, and prove it with tooling rather than prose.

## Usage

| You say | What happens |
|---|---|
| "Clone this app" with a URL | replica-recon reverse-engineers screens, flows, components and data model into a recon map |
| "Plan the stack" | replica-architect picks boring managed tech, writes the schema and orders the build as a vertical slice |
| "Build the clone" | replica-build rebuilds screen by screen, ticking off the feature matrix |
| "Test my clone" | replica-test clicks through every flow and logs bugs with severity, steps and evidence |
| "How close is my clone" | replica-diff scores feature parity and diffs screenshots, ignoring colour |
| "What do people hate about X" | replica-entrepreneur reads public reviews and ranks complaints into a fix plan |
| "Ship it" | replica-deploy runs the preflight gate and deploys on your own domain |

## Verification

After the folder-copy install, confirm the eleven skill directories landed:

```bash
ls ~/.claude/skills/ | grep replica-
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/jakeschincariol/replica-skill/main/replica-recon/SKILL.md
```

Installed as a plugin, the skills are namespaced as /replica-skill:replica-recon and so on. The six tool scripts (imgdiff.py, parity.py, reviews.py, contrast.py, sweep.py, listing.py) sit next to their SKILL.md files.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| replica-recon | Pass | Pass | Warn |
| replica-entrepreneur | Pass | Pass | Warn |
| replica-design | Pass | Pass | Pass |
| replica-diff | Pass | Pass | Pass |
| replica-test | Pass | Pass | Pass |
| replica-build | Pass | Pass | Pass |
| replica-architect | Pass | Pass | Pass |
| replica-brand | Pass | Pass | Pass |
| replica-deploy | Pass | Pass | Pass |
| replica-launch | Pass | Pass | Pass |
| replica-backend | Pass | Pass | Pass |

All 11 skills were sampled: 31 Pass, 2 Warn and 0 Fail verdicts. The two Warn verdicts are Snyk on replica-recon and replica-entrepreneur.

## Limitations

- Snapshot data, verified 2026-12-01: 22,620 combined installs across 11 indexed listings; 11,091 GitHub stars; MIT license; last pushed 2026-10-03. Counts drift over time.
- "Clone any app" means features and flow, not content: the skills rebuild functionality clean-room but you must rebrand before launch and clear legal rights yourself; the suite is not legal advice.
- The tools need Python 3.8 or newer; they are standard-library only with no pip installs documented.
- Installed as a plugin, skills are namespaced as /replica-skill:<name>; copy the folders to get plain /replica-recon commands.
- Install counts are skills.sh metrics and may not reflect actual repository usage.

## Related

- [Emil Kowalski Skills - Design Engineering Suite Setup](/hermes/skills/catalog/emilkowalski-skills-setup)
- [UI Skills - Design Engineer Skill Registry Setup](/hermes/skills/catalog/ibelick-ui-skills-setup)
- [Meticulous Agent Skills - Visual Regression Testing Setup](/hermes/skills/catalog/meticulous-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the chain in order and keep everything in the replica/ folder; each skill reads the previous one's output.
- Run /replica-entrepreneur on an app you are only thinking about cloning to decide if it is worth it before building.
- Prefer the plugin or folder-copy install; pasting a single SKILL.md works but drops the Python tools.
- The six Python tools need only Python 3.8+; run the test suite with python3 -m unittest discover -s tests -v.
- Read the fine print before selling: always rebrand before launch, and the suite is not legal advice.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
