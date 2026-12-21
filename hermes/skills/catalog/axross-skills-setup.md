---
title: "Axross Skills - Opinionated Agent Skills Library Setup"
description: "axross/skills: 1.6K combined installs across 34 listings; an opinionated library of self-contained agent skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/axross-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "software engineering", "code review", "testing"]
---

# Axross Skills - Setup Guide

**Source:** [axross/skills](https://www.skills.sh/axross/skills) via skills.sh - 1.6K combined installs across 34 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 1 star, no LICENSE file, `main` branch, last pushed 2026-12-21, 34 skills at `skills/<name>/SKILL.md` with a `.agents/skills/<name>/SKILL.md` mirror and per-skill `references/` directories (1,363 files).
**Category:** Software engineering practices
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 47 Pass, 12 Warn, 1 Fail.

Axross Skills is an opinionated library of self-contained agent skills in the agentskills.io format. The 34 skills cover the whole arc of shipping software: handling what an agent does not know, turning a request into a spec, driving that spec to a reviewed pull request, keeping the code maintainable and secure, testing it, designing and building its UI, standing up the application and its server state, writing the documents that explain it, and authoring more skills.

The library is Markdown-first: the skills themselves are the deliverable, with a small amount of JavaScript tooling to keep them formatted, linted and link-checked. It is also unusual in that it measures skill usefulness with evaluation scenarios rather than asserting it, running a task with and without a skill installed and checking the difference against declared expectations.

## Installation

Install skills one at a time with the vercel-labs/skills CLI, or take the whole library:

```bash
npx skills add axross/skills --agent <your-agent> --skill code-review
npx skills add axross/skills --list
npx skills add axross/skills --agent '*' --skill '*'
```

Add `--copy` if your environment does not support symlinks. An installed skill is discovered from its `description` frontmatter; to make one binding rather than merely available, require it in your own agent instructions (the repo's `AGENTS.md` requires loop-engineering and multiagent-orchestration as a worked example).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| software-development | 91 | Baseline for every project task: scope, implementation, refactoring, lint and PR descriptions. |
| agent-skill-authoring | 83 | Write skills an agent will find and follow: framing, frontmatter, discovery text, validation. |
| product-requirement-document-authoring | 82 | Draft PRDs and verifiable acceptance criteria from a problem and scope boundary. |
| loop-engineering | 82 | Drive a change from plan review through delivery with pre-push and post-push reviews. |
| conventional-commits | 82 | One commit header contract for messages and PR titles, with a validator. |
| technical-document-authoring | 79 | Draft, structure and edit design docs, RFCs, ADRs and runbooks. |
| agent-skill-management | 76 | Decide where a skill lives, how it installs and refreshes, and how to detect drift. |
| professional-behavior | 75 | Check uncertain facts, identify human decisions, and report back honestly. |
| application-security | 69 | Review and write secure-by-default code against OWASP Top 10 risks. |
| unit-testing | 66 | Write and review unit tests for caller-visible behavior. |
| end-to-end-testing | 65 | Choose and write E2E scenarios against a real build with Playwright, Cypress and more. |
| code-review | 65 | Review a change for merge readiness with ranked severity and file:line evidence. |
| quality-assurance | 62 | Check whether a change was actually verified and what skipped checks risk. |
| code-maintainability | 61 | Keep code cheap to change: naming, cohesion, complexity and dead code. |
| github-operation | 57 | Safe GitHub reads and writes as the connected operator: issues, PRs, reviews. |
| software-instrumentation | 53 | Choose what to record: logs, metrics, error tracking and event names. |
| living-project-documentation | 53 | Maintain engineering docs and migrate collections to Open Knowledge Format. |

The remaining 17 indexed listings range from 1 to 50 installs.

## Why This Matters for Hermes Agents

This is a full engineering doctrine, not a single trick: the skills divide territory deliberately so none overlap, and each states its triggers in the description so it routes the same on any host. A change flows from PRD to loop-engineering to conventional-commits to code-review to quality-assurance, with each step checking the one before it.

The library is opinionated in the useful sense: it separates what an agent may decide from what it must verify, and it grounds each skill in a stated version or framework (Next.js 16, TanStack Query v5, Zod 4, Vitest 4) so a rule that changes on a major bump is visible rather than inherited.

For a builder, the evaluation harness is the standout: the repository ships scenarios that measure whether a skill actually changes outcomes, which is a stronger claim than most skill collections make.

## Usage

| You say | What happens |
|---|---|
| "Refine this issue into testable requirements" | The PRD skill turns the ask into acceptance criteria that are verifiable. |
| "Review my open PR" | The code-review skill reports ranked severity with file:line evidence. |
| "Write a commit message for this change" | The conventional-commits skill checks the header against its validator. |
| "Is this endpoint vulnerable?" | The application-security skill reviews it against OWASP Top 10 risks. |
| "Drive this change end to end" | The loop-engineering skill runs plan, build, verify and fix with reviews between stages. |
| "Does the test suite actually cover this?" | The quality-assurance skill checks what ran, what was skipped, and the risk left. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/axross/skills/main/skills/software-development/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/axross/skills/main/skills/code-review/SKILL.md | head -12
```

After installing, ask the CLI what is available with `npx skills add axross/skills --list`, and note the repo warns that Codex routes on `description` alone and caps it at 1,024 bytes.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| software-development | Pass | Pass | Warn |
| agent-skill-authoring | Pass | Pass | Warn |
| product-requirement-document-authoring | Pass | Pass | Pass |
| loop-engineering | Pass | Pass | Warn |
| conventional-commits | Pass | Pass | Warn |
| technical-document-authoring | Pass | Pass | Pass |
| agent-skill-management | Pass | Pass | Fail |
| professional-behavior | Pass | Pass | Warn |
| application-security | Pass | Pass | Warn |
| unit-testing | Pass | Pass | Pass |
| end-to-end-testing | Pass | Pass | Pass |
| code-review | Pass | Pass | Warn |
| quality-assurance | Pass | Pass | Warn |
| code-maintainability | Pass | Pass | Warn |
| github-operation | Pass | Pass | Warn |
| software-instrumentation | Pass | Pass | Pass |
| living-project-documentation | Pass | Pass | Warn |
| tanstack-query-development | Pass | Pass | Pass |
| react-component-styling | Pass | Pass | Warn |
| react-component-development | Pass | Pass | Pass |

The sample covers 20 of 34 indexed listings. One listing (agent-skill-management) carries a Snyk Fail, twelve listings carry a Warn, and the remaining 47 verdicts are Pass.

## Limitations

- Snapshot data, verified 2026-12-21: 1,578 combined installs across 34 indexed listings; 1 GitHub star; no LICENSE file; last pushed 2026-12-21. Counts drift over time.
- The repository carries no LICENSE file, so treat the skills as source-available until the author adds an explicit license.
- The install index and the current tree drift by two names in each direction: living-product-specification and qualifying-acquisition-safeguards are indexed, while dockerfile-authoring and github-actions-workflow-authoring exist in the tree but are not indexed.
- Several skills are opinionated enough to be worth choosing deliberately rather than installing wholesale.
- Long-running loop-engineering turns benefit from larger context settings; the repo documents recommended environment variables for that.

## Related

- [Liuchiawei Agent Skills - Frontend and 3D Craft Setup](/hermes/skills/catalog/liuchiawei-agent-skills-setup)
- [Engineering Agent Skills - Product, QA and Governance](/hermes/skills/catalog/magnus919-agent-skills-setup)
- [Mobile Taste Skills - Anti-Slop React Native Design](/hermes/skills/catalog/mobile-taste-skill-setup)
- [rar-skills (robsonrung) - Agent Engineering Skills Setup](/hermes/skills/catalog/rar-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time; several are opinionated enough that a deliberate choice beats a bulk install.
- Set `CLAUDE_CODE_AUTO_COMPACT_WINDOW=500000` and disable prompt suggestion before long loop-engineering runs.
- Require loop-engineering in your own agent instructions to make it binding rather than merely discovered.
- Use `--copy` on filesystems that do not support symlinks so skills land as real directories.
- Read a skill's `description` frontmatter first; it carries the trigger words that control routing.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
