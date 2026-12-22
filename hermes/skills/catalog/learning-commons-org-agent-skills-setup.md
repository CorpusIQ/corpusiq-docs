---
title: "Learning Commons Agent Skills - K-12 Lesson Workflows Setup"
description: "learning-commons-org/agent-skills: 0.2K combined installs across 7 listings; standards-aligned K-12 lesson planning, differentiation and prep skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/learning-commons-org-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "education", "k-12", "teaching"]
---

# Learning Commons Agent Skills - Setup Guide

**Source:** [learning-commons-org/agent-skills](https://www.skills.sh/learning-commons-org/agent-skills) via skills.sh - 0.2K combined installs across 7 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 50 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-17, 6 skill directories under `skills/<name>/SKILL.md` plus `evals/` rubrics (86 files).
**Category:** Education / K-12 teaching
**Quality Tier:** 🟠 Orange. 7 of 7 sampled skills, 3 scanners each: 17 Pass, 3 Warn, 1 Fail.

Learning Commons Agent Skills are open, ready-to-use skills that help AI assistants produce high-quality, standards-aligned K-12 teaching materials. Each skill packages the instructions, references and guardrails an agent needs to complete a teacher workflow reliably, from lesson creation and differentiation to checks for understanding and lesson audits.

The skills are grounded in learning science and leverage the Learning Commons Knowledge Graph over MCP, and they are built to be cross-platform and model-agnostic, working with any runtime that supports the open skills format.

## Installation

Install the skills into any agent runtime that supports the open skills format:

```bash
npx skills add learning-commons-org/agent-skills
```

The Knowledge Graph connection is recommended for accurate, standards-aligned output. Create an API key in the Learning Commons Platform, then add the MCP server:

```bash
claude mcp add --transport http learning-commons-kg https://kg.mcp.learningcommons.org/mcp --header "Authorization: Bearer $LC_API_KEY"
```

For Claude Code, run `mkdir -p .claude` first if the project has no `.claude/` directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| k12-lesson-differentiation | 65 | Adapt an existing lesson into below, at and above grade-level tiers. |
| k12-lesson-plan-creation | 44 | Create a standards-aligned lesson plan, student materials and observation template. |
| k12-lesson-prep | 39 | Prep a teacher to teach an existing lesson through conversation. |
| k12-check-for-understanding | 39 | A math Check for Understanding with misconception-based distractors. |
| k12-lesson-planning | 24 | K-12 lesson planning (no counterpart in the current tree). |
| k12-fixing-lesson-plans | 17 | Audit a lesson plan against its cited standards and revise it. |
| k12-adapting-materials-standards | 3 | Adapt an existing resource to a target standard. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

Education is a domain where consistency matters more than novelty: the same teacher request should produce the same classroom-ready result every time. These skills encode that by bundling the instructions, reference files and guardrails a workflow needs, and by telling the agent to load the skill before asking clarifying questions, so the skill shapes the whole conversation instead of being bolted on after the fact.

The evals directory is the notable engineering choice: every skill ships rubrics (pedagogy, rigor, formatting, model scaffolding) used to judge its own output, which is a clean loop for an agent that wants to self-check its work. The Knowledge Graph MCP layer separates the stable skill logic from the changing standards data, a pattern worth copying for any standards-grounded agent.

## Usage

| You say | What happens |
|---|---|
| "I need a lesson on rounding for my 3rd graders" | k12-lesson-plan-creation builds the plan, student materials and observation template. |
| "Differentiate this food webs lesson" | k12-lesson-differentiation produces tiered, student-ready documents. |
| "Give me a quick check for understanding on fractions" | k12-check-for-understanding builds formative items with misconception-based distractors. |
| "Fix this lesson plan" | k12-fixing-lesson-plans audits it against the cited standards and returns a revised lesson. |
| "Help me get ready for tomorrow's lesson" | k12-lesson-prep internalizes the key student task with the teacher. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/learning-commons-org/agent-skills/main/skills/k12-lesson-differentiation/SKILL.md | head -20
```

After installing, prompt the agent with a typical teaching request (for example "I need a lesson on fractions") and confirm the matching skill loads automatically.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| k12-lesson-differentiation | Pass | Pass | Warn |
| k12-lesson-plan-creation | Pass | Pass | Pass |
| k12-lesson-prep | Pass | Pass | Pass |
| k12-check-for-understanding | Pass | Pass | Fail |
| k12-lesson-planning | Pass | Pass | Pass |
| k12-fixing-lesson-plans | Pass | Pass | Warn |
| k12-adapting-materials-standards | Pass | Pass | Warn |

The sample covers all 7 indexed listings. Every skill carries a Pass on the Gen Agent Trust Hub and Socket; Snyk returns 4 Pass, 3 Warn and 1 Fail (k12-check-for-understanding). Review the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-21: 231 combined installs across 7 indexed listings; 50 GitHub stars; Apache-2.0 license; last pushed 2026-12-17. Counts drift over time.
- The k12-lesson-planning listing carries installs but has no counterpart in the current tree, which ships six skill directories.
- The Knowledge Graph datasets carry varying licenses, and some are not accessible by default due to license requirements.
- Each skill carries its own attribution in a NOTICE file, so redistribution needs per-skill review.

## Related

- [K-12 Teacher Skills - Classroom Agent Skills Setup](/hermes/skills/catalog/anthropics-k12-teacher-skills-setup)
- [Plannotator - Plan and Review Workspace Setup](/hermes/skills/catalog/plannotator-setup)
- [PM Claude Skills - Product Management Skill Library](/hermes/skills/catalog/pm-claude-skills-setup)
- [Alan Skills - Plan, Test and Review PRs](/hermes/skills/catalog/alan-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Connect the Knowledge Graph MCP first; it materially improves standards and pedagogy alignment.
- Prompt with the full teaching request so the matching skill loads before any clarifying questions.
- Evaluate output against the shipped evals rubrics to close the quality loop.
- Use the knowledge graph key in an environment variable and pass it to the MCP header rather than pasting it into prompts.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
