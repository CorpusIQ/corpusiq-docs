---
title: "Bhagyamudgal Skills - Development Workflow Suite Setup"
description: "bhagyamudgal/skills: 7.6K combined installs across 37 listings; Claude Code skills for PR review, TypeScript fixes, QA and design direction."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bhagyamudgal-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "code review", "typescript", "qa automation", "pr management"]
---

# Bhagyamudgal Skills - Setup Guide

**Source:** [bhagyamudgal/skills](https://www.skills.sh/bhagyamudgal/skills) via skills.sh - 7.6K combined installs across 37 indexed listings; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 2 stars, no LICENSE file, `main` branch, last pushed 2026-12-25, one skill per folder under `skills/<name>/SKILL.md` with `references/` and `agents/` sidecars, 177 files.
**Category:** Development workflow and code review (PR review, TypeScript fixes, QA automation, design direction, coding discipline)
**Quality Tier:** 🟠 Orange. 20 of 37 sampled skills, 3 scanners each: 43 Pass, 13 Warn, 4 Fail.

bhagyamudgal/skills is a personal but substantial catalog of Claude Code skills for the daily development workflow. It covers code review, TypeScript fixes, QA automation, PR management, design direction, and coding discipline such as search-before-you-write and backend performance. Every row is one flat, public slash command under `skills/<name>/SKILL.md`, which is exactly what `npx skills add` discovers.

`review-pr` is built as a critic-pass over CodeRabbit: the optional `coderabbit-config` template absorbs style and convention findings first, so the reviewer only sees what needs judgment. Three skills (`done`, `audit-ticket`, `git-commit`) name a separate `unslop` skill for the voice of the text they produce; it is not bundled here and must be installed separately.

## Installation

Install every skill, one by name, or list what is available:

```bash
npx skills add bhagyamudgal/skills
npx skills add bhagyamudgal/skills@done
npx skills add bhagyamudgal/skills -l
```

Refresh an already installed skill (plain `update` never picks up a newly added one):

```bash
npx skills update bhagyamudgal/skills@review-pr
```

An opt-in daily auto-sync installs all skills globally and keeps them current at most once per 24 hours:

```bash
curl -fsSL https://raw.githubusercontent.com/bhagyamudgal/skills/main/tools/install-skills-sync.sh | bash
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| review-pr | 281 | Deep GitHub PR review that submits REQUEST_CHANGES or APPROVE, with batch mode and critic-pass filtering. |
| fix-pr-review | 264 | Triage and fix CodeRabbit or review-pr findings, then reply and resolve the PR conversation. |
| done | 261 | Mandatory post-task acceptance check before reporting any task complete. |
| project-discovery | 258 | Discovery interview before new-project code, then emit CLAUDE.md, PATTERNS.md and lib scaffolding. |
| parallel-review | 258 | Run every code reviewer in parallel over a local diff and merge findings into one ranked list. |
| design-director | 256 | Direct brand and visual design from brief to production handoff, with eight modes. |
| grill-me | 255 | Stress-test a plan one decision at a time, then check its facts against the codebase. |
| reuse-first | 254 | Search-before-you-write discipline before creating any utility, type, schema or component. |
| fix-ts-errors | 252 | Fix TypeScript errors and loop the workspace type-check until green. |
| browser-qa | 252 | Drive a real browser through a UI flow or QA an endpoint and report structured results. |
| resolving-merge-conflicts | 252 | Resolve an in-progress git conflict without a silent drop. |
| file-pr | 250 | Open a GitHub PR whose title and body a reviewer understands in one read. |
| systematic-debugging | 247 | Root-cause fix discipline for a debugging session already underway. |
| openclaw-backup | 247 | Verified, restorable backup of an OpenClaw install with a restore runbook. |
| backend-perf | 247 | Backend and database performance checklist for endpoints, services and queries. |

The remaining 22 indexed listings range from 6 to 245 installs.

## Why This Matters for Hermes Agents

Code review and PR hygiene are where agent output most often falls apart: a fix that resolves one finding but breaks its sibling, a TypeScript error that clears on one file while the workspace check stays red. This suite turns those checks into repeatable, verifiable steps instead of leaving them to the model's judgment on each run.

The discipline skills close the loop on trust. `done` refuses to report a task complete until every request item maps to verified evidence; `verify-claims` gates inference-backed claims with a counter-hypothesis; `preflight-mutations` resolves target, authority and reversibility before touching shared state. For a Hermes agent that mutates repositories and files PRs, these are the guards that make "done" mean done.

The review pipeline is layered rather than monolithic. `review-pr` handles deep semantic review, `parallel-review` dispatches multiple reviewers over a local diff, and `fix-pr-review` triages the findings, so a change can be reviewed, ranked and corrected without one prompt doing all three jobs at once.

## Usage

| You say | What happens |
|---|---|
| "/review-pr https://github.com/acme/repo/pull/12" | Reviews the PR, filters noise, and submits REQUEST_CHANGES or APPROVE to GitHub. |
| "/done" | Runs the acceptance check and maps every request item to verified evidence before reporting complete. |
| "/fix-ts-errors" | Fixes TypeScript errors and loops the workspace type-check until it exits 0. |
| "/parallel-review" | Dispatches reviewers in parallel over the local diff and merges them into one ranked list. |
| "/browser-qa" | Drives a real browser through the UI flow and tabulates every step PASS or FAIL. |
| "/design-director" | Runs the brief through logo, layout, typography, color and critique modes. |
| "/watch-pr https://github.com/acme/repo/pull/12" | Keeps the PR bound until CI is green and review threads are resolved, then stops. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/bhagyamudgal/skills/main/skills/review-pr/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/bhagyamudgal/skills/main/skills/backend-perf/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| review-pr | Pass | Pass | Warn |
| fix-pr-review | Pass | Pass | Fail |
| done | Pass | Pass | Warn |
| project-discovery | Pass | Pass | Warn |
| parallel-review | Pass | Pass | Fail |
| design-director | Pass | Pass | Warn |
| grill-me | Pass | Pass | Warn |
| reuse-first | Pass | Pass | Pass |
| fix-ts-errors | Pass | Pass | Warn |
| browser-qa | Pass | Pass | Pass |
| resolving-merge-conflicts | Pass | Pass | Warn |
| file-pr | Pass | Pass | Fail |
| systematic-debugging | Pass | Pass | Fail |
| openclaw-backup | Warn | Pass | Pass |
| backend-perf | Pass | Pass | Warn |
| verify-claims | Pass | Pass | Pass |
| simplify | Pass | Pass | Warn |
| preflight-mutations | Pass | Pass | Warn |
| manage-report-lifecycle | Pass | Pass | Warn |
| executing-tickets-with-subagents | Pass | Pass | Warn |

The sample covers 20 of 37 indexed listings, with 43 Pass, 13 Warn and 4 Fail across the three scanners. All four Fail cells are Snyk verdicts on review and PR skills (fix-pr-review, parallel-review, file-pr, systematic-debugging), while the Gen Agent Trust Hub shows a single Warn (openclaw-backup). The other 17 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-28: 7,613 combined installs across 37 indexed listings; 2 GitHub stars; no LICENSE file; last pushed 2026-12-25. Counts drift over time.
- The repository carries no LICENSE file, so treat the skills as all-rights-reserved unless the author grants terms.
- `done`, `audit-ticket` and `git-commit` depend on the separate `unslop` skill for their full voice; without it they apply only the punctuation rules each states inline.
- Artifact publishing (create-artifact) lives upstream at Folslate and is not bundled here.
- Only 20 of the 37 indexed listings carry a sampled security verdict above; the rest are unreviewed here.

## Related

- [Windyd Skills - Real Engineering Workflow Setup](/hermes/skills/catalog/windyd-skills-setup)
- [Suede Skills - SEO, AI Search and Code Review Setup](/hermes/skills/catalog/jasoncolapietro-suede-creator-skills-setup)
- [Multi-Agent Review - Adversarial Code Review Setup](/hermes/skills/catalog/multi-agent-review-setup)
- [Bug Hunter - Adversarial Code-Audit Setup](/hermes/skills/catalog/codexstar69-bug-hunter-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `@<name>`; a short skill list loads faster and routes more reliably.
- Run `review-pr` with the `coderabbit-config` template in the repo so the critic-pass only sees findings that need judgment.
- Ask for the result, not the slash command: the agent picks the right skill from its description.
- Pair `done` as the final gate of every task so "complete" always means verified evidence, not intent.
- Link the two lean reviewer agents once per machine so `parallel-review` and `review-pr` dispatch with less context.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
