---
title: "Code Humanizer - AI Code Slop Removal Setup"
description: "leonardnju/code-humanizer: 0.4K combined installs across 1 listing; an agent skill that removes AI-generated code slop while preserving behavior."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/leonardnju-code-humanizer-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "code quality", "refactoring", "code review"]
---

# Code Humanizer - Setup Guide

**Source:** [leonardnju/code-humanizer](https://www.skills.sh/leonardnju/code-humanizer) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 31, 2026 (morning sweep)
**GitHub:** 123 stars, MIT license, main branch, last pushed 2026-07-26, a single SKILL.md at the repo root with English and Chinese READMEs, 6 files.
**Category:** Code quality and anti-slop refactoring
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

leonardnju/code-humanizer is a single agent skill that removes the structural tells of AI-generated code: duplicated helpers, try-import fallbacks, broad excepts and speculative abstractions. It is the coding counterpart to the blader/humanizer prose tool, cataloging 16 numbered patterns across 5 tiers, each with detection signals and before-and-after examples.

The skill is test-gated and behavior-preserving. It scans and reports by default, then edits only on approval, one pattern class per commit, using the test suite as the oracle for meaning-preserving changes. It ships as one SKILL.md with no build step and no dependencies.

## Installation

One command picks the agent harness for you (Claude Code, Codex, Cursor, Cline, Gemini, Copilot and more):

```bash
npx skills add LeonardNJU/code-humanizer
```

Or install by hand, since the skill is a single SKILL.md:

```bash
git clone https://github.com/LeonardNJU/code-humanizer ~/.claude/skills/code-humanizer
```

The skills.sh source is leonardnju/code-humanizer (lowercase); the GitHub README install command uses the LeonardNJU casing. Any harness that reads SKILL.md agent skills works the same way.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| code-humanizer | 372 | Scan a repo for 16 AI-code-slop patterns across 5 tiers, then fix them behavior-preservingly on approval, one pattern class per commit. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The skill attacks a failure mode that matters to anyone who lets an agent write code: agents optimize for passing tests rather than a healthy codebase, and they rewrite what already exists. Repo-context duplication detection is the highest-value tier, because pasted helpers drift silently and this skill catches that drift before it bites.

The three iron rules are the real payload: behavior preservation is absolute, no tests means no edits, and one pattern class per commit. That discipline is what separates a linter from a refactor an operator can merge without review anxiety.

A single-file skill with no dependencies is easy to adopt across any harness that reads SKILL.md, and the false-positive guard, severity 1 is exempt by design, keeps a cleanup from turning into churn.

## Usage

| You say | What happens |
|---|---|
| "Scan this PR for slop" | Loads code-humanizer, scans the diff and writes a findings table with severity and proposed fixes. |
| "Deslop this file, you have approval" | Runs fix mode one pattern class per commit, with the test suite green after each step. |
| "Humanize this vibe-coded repo, report first" | Scans the repo and reports findings before any edit. |
| "Guard new changes under src/" | Applies guard mode, auditing only the resulting diff for slop before it lands. |
| "Keep experiments/ exploratory" | Applies exemptions so deliberate temporary duplication stays untouched. |

## Verification

Confirm the skill file exists on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/leonardnju/code-humanizer/main/SKILL.md | head -12
```

After installing, read the SKILL.md directly to review the 16 patterns and the three iron rules before the first fix run.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| code-humanizer | Pass | Pass | Fail |

The sample covers the single indexed listing, with 2 Pass and 1 Fail across the three scanners. The Fail cell is Snyk; Gen Agent Trust Hub and Socket both Pass.

## Limitations

- Snapshot data, verified 2026-12-31: 372 combined installs across 1 indexed listing; 123 GitHub stars; MIT; last pushed 2026-07-26. Counts drift over time.
- The examples are Python, and the pattern signals mention Python idioms; the patterns and workflow are language-agnostic but may need porting.
- Tier 5 test-slop patterns are report-only by default and do not auto-fix.
- Fix mode is approval-gated, and behavior preservation is absolute, including error types and timing; latent bugs are reported, not silently improved.
- The skill removes structural debt, not formatting opinions; a linter still owns style.

## Related

- [Codebase - Agent Skill Suite for Code Quality Setup](/hermes/skills/catalog/organizzolini-codebase-setup)
- [Qodo Skills - Code Review and Standards Suite](/hermes/skills/catalog/qodo-skills-setup)
- [AntiSlopUI Skills - AI Slop Filter Setup](/hermes/skills/catalog/vanszs-antislopui-setup)
- [Souliane Skills - Python, Django and Codebase Review Setup](/hermes/skills/catalog/souliane-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Default to scan-and-report first; read the findings table with pattern number, severity 0-4, evidence and proposed fix before approving any edit.
- Fix one pattern class per commit and run the test suite after each step.
- Use guard mode to audit only the resulting diff after an implementation, so new slop never lands.
- Treat severity 1 as exempt by design; documented fallbacks and defensive code at trust boundaries are meant to stay.
- No tests means no edits: on a repo without a test suite the skill reports only.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
