---
title: "Izidorome Skills - TypeScript Type-Fest Utility Types Setup"
description: "izidorome/skills: 0.2K combined installs; the type-fest TypeScript utility types library, packaged as an agent skill for strict type operations."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/izidorome-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "typescript", "utility types", "type-fest"]
---

# Izidorome Skills - Setup Guide

**Source:** [izidorome/skills](https://www.skills.sh/izidorome/skills) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-02-02, one skill at `skills/type-fest/SKILL.md`, 2 files.
**Category:** TypeScript type safety (utility types for strict type operations)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

izidorome/skills is a one-skill collection that packages the type-fest TypeScript utility types library as an agent skill. It provides 180+ compile-time transformations for strict type operations, deep object manipulation, case conversions and JSON-safe typing, with zero runtime overhead.

The repository is minimal: a README (empty in the current tree) and a single `skills/type-fest/SKILL.md`. The SKILL.md teaches an agent when to reach for type-fest instead of built-in TypeScript utilities.

## Installation

```bash
npx skills add izidorome/skills
```

This is the skills.sh listing command; the repository's README is empty and carries no install instructions of its own.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| type-fest | 153 | TypeScript utility types with 180+ compile-time transformations for strict type operations, deep object manipulation, case conversions and JSON-safe typing. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Type-level mistakes in TypeScript are the ones that surface late: a shape that drifts from the API, a key that becomes optional, a deep merge that loses readonly. type-fest gives a Hermes agent a single, well-known vocabulary of 180+ compile-time utility types, so it can express strict type operations instead of hand-rolling them.

The skill is zero-runtime-overhead: everything is erased at compile time, so it adds safety without changing the bundle. Its trigger is when built-in utilities fall short, which is exactly the point where an agent tends to reach for `any` or an unsafe cast.

## Usage

| You say | What happens |
|---|---|
| "Make this type readonly everywhere" | Applies a type-fest readonly utility across the object instead of manual mapping. |
| "Turn this union into a record" | Applies a compile-time key transformation utility. |
| "Type this JSON safely" | Uses JSON-safe typing utilities so the shape survives serialization. |
| "Do a deep partial on this config type" | Applies a deep object-manipulation utility for nested optionality. |
| "Convert these case-sensitive keys" | Applies case-conversion utilities at the type level. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/izidorome/skills/main/skills/type-fest/SKILL.md | head -8
```

After installing, confirm the skill landed in the agent's skills directory and read its frontmatter description.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| type-fest | Pass | Pass | Pass |

The single sampled skill carries 3 Pass across the three scanners.

## Limitations

- Snapshot data, verified 2026-12-29: 153 combined installs across 1 indexed listing; 0 GitHub stars; no LICENSE file; last pushed 2026-02-02. Counts drift over time.
- The repository carries no LICENSE file, so redistribution and reuse rights are unclear; treat as community code.
- The README is empty, so all documentation lives in the SKILL.md and there is no published install command.
- One indexed listing only, with 0 GitHub stars and a 2026-02-02 last push; it has seen little recent activity.

## Related

- [Effect-TS Skills - Effect v4 Patterns and Scaffolds Setup](/hermes/skills/catalog/joelhooks-effectts-skills-setup)
- [Rhys Sullivan Skills - TypeScript Quality and UX Setup](/hermes/skills/catalog/rhyssullivan-skills-setup)
- [TypeScript Style Guide Skills - Setup Guide](/hermes/skills/catalog/mkosir-typescript-style-guide-setup)
- [Agent Skills Standard - Coding Standards Suite Setup](/hermes/skills/catalog/hoangnguyen0403-agent-skills-standard-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Reach for type-fest only when built-in TypeScript utilities fall short; the SKILL.md states that as its trigger.
- Pair the skill's type knowledge with the type-fest npm package if you run the code; the skill describes the types, the package ships them.
- For config systems and state management, prefer the JSON-safe utilities to avoid serialization surprises.
- Treat the no-LICENSE status as unresolved and avoid redistributing the repository itself.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
