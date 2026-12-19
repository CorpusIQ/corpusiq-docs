---
title: "Aksuharun Skills - Setup Guide"
description: "aksuharun/skills: 0.4K combined installs across 7 listings; icons, git, README, UI and prompt-management agent skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aksuharun-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "lucide icons", "vue", "prompt management", "git"]
---

# Aksuharun Skills - Setup Guide

**Source:** [aksuharun/skills](https://www.skills.sh/aksuharun/skills) via skills.sh - 0.4K combined installs across 7 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 2 stars, MIT license, `main` branch, last pushed 2026-06-19; one skill per `<name>/SKILL.md` directory with bundled references across 49 files (8 skill directories in the tree, 7 indexed).
**Category:** Frontend / developer utility skills
**Quality Tier:** 🟢 Green. 7 of 7 sampled skills, 3 scanners each: 21 Pass, 0 Warn, 0 Fail.

Aksuharun Skills is a collection of reusable, self-contained agent skills in the declarative SKILL.md format. The seven indexed skills span Lucide icon usage, Git best practices, README generation, the Reka UI Vue component library, the Raison prompt-management SDK, BRAID bounded-reasoning prompting and the memgoose in-memory MongoDB-style database.

Every skill bundles its own references directory where relevant, so the heavier ones (Lucide, Reka UI, memgoose) ship framework-specific guides rather than a single flat instruction file. The repo installs through the skills CLI with a single command and works across Cursor, Claude Code, Roo Code, OpenClaw, Antigravity and other SKILL.md-capable agents.

## Installation

The repository README documents the skills CLI install:

```bash
npx skills add aksuharun/skills
```

This makes every skill in the repository available to the agent automatically. Each skill directory contains a SKILL.md file with instructions plus bundled references, scripts and assets where needed.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| lucide-icons | 362 | Use Lucide's 1000+ tree-shakeable SVG icons across React, Vue, Svelte, Solid, Angular and more. |
| git-best-practices | 20 | Commit messages, branch workflow, merging, rebasing and clean linear history. |
| readme-creator | 16 | Create high-quality, standardized README.md files for open-source projects. |
| reka-ui | 15 | Build accessible Vue.js interfaces with Reka UI (Radix Vue). |
| raison-sdk | 12 | Use the Raison JavaScript/TypeScript prompt-management SDK to render templates and query prompt data. |
| braid-prompting | 4 | Create BRAID bounded-reasoning prompts and Mermaid reasoning graphs. |
| memgoose | 3 | Use memgoose for Mongoose-like in-memory databases and backend test mocking. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

Most of this suite's value is the Lucide skill, which dominates the install count and encodes the correct import and usage patterns for a 1000+ icon library across nine frameworks, an area where a general model frequently hallucinates icon names. Reka UI does the same for accessible Vue components, shipping a component reference split across two files so the agent does not have to guess prop names.

The remaining skills are smaller but useful defaults: git-best-practices enforces a clean commit and branch workflow, readme-creator standardizes project documentation, raison-sdk teaches a specific prompt-management SDK, braid-prompting formalizes a bounded-reasoning prompting technique, and memgoose lets an agent swap Mongoose for an in-memory database in backend tests.

The suite is a clean, green-verdict example of the SKILL.md ecosystem: every sampled listing passes all three scanners, and the repo follows the one-directory-per-skill convention that makes each skill individually installable and reviewable.

## Usage

| You say | What happens |
|---|---|
| "Add a Lucide icon to my React component" | Uses lucide-icons to pick the correct import and component name. |
| "Write a good commit message for this change" | Uses git-best-practices for message format and branch workflow. |
| "Create a README for my project" | Uses readme-creator to produce a standardized README.md. |
| "Build an accessible accordion in my Vue app" | Uses reka-ui for the correct Reka UI component and props. |
| "Set up Raison SDK in my Express app" | Uses raison-sdk to render prompt templates and query prompt data. |
| "Replace mongoose with memgoose in my tests" | Uses memgoose for schema, query and aggregation patterns. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/aksuharun/skills/main/lucide-icons/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/aksuharun/skills/main/reka-ui/SKILL.md | head -12
```

Both return 200. After installing, the agent discovers skills automatically when a request matches a skill's trigger; confirm the directory listing shows the expected SKILL.md files under your agent's skills directory.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| lucide-icons | Pass | Pass | Pass |
| git-best-practices | Pass | Pass | Pass |
| readme-creator | Pass | Pass | Pass |
| reka-ui | Pass | Pass | Pass |
| raison-sdk | Pass | Pass | Pass |
| braid-prompting | Pass | Pass | Pass |
| memgoose | Pass | Pass | Pass |

The sample covers 7 of 7 indexed listings, and all seven pass every scanner with no Warn or Fail flags. This is one of the cleanest packs in the catalog on security verdicts, though the skills are mostly documentation and reference content, so the surface area is low.

## Limitations

- Snapshot data, verified 2026-12-18: 432 combined installs across 7 indexed listings; 2 GitHub stars; MIT license; last pushed 2026-06-19. Counts drift over time.
- The tree carries an eighth skill directory, milkdown, which is documented in the README but not present in the indexed listings, so its install count is unrecorded.
- Install counts are concentrated in lucide-icons (362 of 432); the other six listings are low-single-digit to low-double-digit installs.
- The repo is low-activity (2 stars, last pushed 2026-06-19), so treat the skills as a snapshot rather than an actively maintained suite.
- The skills are reference and instruction content; they do not bundle executable code beyond the SKILL.md and Markdown references.

## Related

- [skill-creator - Anthropic's Skill Creation Framework](/hermes/skills/catalog/skill-creator-setup)
- [NestJS Best Practices - 40-Rule Agent Skill Setup Guide](/hermes/skills/catalog/agent-nestjs-skills-setup)
- [Allen Eubank Claude Code - Best-Practices Skills Setup](/hermes/skills/catalog/alleneubank-claude-code-setup)
- [Angular Best Practices - Agent Rules and Library Skills](/hermes/skills/catalog/angular-best-practices-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer the Lucide skill's framework-specific reference for your stack (React, Vue, Svelte, Angular and others) rather than the generic section.
- Use git-best-practices to keep a clean linear history; its references cover branch naming, commit messages and workflow separately.
- For accessible Vue UI, reka-ui's two reference files split components A-L and M-Z, so search the right half before concluding a component is missing.
- In backend tests, swap mongoose for memgoose and pick a storage backend (memory, file, SQLite, WiredTiger) that matches the test's needs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
