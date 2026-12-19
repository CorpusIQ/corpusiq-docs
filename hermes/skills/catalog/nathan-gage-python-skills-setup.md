---
title: "Nathan Gage Python Skills - Engineering Rules Setup"
description: "nathan-gage/python-skills: 1.0K combined installs across 3 listings; Python engineering, asyncio and pytest rules for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nathan-gage-python-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "python", "pytest", "asyncio", "code review"]
---

# Nathan Gage Python Skills - Setup Guide

**Source:** [nathan-gage/python-skills](https://www.skills.sh/nathan-gage/python-skills) via skills.sh - 1.0K combined installs across 3 indexed listings; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 4 stars, no LICENSE file, `main` branch, last pushed 2026-08-20, three skills under `skills/` each with a `rules/` directory of individual rule files plus generated AGENTS.md and test-cases.json (150 files).
**Category:** Python engineering and code review
**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 9 Pass, 0 Warn, 0 Fail.

Python Skills by nathan-gage packages PR-review-derived Python guidance into three self-contained skills: python-best-practices (75 rules across 8 categories), python-async-best-practices (5 event-loop rules), and python-pytest (15 test rules across 5 categories). Each skill ships individual rule files under `rules/`, with a build, validate and test-extraction toolchain under `src/`. A rule match is framed as a signal, not a verdict; most rules are design preferences for new code.

The repo also carries a `proofs/` test suite that verifies the skill's own claims, so the guidance is itself tested rather than asserted.

## Installation

```bash
npx skills add nathan-gage/python-best-practices
npx skills add nathan-gage/python-async-best-practices
npx skills add nathan-gage/python-pytest
```

Or copy directly into Claude Code:

```bash
cp -r skills/python-best-practices skills/python-async-best-practices skills/python-pytest ~/.claude/skills/
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| python-best-practices | 924 | Writing and reviewing Python for type safety, API clarity and maintainability across 75 rules in 8 categories. |
| python-pytest | 61 | Writing, reviewing and fixing pytest suites: fixtures, mocking boundaries, determinism and structure. |
| python-async-best-practices | 35 | Event-loop discipline, task lifecycle, bounded fan-out and async generator cleanup. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

A rule-per-file layout is agent-friendly: only the rules relevant to the current task need to load, so a review pass carries targeted guidance instead of a wall of preferences. The "signal, not verdict" framing matters too; an agent that treats every rule as a mandate will churn working code, while one that treats them as discussion points surfaces only the changes that matter.

The proofs/ test suite is a differentiator: it verifies that the skill's own claims hold, so adopting the rules means adopting guidance that has been checked, not just written. Python-heavy builders get three independently installable skills covering general engineering, async and testing without one monolithic prompt.

## Usage

| You say | What happens |
|---|---|
| "Review this Python module for type safety" | python-best-practices applies its type and API rules. |
| "Refactor this class with too many optional fields" | python-best-practices flags mode flags and suggests model cohesion. |
| "Fix my flaky tests" | python-pytest applies determinism and fixture-isolation rules. |
| "Audit this async service for blocking calls" | python-async-best-practices checks event-loop discipline and task ownership. |
| "Design the interface for this service layer" | python-best-practices shapes Protocol boundaries and exception hierarchies. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/nathan-gage/python-skills/main/skills/python-best-practices/SKILL.md | head -8
```

Each skill directory holds `SKILL.md`, a human-facing README, a `metadata.json`, and a `rules/` directory of one file per rule.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| python-best-practices | Pass | Pass | Pass |
| python-pytest | Pass | Pass | Pass |
| python-async-best-practices | Pass | Pass | Pass |

The sample covers 3 of 3 indexed listings. All three scanners return Pass on every skill; the skills are documentation and rule files with no executable runtime code.

## Limitations

- Snapshot data, verified 2026-12-19: 1,020 combined installs across 3 indexed listings; 4 GitHub stars; no LICENSE file; last pushed 2026-08-20. Counts drift over time.
- There is no LICENSE file in the repo; treat the code as unlicensed until the author clarifies.
- Rules are design preferences for new code, not bugs to fix across an existing repo.
- The generated files (AGENTS.md and test-cases.json) should not be edited by hand.
- The repo is small and low-star; review the rules before adopting them wholesale.

## Related

- [NestJS Best Practices - 40-Rule Agent Skill Setup Guide](/hermes/skills/catalog/agent-nestjs-skills-setup)
- [Allen Eubank Claude Code - Best-Practices Skills Setup](/hermes/skills/catalog/alleneubank-claude-code-setup)
- [Angular Best Practices - Agent Rules and Library Skills](/hermes/skills/catalog/angular-best-practices-setup)
- [Harper Agent Skills - Harper Development Skills Setup](/hermes/skills/catalog/harperfast-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install all three; they cover different surfaces and are independently usable.
- Treat a rule match as a signal to discuss, not a mandate to change working code.
- Run the repo's `proofs/` test suite if you want to verify the skill's own claims.
- The `rules/` directory is the source of truth; AGENTS.md is generated from it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
