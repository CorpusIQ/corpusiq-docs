---
title: "Old Coder - Evidence-First Development Setup"
description: "amazingang/old-coder: 0.6K combined installs across 2 listings; evidence-first development that makes coding agents prove their work."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/amazingang-old-coder-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "code review", "testing", "tdd", "evidence"]
---

# Old Coder - Setup Guide

**Source:** [amazingang/old-coder](https://www.skills.sh/amazingang/old-coder) via skills.sh - 0.6K combined installs across 2 indexed listings; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 777 stars, MIT license, `main` branch, last pushed 2026-11-23, two skills at `skills/old-coder/SKILL.md` and `skills/old-coder-api/SKILL.md` plus a demo rate limiter (39 files).
**Category:** Evidence-first development / code review
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

Old Coder is an evidence-first development skill inspired by Uncle Bob: do not read the code, make it run the gauntlet. Instead of reviewing every line, the agent pushes its code through a gauntlet of checks and hands you a SPEC (a test plan before coding) and an EVIDENCE report (real numbers after). You review those two documents, not the code.

The gauntlet covers the full test suite, types, lint and complexity, changed-line coverage, mutation testing, property-based tests, real execution, supply chain and secret checks, and suite health, with a menu of domain-specific layers picked from a risk model. A companion skill, old-coder-api, applies the same discipline to HTTP/JSON API surfaces.

## Installation

```bash
npx skills add https://github.com/amazingang/old-coder --skill old-coder
```

The optional companion installs the same way:

```bash
npx skills add https://github.com/amazingang/old-coder --skill old-coder-api
```

To install both at once, pass both `--skill` flags in one command. Manual install copies `skills/old-coder` into a skills folder (or points `AGENTS.md` at `skills/old-coder/SKILL.md`), keeping the `references/` directory beside it.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| old-coder | 442 | High-assurance development: surround the implementation with an executable spec and a gauntlet of tests, types, coverage and mutation checks so line-by-line review becomes optional. |
| old-coder-api | 141 | Design, change or review an HTTP/JSON API surface: endpoints, request/response shapes, auth, pagination, idempotency, rate limits, versioning and deprecations. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Code review does not scale to an agent that writes hundreds of lines a minute. Old Coder replaces eyeballing with constraints: the agent writes a SPEC you approve before any code, then survives a gauntlet of tests, mutation testing, coverage and secret checks before it hands you an EVIDENCE report you can rerun in one command.

The honest-keeping rules matter for trust: the agent may never weaken a test to pass, never report a check that did not run, and must label anything unverified as unverified. The skill also states its own limit plainly; the gauntlet proves the constraints you wrote, not that the spec is complete.

For Hermes builders the pattern is portable: SPEC before code, EVIDENCE after, and a single rerunnable command. The companion old-coder-api extends the same gates to API compatibility, authorization, idempotency and pagination, the parts of a public API that quietly break consumers.

## Usage

| You say | What happens |
|---|---|
| "I want this built reliably, and I won't read the code." | The agent writes a SPEC (examples plus tools), waits for approval, then runs the gauntlet and returns an EVIDENCE report. |
| "Add this endpoint to the API." | old-coder-api gates the change on compatibility, auth, pagination and idempotency checks. |
| "Prove this concurrency fix works." | The gauntlet runs property-based tests and hostile inputs against the change. |
| "Review this OpenAPI diff." | old-coder-api reviews the route diff for breaking changes to consumers. |
| "Give me the evidence for the last change." | Returns the EVIDENCE report with real numbers from a fresh run, rerunnable with one command. |

## Verification

Confirm both skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/amazingang/old-coder/main/skills/old-coder/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/amazingang/old-coder/main/skills/old-coder-api/SKILL.md | head -12
```

The repo's demo rate limiter shows the loop end to end; rerun its full report from `demo-rate-limiter` by creating a venv, installing `requirements-dev.txt`, then running `./tools/gauntlet.sh`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| old-coder | Pass | Pass | Warn |
| old-coder-api | Pass | Pass | Pass |

Both sampled skills carry Pass on the Gen Agent Trust Hub and Socket; old-coder carries Warn on Snyk and old-coder-api carries Pass. The gauntlet includes a supply-chain and secrets layer so the agent checks its own dependencies, but re-check the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-17: 583 combined installs across 2 indexed listings; 777 GitHub stars; MIT license; last pushed 2026-11-23. Counts drift over time.
- The gauntlet cannot prove the spec is complete or authenticate its own checkers; EVIDENCE reports bounded, auditable confidence, not absolute proof.
- The skill is for high-assurance requests (money, auth, data loss, concurrency, public API); for routine changes it tells you to write good tests directly instead.
- The README is bilingual, with a Chinese translation in README-zh.md and Chinese banner assets; the skill instructions remain English.
- old-coder-api is HTTP/JSON only; it is not a compatibility checklist for gRPC, GraphQL or WebSockets.

## Related

- [Review Loop Skill - Continuous Code Review Discipline](/hermes/skills/catalog/review-loop-skill-setup)
- [Solid Skills - SOLID and TDD Coding Standards](/hermes/skills/catalog/solid-skills-setup)
- [Code Review Graph - Local Code Intelligence Setup](/hermes/skills/catalog/code-review-graph-setup)
- [E2E Skills - Playwright and Cypress Test Truth Setup](/hermes/skills/catalog/voidmatcha-e2e-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Approve the SPEC, not the code; it is the single yes/no that gates the whole run.
- Keep the `references/` directory beside SKILL.md when installing manually; the gauntlet docs live there.
- Rerun the EVIDENCE report yourself with the single command before trusting a claim.
- Scale effort with risk: a typo fix runs a couple of checks, money or concurrency runs everything.
- When both skills apply, let old-coder own workflow and approval while old-coder-api owns the API contract.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
