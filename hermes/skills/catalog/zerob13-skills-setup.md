---
title: "Zerob13 Skills - Personal Agent Skill Collection Setup"
description: "zerob13/skills: 0.2K combined installs across 3 listings; a personal collection of test, taste and Electron/Vue renderer skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/zerob13-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "testing", "electron", "vue"]
---

# Zerob13 Skills - Setup Guide

**Source:** [zerob13/skills](https://www.skills.sh/zerob13/skills) via skills.sh - 0.2K combined installs across 3 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 7 stars, MIT license, `master` branch, last pushed 2026-07-15, 3 skills at `skills/<name>/SKILL.md` (24 files).
**Category:** Personal skill collection / testing and frontend
**Quality Tier:** 🟢 Green. 3 of 3 sampled skills, 3 scanners each: 9 Pass, 0 Warn, 0 Fail.

Zerob13 Skills is a personal collection the author frames honestly: a toy box of experiments, workflow helpers and ideas, not a curated toolkit. The README says to use anything here at your own discretion and that quality and maintenance vary a lot from one skill to the next. The three indexed listings are `test-doctor`, `ai-slop-taste` and `electron-vue-renderer-engineer`.

The install counts are lopsided: `test-doctor` carries 190 of the 193 combined installs, while `ai-slop-taste` and `electron-vue-renderer-engineer` sit at 2 and 1. The README's own Skills table only documents `ai-slop-taste`; the other two live in the tree with their own SKILL.md files and references.

## Installation

The README carries no `npx skills` line and no install section; the skills.sh listing command is:

```bash
npx skills add zerob13/skills
```

Each skill sits in a `skills/<name>/` directory with a SKILL.md, so they can also be copied into an agent skills directory by hand. The README adds no further setup steps.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| test-doctor | 190 | Audit and improve a project's automated tests as regression protection. |
| ai-slop-taste | 2 | Audit, remove or intentionally generate AI-slop taste across UI, TUI, agent runtime and code. |
| electron-vue-renderer-engineer | 1 | Electron renderer development touching Vue, TypeScript, Pinia, IPC and renderer performance. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

`test-doctor` is the skill worth a look: it maps tests to user-visible capabilities, finds implementation-coupled, over-mocked, dead, duplicate and fragile tests, and designs a migration plan while preserving meaningful coverage across unit, integration, contract, component and E2E suites. That is a real test-maintenance workflow, not a toy.

`electron-vue-renderer-engineer` is the opposite in popularity but not in depth: it enforces context-first frontend engineering for Electron renderer work, with references for IPC and preload, DOM layering, state reactivity with Pinia, and renderer performance. The single install understates how much is in that directory.

`ai-slop-taste` is a small taste-audit skill that fits the collection's experimental spirit: audit, remove or deliberately generate AI-slop taste across UI and code. For builders, it is a compact example of a "taste" skill for judging agent output.

## Usage

| You say | What happens |
|---|---|
| "Audit our test suite for dead and over-mocked tests" | `test-doctor` maps tests to capabilities and flags low-value or implementation-coupled tests. |
| "Design a test migration plan" | `test-doctor` plans the migration while preserving meaningful coverage. |
| "This UI reads as AI slop" | `ai-slop-taste` audits the taste level across UI and agent runtime. |
| "Fix the IPC flow in this Electron renderer" | `electron-vue-renderer-engineer` applies context-first frontend engineering. |
| "Improve renderer performance" | `electron-vue-renderer-engineer` consults its renderer-performance reference. |

## Verification

Confirm a skill file exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/zerob13/skills/master/skills/test-doctor/SKILL.md | head -12
```

The repository uses `master` as its default branch, not `main`, so keep `master` in any raw URL.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| test-doctor | Pass | Pass | Pass |
| ai-slop-taste | Pass | Pass | Pass |
| electron-vue-renderer-engineer | Pass | Pass | Pass |

The sample covers 3 of 3 indexed listings, and every scanner returns Pass on every skill. The clean verdicts are for small, mostly prose skills with no dependency surface to speak of.

## Limitations

- Snapshot data, verified 2026-12-21: 193 combined installs across 3 indexed listings; 7 GitHub stars; MIT license; last pushed 2026-07-15. Counts drift over time.
- This is a personal collection the author describes as a toy box, not a maintained toolkit; use at your own discretion.
- The repository's default branch is `master`, not `main`; keep `master` in raw URLs and checkout commands.
- The README's Skills table only documents `ai-slop-taste`; `test-doctor` and `electron-vue-renderer-engineer` are documented only in their own SKILL.md files.
- The two low-install skills have not been updated since mid-2026 and are effectively single-user experiments.

## Related

- [Replica Skill - App Cloning Suite Setup](/hermes/skills/catalog/jakeschincariol-replica-skill-setup)
- [Mobile Taste Skills - Anti-Slop React Native Design](/hermes/skills/catalog/mobile-taste-skill-setup)
- [React Doctor - React Codebase Diagnostics Setup](/hermes/skills/catalog/react-doctor-setup)
- [NestJS Best Practices - 40-Rule Agent Skill Setup Guide](/hermes/skills/catalog/agent-nestjs-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Grab `test-doctor` alone if you only want the test-maintenance workflow; it is 190 of the 193 installs.
- Keep `master` in any raw GitHub URL, since the repo's default branch is not `main`.
- Treat the README's "use at your own discretion" literally; the two low-install skills are experiments, not supported products.
- For `electron-vue-renderer-engineer`, read its `references/` files (IPC and preload, DOM layering, Pinia reactivity) before applying changes.
- If you only need taste judgment, `ai-slop-taste` is self-contained and needs no setup beyond the skill file.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
