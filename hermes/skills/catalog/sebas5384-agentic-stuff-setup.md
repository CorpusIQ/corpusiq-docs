---
title: "Agentic Stuff - Convex DDD Architecture Skill Setup"
description: "sebas5384/agentic-stuff: 0.3K combined installs across 1 listing; a Convex Domain-Driven Design architecture skill with adapters and repositories."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sebas5384-agentic-stuff-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "convex", "domain-driven design", "backend architecture"]
---

# Agentic Stuff - Setup Guide

**Source:** [sebas5384/agentic-stuff](https://www.skills.sh/sebas5384/agentic-stuff) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-06-11, one skill under `skills/` with reference documents, 14 files.
**Category:** Backend architecture (Convex with Domain-Driven Design boundaries, repositories, adapters and migration-safe workflows)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

agentic-stuff is a small repository of reusable AI agent skills from sebas5384. It currently ships a single skill, convex-ddd-architecture, for structuring and refactoring Convex codebases with Domain-Driven Design boundaries, repository abstractions, adapters for external APIs and transaction-safe workflows, plus naming guidance drawn from ubiquitous language and bounded contexts.

## Installation

`npx skills add sebas5384/agentic-stuff` is the skills.sh listing command; the README carries no install command of its own. The repository documents one skill, convex-ddd-architecture, under `skills/`, with supporting documents in its `references/` directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| convex-ddd-architecture | 291 | Structure or refactor Convex codebases with Domain-Driven Design boundaries, repository abstractions, adapters and transaction-safe workflows. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Convex's functions and schema make it easy to write code that mixes concerns, and an agent that adds features without boundaries will turn a clean backend into a tangle. This skill encodes the discipline instead: domain models, repository abstractions and adapters so external APIs stay behind an interface, and transaction-safe workflows so writes stay consistent.

The naming guidance matters as much as the structure. Ubiquitous language and bounded contexts keep identifiers aligned with the domain, and short locals inside a clear parent scope keep the code readable. For a Hermes agent doing Convex work, loading this skill turns vague instructions like "add a payment flow" into a structured refactor with explicit boundaries.

## Usage

| You say | What happens |
|---|---|
| "Structure my Convex codebase with DDD" | The skill lays out domain boundaries, repositories and adapters around the existing functions. |
| "Refactor this module into bounded contexts" | The skill separates domain models and routes external calls through adapters. |
| "Add a repository layer for my data access" | The skill introduces repository abstractions consistent with the existing domain models. |
| "Make my writes transaction-safe" | The skill applies transaction-safe workflow patterns to the mutation paths. |
| "Fix my naming to match the domain" | The skill aligns identifiers with ubiquitous language and bounded contexts. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/sebas5384/agentic-stuff/main/skills/convex-ddd-architecture/SKILL.md | head -8
```

After installing, read the SKILL.md frontmatter and its references for the full architecture guidance.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| convex-ddd-architecture | Pass | Pass | Pass |

The sample covers the single indexed listing, with 3 Pass, 0 Warn and 0 Fail across the three scanners. The one sampled skill passed all three scanners.

## Limitations

- Snapshot data, verified 2026-12-30: 291 combined installs across 1 indexed listing; 0 GitHub stars; MIT; last pushed 2026-06-11. Counts drift over time.
- The repository has zero GitHub stars at snapshot time, so treat it as community code pending your own review.
- The README is minimal and carries no install command; only the SKILL.md description documents behavior.
- A single skill covers a single stack, so its value is confined to Convex projects.

## Related

- [Full Stack DDD Skills - Domain-Driven Design Suite Setup](/hermes/skills/catalog/full-stack-skills-ddd-skills-setup)
- [Robust Skills - Architecture and Platform Suite](/hermes/skills/catalog/robust-skills-setup)
- [Software Design Skills - DDD, GoF and TDD Setup](/hermes/skills/catalog/yonatankarp-software-design-skills-setup)
- [ADR Skill - Architecture Decision Records Setup](/hermes/skills/catalog/skillrecordings-adr-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load the skill before adding any feature to a Convex codebase so boundaries land first, not after the tangle.
- Read the references (naming, adapters, repositories, value objects) rather than relying on the short SKILL.md alone.
- Treat the naming rules as part of the review, since consistent domain language prevents drift over time.
- Prefer the skill's transaction-safe workflow patterns for any mutation that touches more than one table.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
