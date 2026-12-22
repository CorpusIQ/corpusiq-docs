---
title: "First Four Hours Skills - Agent Preparation Suite Setup"
description: "akshay-diwadkar/first-four-hours: 1.9K combined installs across 18 listings; sharpen the axe with planning, reasoning and review skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/akshay-diwadkar-first-four-hours-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "software process", "planning", "code review"]
---

# First Four Hours Skills - Setup Guide

**Source:** [akshay-diwadkar/first-four-hours](https://www.skills.sh/akshay-diwadkar/first-four-hours) via skills.sh - 1.9K combined installs across 18 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-12-22; 17 skills under `skills/{learning,sensemaking,workbench}/<name>/SKILL.md`, 452 files total.
**Category:** Agent workflow / software development process
**Quality Tier:** 🟠 Orange. 18 of 18 sampled skills, 3 scanners each: 38 Pass, 12 Warn, 4 Fail.

First Four Hours, by akshay-diwadkar, is a suite whose tagline is "sharpen the axe before your agent swings." Its skills exist because an agent saying "done" is not the same as the work being right: each skill does one job before the work moves on, and leaves a file you can open and check.

Seventeen skills split into three domains. Workbench covers project work (architect, blueprint, construct, assess, diagnose, pr, ticket, charter, canon, temper, provision); sensemaking covers decisions (ideate, reason, router, scribe); learning covers your own knowledge (tutor, examiner). The repository is built, planned and reviewed with its own skills, and its pull requests keep that record.

## Installation

The README's install command pulls every skill, then you run `/provision`:

```bash
npx skills add akshay-diwadkar/first-four-hours --skill '*'
```

Then type `/provision` in your agent; it installs the Python packages the skills declare and sets up the suite's subagents on the models you choose. On Claude Code 2.1.275 or later you can install as a plugin instead:

```text
/plugin install first-four-hours --marketplace akshay-diwadkar/first-four-hours
```

You need Node.js for npx and Python 3.11 or later.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| tutor | 126 | Teach any subject: a direct explanation, interactive tutoring, or a continuing series with study plans and HTML lesson records. |
| scribe | 125 | Write source-grounded technical documentation, or audit an existing document read-only. |
| router | 125 | Author the smallest sufficient route of suite capabilities into an ignored route.md when the next step is unclear. |
| reason | 125 | Consult at judgment checkpoints: before committing to an approach, after a failure, and before presenting a result. |
| pr | 125 | Write a grounded, reviewer-oriented pull request description and open or update the PR after confirmation. |
| ideate | 125 | Research and compare options for a goal, then seal one ideation.md that leads with the goal and what to do. |
| examiner | 125 | Write practice papers for a specific written exam with a separate answer key, and optionally mark attempts. |
| diagnose | 125 | Diagnose defects, risks and non-apparent causes from evidence, sealing findings into diagnosis.md. |
| ticket | 124 | Persist work items to GitHub or a local store, or select one ready ticket and narrow it into a Blueprint handoff. |
| assess | 124 | Assess a PR or change against its spec, acceptance criteria, tests and base behavior for merge readiness. |
| construct | 123 | Implement an existing sealed blueprint.md, run its Verification, and report completion or contradiction. |
| charter | 123 | Turn a rough ambition into one agreed, resumable charter.md that later work is judged against. |
| blueprint | 123 | Plan a repository change so completely that a weaker agent can carry it out with no design decisions left. |
| architect | 123 | Decide repository-grounded architecture before planning: boundaries, dependency direction, state ownership. |
| provision | 98 | Set up First Four Hours on the harness: install Python requirements and write ffh-* subagents on chosen models. |
| temper | 61 | Audit an existing test suite to cut run cost while keeping or raising fault detection, proving with replayed mutants. |

The remaining 2 indexed listings range from 15 to 20 installs.

## Why This Matters for Hermes Agents

The suite's central claim is that sharpening is separate from doing, and it makes that claim structurally: each skill does one job, seals one file, and hands control back to a human before the next skill starts. That is a direct answer to the failure mode where an agent quietly reopens a decision or drops a requirement several turns after it was settled.

The sealing pattern is the part worth borrowing. blueprint seals a plan whose Goal, shortened, is what you read and approve before anything is edited, and construct refuses to improvise when the plan turns out wrong against real code, it stops and reports instead. A Hermes pipeline that insists on sealed, file-backed plans gets the same property: the approval boundary is an artifact you can diff, not a conversation you have to remember.

The suite is also candid about its limits: no skill replaces your review, and the README makes no measured claim about time saved.

## Usage

| You say | What happens |
|---|---|
| "Something is broken and I do not know why" | diagnose finds the evidence-backed cause and seals diagnosis.md. |
| "Plan this change for another agent to build" | blueprint seals a complete blueprint.md, then construct carries it out. |
| "Review this pull request before merge" | assess checks it against the spec, tests and base behavior. |
| "We are stuck on this decision" | reason checks the judgment or asks the question only you can answer. |
| "This test suite is too slow" | temper audits it and proves findings with replayed mutants. |
| "Which skill comes next?" | router writes the smallest sufficient route into route.md. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/akshay-diwadkar/first-four-hours/main/skills/workbench/blueprint/SKILL.md | head -12
```

After installing, run `/provision` and confirm it reports the subagents it created on the models you chose; then try `/diagnose` on a real symptom.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| tutor | Pass | Pass | Warn |
| scribe | Pass | Pass | Fail |
| router | Pass | Pass | Warn |
| reason | Pass | Pass | Pass |
| pr | Pass | Pass | Warn |
| ideate | Pass | Pass | Warn |
| examiner | Pass | Pass | Warn |
| diagnose | Pass | Pass | Warn |
| ticket | Pass | Pass | Warn |
| assess | Pass | Pass | Warn |
| construct | Pass | Pass | Fail |
| charter | Pass | Pass | Warn |
| blueprint | Pass | Pass | Pass |
| architect | Pass | Pass | Warn |
| provision | Pass | Warn | Fail |
| temper | Pass | Pass | Warn |
| canon | Pass | Pass | Fail |
| atlas | Pass | Pass | Pass |

The sample covers all 18 indexed listings. Three skills (scribe, construct, canon) carry a Snyk Fail, and provision carries a Socket Warn plus a Snyk Fail; the remaining Warns are Snyk-level. Every skill passes the Gen Agent Trust Hub. Review the skills before running them on a project you care about.

## Limitations

- Snapshot data, verified 2026-12-21: 1,935 combined installs across 18 indexed listings; 1 GitHub star; MIT license; last pushed 2026-12-22. Counts drift over time.
- The GitHub repository metadata records last pushed 2026-12-22, one day after the 2026-12-21 snapshot date; treat the pushed date as approximate.
- 17 skills live in the tree; the 18th listing (atlas) carries an install count and a security verdict but no skill directory in the current tree.
- Requires Node.js for npx and Python 3.11+; `/provision` must be run before the suite's subagents exist.
- No skill replaces your review; the suite makes no measured claim about time saved.

## Related

- [Agent Architect - Agent System Design Setup](/hermes/skills/catalog/agent-architect-setup)
- [Amplicode Spring Skills - Spring Boot Agent Suite](/hermes/skills/catalog/amplicode-spring-skills-setup)
- [Atlas Cloud Skills - Image, Video and LLM Generation](/hermes/skills/catalog/atlascloudai-atlas-cloud-skills-setup)
- [Awesome GameDev Skills - 77 Game Engine Agent Suite](/hermes/skills/catalog/awesome-gamedev-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start from the README's "Start from the problem" table: /diagnose, /blueprint then /construct, /assess, /reason, /temper, /router.
- Run /provision again after any harness or model update to refresh the subagent model choices.
- Approve the sealed file (blueprint.md, charter.md) before letting the next skill consume it; that approval is the whole point.
- The suite can batch long work via the batch-ops /provision step, and lets you limit a subagent to its tools.
- For a small, clear task the README itself says to use no skill at all.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
