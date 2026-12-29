---
title: "DesignSkills - Design Thinking for Agents Setup"
description: "abhsin/designskills: 0.4K combined installs across 8 listings; design thinking skills that turn fuzzy ideas into PRDs, UX specs and build prompts."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/abhsin-designskills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "design thinking", "ux", "product"]
---

# DesignSkills - Setup Guide

**Source:** [abhsin/designskills](https://www.skills.sh/abhsin/designskills) via skills.sh - 0.4K combined installs across 8 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 4 stars, MIT license, `main` branch, last pushed 2026-05-15, skills under `Skill/<name>/SKILL.md`, 27 files.
**Category:** Design thinking and product definition (problem framing, UX specification, PRD generation and usability review)
**Quality Tier:** 🟡 Yellow. 8 of 8 sampled skills, 3 scanners each: 22 Pass, 2 Warn, 0 Fail.

abhsin/designskills is a design thinking pipeline for AI-assisted product development, currently targeting Claude Code. Its eight skills form a linear flow: problem framing, user modeling, assumption mapping and solution scoping lead into PRD generation and UX specification, which feed a prompt-export step that produces a sequenced prompts.md for a coding agent, and heuristic evaluation closes the loop with a usability review.

The value is the hand-off discipline. Each stage writes its artifact to a design folder so the next stage can read it, which turns a vague idea into buildable prompts without the agent having to re-derive context at every step.

## Installation

The README installs through the add-skill helper:

```bash
npx add-skill Abhsin/DesignSkills
```

The skills.sh listing command is `npx skills add abhsin/designskills`; the README carries no `npx skills add` line of its own.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ux-specification | 167 | Turn PRDs into UX specs with user flows, screens, components and interaction patterns. |
| heuristic-evaluation | 40 | Usability review using Nielsen's 10 heuristics or custom rubrics. |
| user-modeling | 36 | Create practical personas and scenarios to clarify who you build for. |
| prd-generation | 35 | Generate lean, actionable PRDs that feed UX specs and dev prompts. |
| problem-framing | 33 | Structure fuzzy ideas into problem statements, target users and jobs-to-be-done. |
| solution-scoping | 31 | Prioritize features and define MVP scope with explicit cuts. |
| prompt-export | 28 | Turn design artifacts into a sequenced prompts.md for coding agents. |
| assumption-mapping | 26 | Surface and track risky assumptions before investing effort. |

No indexed listings fall below the table cutoff; all 8 appear above.

## Why This Matters for Hermes Agents

A coding agent is only as good as the brief it gets, and most briefs are vague. This pipeline front-loads the thinking that normally happens mid-build, when rework is most expensive: defining the problem, the user, the risky assumptions and the MVP scope before a line of code exists.

The prompt-export step is the payoff for Hermes builders. It converts the accumulated design artifacts into a sequenced prompts.md that a coding agent can execute incrementally, which is a cleaner hand-off than pasting a wall of context and hoping the agent keeps it all in scope.

Because each stage saves its output to a design folder, the whole pipeline is auditable and resumable, which matters when an agent session ends and a new one must pick up the same product context.

## Usage

| You say | What happens |
|---|---|
| "I have a vague idea for an app" | Loads problem-framing and extracts the problem, users and jobs-to-be-done. |
| "Who is this for?" | Loads user-modeling and produces personas and usage scenarios. |
| "What should we build first?" | Loads solution-scoping and returns feature priorities and MVP cuts. |
| "Write the PRD" | Loads prd-generation and produces a lean, actionable PRD. |
| "Turn this into build prompts" | Loads prompt-export and emits a sequenced prompts.md for Claude Code. |
| "Review this UI for usability issues" | Loads heuristic-evaluation and scores it against Nielsen's heuristics. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/abhsin/designskills/main/Skill/ux-specification/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/abhsin/designskills/main/Skill/problem-framing/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ux-specification | Pass | Pass | Pass |
| heuristic-evaluation | Pass | Pass | Warn |
| user-modeling | Pass | Pass | Warn |
| prd-generation | Pass | Pass | Pass |
| problem-framing | Pass | Pass | Pass |
| solution-scoping | Pass | Pass | Pass |
| prompt-export | Pass | Pass | Pass |
| assumption-mapping | Pass | Pass | Pass |

All 8 indexed listings were sampled, with 22 Pass and 2 Warn across the three scanners and no Fail cells. The two Warn cells (Snyk) land in heuristic-evaluation and user-modeling.

## Limitations

- Snapshot data, verified 2026-12-28: 396 combined installs across 8 indexed listings; 4 GitHub stars; MIT; last pushed 2026-05-15. Counts drift over time.
- The skills are currently built for Claude Code; the README states support for other agents is in progress.
- The repository is small (4 stars) and last pushed in May 2026, so maintenance may be slow.
- The skills assume a linear design pipeline; fast iteration paths skip intermediate stages by design.

## Related

- [anydesign - Design System Extraction Skill Setup](/hermes/skills/catalog/uxkero-anydesign-setup)
- [Better Design - Design Systems and Tokens Setup](/hermes/skills/catalog/marvkr-better-design-setup)
- [Brad Frost Skills - Design Systems and Limits Setup](/hermes/skills/catalog/bradfrost-skills-setup)
- [Bergside Design Skills - Design Systems Setup](/hermes/skills/catalog/bergside-awesome-design-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the stages in order so each artifact feeds the next; the design folder is the shared context.
- Use the fast-iteration path (problem framing, solution scoping, prompt export) when the idea is already validated.
- Keep the generated design folder in the repo so later sessions can resume without re-deriving context.
- Pair prompt-export with heuristic-evaluation so the build gets reviewed after it ships.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
