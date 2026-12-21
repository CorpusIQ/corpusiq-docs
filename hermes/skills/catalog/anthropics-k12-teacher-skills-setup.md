---
title: "K-12 Teacher Skills - Classroom Agent Skills Setup"
description: "anthropics/k12-teacher-skills: 1.1K combined installs across 5 listings; planning, differentiation, prep and formative checks for K-12 teachers."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/anthropics-k12-teacher-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "education", "teaching", "lesson planning", "k-12"]
---

# K-12 Teacher Skills - Setup Guide

**Source:** [anthropics/k12-teacher-skills](https://www.skills.sh/anthropics/k12-teacher-skills) via skills.sh - 1.1K combined installs across 5 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 706 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-07, skills under `plugin/skills/<name>/SKILL.md` with eval rubrics under `evals/` (71 files).
**Category:** Education / K-12 classroom agent skills
**Quality Tier:** 🟡 Yellow. 5 of 5 sampled skills, 3 scanners each: 13 Pass, 2 Warn, 0 Fail.

Anthropic's k12-teacher-skills is the source code and evaluation framework for the agent skills shipped with Claude for Teachers, co-developed with Learning Commons. The four documented skills build lesson plans, differentiate lessons into tiers, prepare a teacher to teach an existing lesson and generate formative checks for understanding.

Each skill is written to make effective use of the Learning Commons Knowledge Graph connector, which gives Claude access to academic standards across all 50 states, and works without it. The repo ships eval rubrics as CSVs so the skill outputs can be graded against the same criteria used in development.

## Installation

There is no install step in Claude for Teachers; the skills are already present. In other places, load the plugin manually in Claude Code:

```bash
git clone https://github.com/anthropics/k12-teacher-skills
claude plugin marketplace add ./k12-teacher-skills
claude plugin install k12-education@k12-teacher-skills
```

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add anthropics/k12-teacher-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| k12-lesson-plan-creation | 288 | Build standards-aligned lesson plans with student-facing materials and an observation template. |
| k12-lesson-differentiation | 288 | Adapt an existing lesson into below, at and above grade-level tiers. |
| k12-check-for-understanding | 188 | 1 to 3 item formative check with misconception-based distractors and a teacher guide. |
| k12-lesson-prep | 180 | Prep partner that works through a lesson's key task and leaves a teacher-only note. |
| k12-lesson-planning | 114 | Indexed listing with no SKILL.md in the current tree; the README documents four skills and this is not among them. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Education skills are a good test of whether an agent can follow a domain's constraints. These skills load before the agent asks clarifying questions, keep a new lesson in one package instead of splitting it across skills, and refuse jobs that are a different skill's work, which is exactly the routing discipline a builder wants in a multi-skill suite.

The differentiation skill is the strongest design: it writes shared content once so below, at and above grade-level tiers cannot drift apart, and emits a teacher-facing plan plus three student-ready documents in one turn. The check-for-understanding skill draws distractors from documented student misconceptions rather than plausible-sounding wrong answers, and routes each likely response to a next instructional step.

For a Hermes builder, the eval framework matters too: each skill ships CSV rubrics under `evals/` so the same grading criteria used during development can be applied to an agent's output in production.

## Usage

| You say | What happens |
|---|---|
| "Build a lesson plan for long division, 5th grade" | k12-lesson-plan-creation builds the plan, student materials and observation template. |
| "My students are at different levels for this lesson" | k12-lesson-differentiation produces a plan plus three tier documents. |
| "Make an exit ticket for this math standard" | k12-check-for-understanding creates 1 to 3 formative items with a routing guide. |
| "Help me get ready to teach tomorrow's lesson" | k12-lesson-prep works through the key task and leaves a prep note. |
| "Is this a quiz or a formative check?" | The skills route formative checks away from quizzes and answer keys. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/anthropics/k12-teacher-skills/main/plugin/skills/k12-lesson-plan-creation/SKILL.md | head -12
```

After installing, confirm the plugin is registered (`claude plugin list`) or that the skill folder sits under the agent skills directory, and that the Learning Commons Knowledge Graph connector is available if you want standards grounding.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| k12-lesson-plan-creation | Pass | Pass | Pass |
| k12-lesson-differentiation | Pass | Pass | Warn |
| k12-check-for-understanding | Pass | Pass | Pass |
| k12-lesson-prep | Pass | Pass | Pass |
| k12-lesson-planning | Pass | Pass | Warn |

The sample covers 5 of 5 indexed listings: 13 Pass, 2 Warn and 0 Fail across three scanners. Both Warn cells are Snyk (k12-lesson-differentiation and k12-lesson-planning); the differentiation skill ships render scripts, so review those before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 1,058 combined installs across 5 indexed listings; 706 GitHub stars; Apache-2.0 license; last pushed 2026-12-07. Counts drift over time.
- The README documents four skills; the fifth indexed listing (k12-lesson-planning) has no SKILL.md in the current tree.
- The skills are written for the Learning Commons Knowledge Graph connector that ships with Claude for Teachers; other environments must adapt the skills or run without standards grounding.
- k12-check-for-understanding is scoped to math by design; other subjects fall through to normal help.

## Related

- [PSKoett AI Skills - Self-Improving Agent Loops](/hermes/skills/catalog/pskoett-ai-skills-setup)
- [Alan Skills - Plan, Test and Review PRs](/hermes/skills/catalog/alan-skills-setup)
- [Music Production Skills - Songwriting, Lyrics and Release](/hermes/skills/catalog/claude-ai-music-skills-setup)
- [Codely Agent Harness - Spec and Commit Workflow Skills](/hermes/skills/catalog/codelytv-agent-harness-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- The skills are written to load before the agent asks clarifying questions; let them drive the first turn rather than prompting around them.
- Keep a new-lesson request in one package: k12-lesson-plan-creation handles tiered materials itself, so do not also invoke k12-lesson-differentiation.
- Use the eval rubrics under `evals/` to grade agent output with the same criteria used in development.
- The check-for-understanding skill is math-only; for other subjects, help normally and do not mention the skill.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
