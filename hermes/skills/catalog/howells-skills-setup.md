---
title: "Howells Skills - Design and Craft Skill Suite Setup"
description: "howells/skills: 1.6K combined installs across 58 listings; design and craft skills for Tailwind UI, Blender, naming, git salvage and QA."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/howells-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "design", "tailwind", "ui"]
---

# Howells Skills - Setup Guide

**Source:** [howells/skills](https://www.skills.sh/howells/skills) via skills.sh - 1.6K combined installs across 58 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 5 stars, no LICENSE file, `main` branch, last pushed 2027-01-01, one skill per top-level folder (`<skill>/SKILL.md`), 252 files.
**Category:** UI design and craft, including Tailwind styling, Blender scenes, naming, git recovery and browser QA.
**Quality Tier:** 🟡 Yellow. 20 of 58 sampled skills, 3 scanners each: 48 Pass, 12 Warn, 0 Fail.

Howells Skills is a personal collection of small, task-scoped craft skills for Codex and other skills.sh-compatible coding agents. The suite covers the hands-on half of building and shipping software: making interfaces look good (chiaroscuro, typecase, paste-up), recovering from git messes (salvage, muster), auditing generated copy and code (deslop, mastraudit), and checking work in a real browser (fieldtest).

Each skill is narrowly scoped and cross-references its siblings, so the agent routes a task to the right one instead of doing everything at once. The README also ships a Claude Code plugin marketplace entry, and several older skills have been retired or merged into their replacements.

## Installation

Install the full list, then pick interactively or by name:

```bash
npx skills@latest add howells/skills --list
npx skills@latest add howells/skills
npx skills@latest add howells/skills --skill '*' --agent codex --global
```

Use `--copy` for independent files instead of symlinks, and restart the agent after installing. The repository is also a Claude Code plugin marketplace:

```bash
claude plugin marketplace add howells/skills
claude plugin install howells-skills@howells
```

Do not install the plugin alongside a skills.sh install of the same skills, or each skill loads twice.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| unslop | 80 | Indexed listing with no matching directory in the current repository tree. |
| chiaroscuro | 68 | Designs, builds, polishes or critiques web UI in Tailwind v4 when an interface looks generic, unfinished or off. |
| blender | 68 | Creates, inspects and improves Blender scenes, stills and animations with Python, the CLI or MCP. |
| deslop | 64 | Rewrites awkward, inflated or machine-written prose and interface copy across drafts, posts, labels and errors. |
| fieldtest | 60 | QAs a running web app in a real browser and reports evidence-backed findings. |
| componentize | 55 | Consolidates duplicated UI into shared components and splits god files or extracts packages. |
| nomen | 54 | Generates, critiques and checks names for products, packages, CLIs and apps with conflict checks. |
| mastraudit | 52 | Finds Mastra mistakes that typecheck but fail at runtime in agents, tools, workflows and storage. |
| marginalia | 51 | Adds short JSDoc where IDE hovers or generated API docs need a contract the types do not show. |
| signage | 46 | Retired: its interface-copy role was merged into deslop (noted in the README). |
| fail-fast | 44 | Indexed listing with no matching directory in the current tree (a separate failfast skill ships at 13 installs). |
| paste-up | 41 | Builds a presentation deck or mockup in Paper, or audits and repairs a Paper file. |
| muster | 41 | Says where work stands across a long session or concurrent sessions, with ownership and a handoff. |
| typecase | 40 | Replaces scattered Tailwind font utilities with named type roles and a scanner that checks their use. |
| salvage | 40 | Resolves git conflicts from a merge, rebase, cherry-pick or revert, even mid-task. |
| product-description | 39 | Indexed listing with no matching directory in the current repository tree. |

The remaining 42 indexed listings range from 1 to 38 installs.

## Why This Matters for Hermes Agents

Craft failures are what make agent-built output feel unfinished: a generic Tailwind screen, a render nobody opened, a git mess left half-resolved. These skills encode the small, repeatable judgments a senior practitioner makes, so a Hermes agent can apply them on demand instead of improvising per project.

The suite is deliberately granular, which is the point. Instead of one large design skill, the agent routes a task to chiaroscuro for visual polish, typecase for a type ramp, and paste-up for a deck, keeping each job bounded and each skill loadable without pulling in the rest.

For builders who run agents against real repositories, salvage and muster close a gap most skill collections ignore: recovering stranded work from detached HEADs and stashes, and stating where work actually stands across sessions. Those are reliability wins that pay off in long, multi-session projects.

## Usage

| You say | What happens |
|---|---|
| "Make this page look less generic" | Loads chiaroscuro and applies Tailwind v4 craft to the interface. |
| "Tidy up this rambling draft" | Loads deslop and rewrites the prose and copy. |
| "Check my app in a real browser" | Loads fieldtest and returns evidence-backed QA findings. |
| "I have a messy merge conflict" | Loads salvage and resolves it, rescuing work from detached HEADs and stashes. |
| "What should we call this product?" | Loads nomen and checks candidates across registries, GitHub and app stores. |
| "Build a Blender scene for me" | Loads blender and produces the scene, still or animation in Python. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/howells/skills/main/chiaroscuro/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/howells/skills/main/fieldtest/SKILL.md | head -8
```

After installing, check the skill folders appear in the agent's skills directory and read a SKILL.md frontmatter for the trigger wording. Skills named in the index but absent from the tree (unslop, signage, fail-fast, product-description) will not appear.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| unslop | Pass | Pass | Pass |
| chiaroscuro | Pass | Pass | Warn |
| blender | Pass | Pass | Warn |
| deslop | Pass | Pass | Warn |
| fieldtest | Pass | Pass | Warn |
| componentize | Pass | Pass | Pass |
| nomen | Pass | Pass | Warn |
| mastraudit | Pass | Pass | Warn |
| marginalia | Pass | Pass | Pass |
| signage | Pass | Pass | Warn |
| fail-fast | Pass | Pass | Pass |
| paste-up | Pass | Pass | Warn |
| muster | Pass | Pass | Warn |
| typecase | Pass | Pass | Warn |
| salvage | Pass | Pass | Warn |
| product-description | Pass | Pass | Pass |
| memento | Pass | Pass | Pass |
| gog | Pass | Pass | Warn |
| what | Pass | Pass | Pass |
| plimsoll | Pass | Pass | Pass |

The sample covers 20 of 58 indexed listings, with 48 Pass and 12 Warn and no Fail across the three scanners. All 12 Warn cells land on the Snyk scanner. The remaining 38 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2027-01-02: 1,555 combined installs across 58 indexed listings; 5 GitHub stars; no LICENSE file; last pushed 2027-01-01. Counts drift over time.
- The install index outruns the tree: unslop, signage, fail-fast and product-description carry install counts but have no matching directories in the current repository, and signage's role was merged into deslop.
- Several other listings are retired in the README (howells-lint, linear, starling, xero, handfeel, plimsoll) and now live in separate repositories or are removed.
- No LICENSE file means the suite ships without a clear reuse grant; review before adopting it into a commercial pipeline.
- Only 20 of the 58 listings carry a sampled security verdict above; the rest are unreviewed here.

## Related

- [UI Skills - Design Engineer Skill Registry Setup](/hermes/skills/catalog/ibelick-ui-skills-setup)
- [daisyUI Skills - Tailwind Component Tokens](/hermes/skills/catalog/daisyui-skills-setup)
- [Swiss Design Skill - Swiss Style Tailwind System Setup](/hermes/skills/catalog/swiss-design-skill-setup)
- [AntiSlopUI Skills - AI Slop Filter Setup](/hermes/skills/catalog/vanszs-antislopui-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; a short skill list loads faster and routes more reliably.
- Ask for the result, not the skill name: the agent picks the right skill from its description.
- Do not install the Claude Code plugin and a skills.sh install together, or each skill loads twice.
- Pair deslop with fieldtest on mixed pages so both prose and controls get reviewed and checked.
- For a long-running repo, keep salvage and muster installed even if you rarely use them; they are the recovery path.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
