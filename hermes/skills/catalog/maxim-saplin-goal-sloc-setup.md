---
title: "Goal SLOC - Codebase De-Bloating Skill Setup"
description: "maxim-saplin/goal-sloc: 0.1K combined installs across 1 listing; SLOC-driven codebase de-bloating that stops agents gaming the line count."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/maxim-saplin-goal-sloc-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "code quality", "refactoring", "sloc"]
---

# Goal SLOC - Setup Guide

**Source:** [maxim-saplin/goal-sloc](https://www.skills.sh/maxim-saplin/goal-sloc) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Dec 31, 2026 (morning sweep)
**GitHub:** 22 stars, MIT license, `main` branch, last pushed 2026-06-01, one skill under `skills/goal-sloc/SKILL.md` with a preflight checklist and references, 7 files.
**Category:** Codebase simplification (SLOC-driven de-bloating)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

maxim-saplin/goal-sloc is a single skill that makes lines of code (SLOC) a north-star metric for genuinely simplifying an AI-generated codebase, while preventing the agent from gaming the number. The README is honest about the core risk: left alone, an agent trims comments, packs lines and reformats, and calls it progress without improving the system.

The skill bundles a preflight checklist (baseline and safety nets before deleting anything), an honest reduction order, strict anti-gaming rules with a self-audit, and well-defined stop conditions so the process escalates rather than spins. It is language-agnostic, with a Flutter reference and a no-tooling fallback, and was tested with Claude Code's /goal mode.

## Installation

From your project root (add `-g` for a global install):

```bash
npx skills add maxim-saplin/goal-sloc
```

Manual alternative: copy everything under `skills/goal-sloc/` (the SKILL.md plus references/) into your agent's skills folder, for example `.agents/skills/goal-sloc` (many harnesses) or `.claude/skills/goal-sloc` (Claude Code).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| goal-sloc | 132 | Use lines-of-code as a north-star metric to genuinely simplify an engineering solution without gaming the number. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Line-count targets are a powerful forcing function, but they are easy to game: an agent can drop the number by trimming comments or reformatting while the system stays just as complex. This skill encodes two rules (ingenuity: find real structural wins, and honesty: never improve the proxy at the system's expense) and forces a self-audit that classifies each cut as structural or cheap.

The practical value for a Hermes agent is a repeatable, evidence-backed reduction loop: establish a baseline, delete in an order that respects risk, verify after each change, and stop honestly when only feature cuts are left. The README's worked example cut a 19,772-line Flutter app to 13,509 lines (a 31.7% reduction) with features preserved and tests green, which shows the method is attainable, not just aspirational.

The biggest stated risk is no feedback loop: the agent must be able to run tests and exercise the app, because unit tests prove contracts, not that it works. Treat the skill as a joint effort with human judgment rather than a sit-back-and-watch pass.

## Usage

| You say | What happens |
|---|---|
| "Reduce bloat in this repo, keep features and tests green" | Loads goal-sloc, runs preflight, then applies the reduction order with verification after each change. |
| "Get SLOC under 15k by simplifying, no gaming the metric" | Loads goal-sloc and cuts toward the target, escalating honestly when only feature cuts remain. |
| "Delete dead code and duplication in this codebase" | Loads goal-sloc and removes dead code and redundant layers through clean-room rewrites against tests. |
| "Audit my cuts for cheap wins" | Loads goal-sloc and runs the self-audit that classifies cuts as structural or cheap. |
| "Simplify this Flutter app" | Loads goal-sloc and applies the Flutter/Dart levers from the included reference. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/maxim-saplin/goal-sloc/main/skills/goal-sloc/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| goal-sloc | Pass | Pass | Pass |

The single sampled listing carries Pass across all three scanners, with 3 Pass, 0 Warn and 0 Fail. Re-check the skills.sh page before production use.

## Limitations

- Snapshot data, verified 2026-12-31: 132 combined installs across 1 indexed listing; 22 GitHub stars; MIT; last pushed 2026-06-01. Counts drift over time.
- It is a single skill, not a suite, and its value depends on the agent being able to run tests and exercise the app during the loop.
- The README frames the work as a joint effort needing human judgment to call out bad engineering practice and non-decisive agent actions.
- The worked example is one Flutter app with a dirty worktree; cross-language and cross-project results are not benchmarked.

## Related

- [Codebase - Agent Skill Suite for Code Quality Setup](/hermes/skills/catalog/organizzolini-codebase-setup)
- [Qodo Skills - Code Review and Standards Suite](/hermes/skills/catalog/qodo-skills-setup)
- [GitNexus - Code Intelligence Engine Skills Setup](/hermes/skills/catalog/abhigyanpatwari-gitnexus-setup)
- [shadcn Improve - Codebase Audit to Plan Setup](/hermes/skills/catalog/shadcn-improve-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always run preflight first to capture the baseline and a safety net before deleting anything.
- Prefer structural cuts (dead code, redundant layers, clean-room rewrites against tests) over trimming comments or reformatting.
- Keep a feedback loop running so each cut is verified; unit tests prove contracts, not that the app works.
- Use the self-audit to surface when cheap wins dominate and escalate instead of spinning.
- Add `-g` to `npx skills add` for a global install, or copy the folder manually into `.agents/skills/` or `.claude/skills/`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
