---
title: "Tech Lead Skills - Idea to Reviewed Code Setup"
description: "snowfluke/tech-lead-skills: 0.8K combined installs across 40 listings; skills that take a product from idea to specs, planning, and reviewed code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/snowfluke-tech-lead-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "tech lead", "project management", "code review", "planning"]
---

# Tech Lead Skills - Setup Guide

**Source:** [snowfluke/tech-lead-skills](https://www.skills.sh/snowfluke/tech-lead-skills) via skills.sh - 0.8K combined installs across 40 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 9 stars, no LICENSE file, `main` branch, last pushed 2026-11-03, 20 skills each at `<skill>/SKILL.md` with references and check scripts (65 files).
**Category:** Software project management / tech-lead workflow
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 52 Pass, 6 Warn, 2 Fail.

Tech Lead Skills by snowfluke is a pipeline of agent skills that take a product from an idea to reviewed code, where each skill reads the documents the previous one wrote and writes the next, so specs, the board, and the code stay in step and every card traces back to an acceptance criterion. The flow spans nine phases (product-discovery through adopt-flow) plus release-time security-standard and later troubleshooting.

Twenty skills live in this repository. The index's other 20 listings are companion skills the flow calls from snowfluke's engineering-skills repo (grill-me, work-card, tdd, git-commit, and others) and from third-party sources such as cloudflare/security-audit-skill, plus a handful of unrelated skills that share the publisher's skills.sh profile.

## Installation

Install with the skills CLI; it works with Claude Code, opencode, Codex, and other agents:

```bash
npx skills add snowfluke/tech-lead-skills -l
npx skills add snowfluke/tech-lead-skills -g --all
npx skills add snowfluke/tech-lead-skills -g -s lead-review -s coding-standard
npx skills add snowfluke/tech-lead-skills
```

The flow also calls skills from snowfluke/engineering-skills, so install those the same way:

```bash
npx skills add snowfluke/engineering-skills -g -s grill-me -s work-card -s tdd -s git-commit -s open-pr -s address-review -s diagnose -s setup-pre-commit
```

lead-review, work-card, and security-standard also call security-audit from cloudflare/security-audit-skill; install it with `npx skills add cloudflare/security-audit-skill -g -s security-audit`. For one project only, run the add command in the project root without `-g` and commit the `skills-lock.json` it writes.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| task-breakdown | 42 | Break user stories plus acceptance criteria into sprint-by-sprint, role-assigned task cards with wiring cards. |
| product-discovery | 42 | Interview the user about a raw idea and synthesize it into stories, acceptance criteria, and sprints. |
| technical-spec | 40 | Write the technical-specs document set (architecture, data model, security, NFRs) after grilling on stack. |
| us-ac-formatter | 39 | Convert a pasted user-story table into per-sprint Gherkin acceptance criteria. |
| project-docs | 39 | Author README, glossary, development guide, and onboarding docs from what the code actually does. |
| grooming | 39 | Groom stories and acceptance criteria, surfacing every gap engineering must close before commit. |
| coding-standard | 39 | Author the project coding standard and review checklist, inferred from the codebase plus defaults. |
| to-issues | 38 | Turn new stories into task-breakdown cards and file one issue per card the way github-project-init does. |
| deployment-plan | 38 | Produce the operational runbook (environments, releases, rollback, DB reset) after grilling on infrastructure. |
| api-spec | 38 | Derive the api-specs document set (operations, errors, access rules) from the technical specs. |
| troubleshooting | 37 | Produce a troubleshooting guide, one file per architectural seam, organized by symptom. |
| triage | 37 | Sort SIT/UAT results and bug reports into bugs, changes, duplicates, backlog, or non-defects. |
| to-prd | 37 | Add a feature to a running project: turn a decision log into new stories and a parent issue. |
| github-project-init | 37 | Stand up the GitHub project: issues, Projects v2 board, branch protection, templates, and CI. |
| tech-lead-setups | 36 | Scaffold a new project (Sprint 0): directory layout, tooling, pre-commit, test harness, and stubs. |
| lead-review | 36 | Review a PR against the project standards in a fixed, script-checked format, or audit pushed commits. |
| test-audit | 36 | Audit the test suite for low-value tests, record evidence, and prune one coherent batch per PR. |
| security-standard | 36 | Map OWASP Top 10, OWASP API, and ASVS chapters to the project's controls with proof. |
| init-claude | 36 | Generate the project CLAUDE.md as a dense, agent-facing operating manual. |
| adopt-flow | 36 | Bring a running project onto the flow: audit existing docs, then write the missing ones in adopt mode. |

The remaining 20 indexed listings range from 1 to 2 installs.

## Why This Matters for Hermes Agents

The pipeline's first rule is the one that makes the whole thing work: a fact lives in one document, and every other document links to it. Each skill reads the previous skill's output and writes the next, so there is never a second copy of the truth to drift. Hermes builders managing multi-step agent workflows can adopt that same single-source-of-truth discipline directly.

The review skill is worth studying on its own. lead-review checks out the PR branch in an isolated git worktree, runs the project's own test, lint, format, and type-check gates, proves each finding, and posts a review in a fixed, script-checked format that stays identical across rounds. A script-checked review format is exactly what makes an agent's code review auditable instead of vibes.

Finally, the adopt-flow skill encodes a real lesson for agent tooling: when an agent joins a project that already runs, it audits what exists and only writes what is missing, instead of regenerating the whole document set from scratch.

## Usage

| You say | What happens |
|---|---|
| "I have an idea but no user stories" | product-discovery interviews you and produces a story table to feed the pipeline. |
| "Write the technical spec for this project" | technical-spec grills on stack, then writes architecture and data model docs. |
| "Break this into sprint cards" | task-breakdown assigns role-based Backend and Frontend cards including wiring. |
| "Review this PR" | lead-review checks out the branch in a worktree, runs gates, and posts a fixed-format review. |
| "Set up the GitHub board and CI" | github-project-init creates issues, the board, branch protection, and workflows. |
| "Which of these tests actually matter?" | test-audit records evidence and prunes low-value tests one batch per PR. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/snowfluke/tech-lead-skills/main/lead-review/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/snowfluke/tech-lead-skills/main/technical-spec/SKILL.md | head -12
```

After cloning, run `./check.sh` to run every script's `--self-test` and confirm the skills CLI can install every skill; CI runs the same check on every push.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| task-breakdown | Pass | Pass | Pass |
| product-discovery | Pass | Pass | Pass |
| technical-spec | Pass | Pass | Pass |
| us-ac-formatter | Pass | Pass | Pass |
| project-docs | Pass | Pass | Pass |
| grooming | Pass | Pass | Pass |
| coding-standard | Pass | Pass | Pass |
| to-issues | Pass | Pass | Pass |
| deployment-plan | Fail | Pass | Pass |
| api-spec | Pass | Pass | Pass |
| troubleshooting | Pass | Pass | Pass |
| triage | Pass | Pass | Warn |
| to-prd | Pass | Pass | Pass |
| github-project-init | Pass | Pass | Warn |
| tech-lead-setups | Warn | Pass | Warn |
| lead-review | Fail | Pass | Warn |
| test-audit | Pass | Pass | Pass |
| security-standard | Pass | Pass | Warn |
| init-claude | Pass | Pass | Pass |
| adopt-flow | Pass | Pass | Pass |

The sample covers 20 of 40 indexed listings, with 52 Pass, 6 Warn, and 2 Fail across 60 verdict cells. The two Fails sit on the Gen Agent Trust Hub for deployment-plan and lead-review. The skills run local scripts and make GitHub API calls with the user's credentials, so review the scripts and the review gates before production use.

## Limitations

- Snapshot data, verified 2026-12-22: 793 combined installs across 40 indexed listings; 9 GitHub stars; no LICENSE file; last pushed 2026-11-03. Counts drift over time.
- The repo has no LICENSE file; treat the skills as source-available and check licensing before redistribution.
- Only 20 of the 40 indexed listings live in this repository; the rest are companion skills from snowfluke/engineering-skills and third-party sources.
- The flow depends on skills outside this repo (engineering-skills, cloudflare/security-audit-skill), so install them alongside.
- Some skills read files written by another skill; install the pairs together or the first skill fails.

## Related

- [rar-skills (robsonrung) - Agent Engineering Skills Setup](/hermes/skills/catalog/rar-skills-setup)
- [Bsene Skills - Coding-Agent Skill Library Setup](/hermes/skills/catalog/bsene-skills-setup)
- [Khasky Agent Skills - Code Review and Debug Suite Setup](/hermes/skills/catalog/khasky-awesome-agent-skills-setup)
- [Superpowers Symfony - 44 Symfony Skills for Coding Agents](/hermes/skills/catalog/superpowers-symfony-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the pairs together: install api-spec with technical-spec, grooming with us-ac-formatter.
- Run add without -g in the project root and commit skills-lock.json so the team shares the same skills.
- Run ./check.sh before pushing; the skills CLI parses SKILL.md headers as strict YAML.
- Interview skills ask one question at a time; let them run instead of answering in bulk.
- Install the companion engineering-skills and cloudflare/security-audit-skill that the flow calls.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
