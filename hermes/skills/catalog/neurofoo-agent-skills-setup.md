---
title: "Neurofoo Agent Skills - Thinking Frameworks Setup"
description: "neurofoo/agent-skills: 3.5K combined installs across 23 listings; thinking frameworks and decision tools for AI coding assistants."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/neurofoo-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "thinking frameworks", "decision-making", "prioritization"]
---

# Neurofoo Agent Skills - Setup Guide

**Source:** [neurofoo/agent-skills](https://www.skills.sh/neurofoo/agent-skills) via skills.sh - 3.5K combined installs across 23 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 129 stars, MIT license, `main` branch, last pushed 2026-01-19, 23 skills at the repo root as `<name>/SKILL.md` directories, several with `commands/` and `references/` subdirectories (68 files).
**Category:** Thinking frameworks / decision-making
**Quality Tier:** 🟡 Yellow. 20 of 20 sampled skills, 3 scanners each: 59 Pass, 1 Warn, 0 Fail.

Neurofoo Agent Skills is a collection of thinking frameworks and decision-making tools packaged as skills for AI coding assistants. The roster reads like a curated syllabus of structured reasoning methods: Feynman and Socratic for learning, Five Whys and root-cause analysis, OODA and WRAP for decisions, SCAMPER and Six Thinking Hats for ideation, Eisenhower, RICE and MoSCoW for prioritization, and Wardley Mapping, SWOT and Jobs to Be Done for strategy.

Most skills are a SKILL.md plus optional `commands/` and `references/` directories, and several are user-invocable slash commands that take a `$ARGUMENTS` prompt. The suite is grouped on the marketplace into thinking-frameworks, prioritization-skills, creative-skills, learning-skills, retrospective-skills and writing-skills categories, so you can install only the subset you use.

## Installation

The README installs via the Claude Code plugin marketplace or by copying directories; it carries no `npx skills` line. The skills.sh listing command is:

```bash
npx skills add neurofoo/agent-skills
```

Marketplace install in Claude Code:

```text
/plugin marketplace add neurofoo/agent-skills
```

Or install a specific category, for example `/plugin marketplace add neurofoo/agent-skills/thinking-frameworks`. For a manual install, clone the repository and copy the skill directories into an agent skills directory (`mkdir -p ~/.claude/skills` then `cp -r */ ~/.claude/skills/`), or copy single skills such as `cp -r ooda ~/.claude/skills/` and `cp -r premortem ~/.claude/skills/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| feynman | 469 | Explain a concept simply, find knowledge gaps, then refine for deep learning. |
| socratic | 351 | Question assumptions and beliefs to develop deeper understanding. |
| 5whys | 271 | Iterative root cause analysis by asking why past symptoms. |
| design | 176 | Design Thinking process: Empathize, Define, Ideate, Prototype, Test. |
| redteam | 158 | Adversarial analysis to find weaknesses and failure modes. |
| scamper | 151 | Seven-prompt creative brainstorming: Substitute, Combine, Adapt, Modify, Put to other uses, Eliminate, Reverse. |
| ooda | 137 | Observe, Orient, Decide, Act loop for complex decisions. |
| premortem | 135 | Work backward from imagined failure to surface hidden risks before a launch. |
| jtbd | 134 | Jobs to Be Done analysis of what customers really want. |
| swot | 117 | Strengths, Weaknesses, Opportunities, Threats strategic analysis. |
| rice | 115 | Score initiatives by Reach, Impact, Confidence and Effort. |
| eisenhower | 115 | Urgent versus important four-quadrant task prioritization. |
| sixhats | 112 | Parallel thinking from six perspectives for group decisions. |
| postmortem | 111 | Blameless incident analysis with timeline, root cause and action items. |
| cynefin | 109 | Categorize problems as Simple, Complicated, Complex, Chaotic or Confused. |
| moscow | 108 | Must have, Should have, Could have, Won't have prioritization. |

The remaining 7 indexed listings range from 97 to 107 installs.

## Why This Matters for Hermes Agents

These skills give an agent a repeatable method for the fuzzy parts of work: deciding what matters, testing an idea before building, and learning from what shipped. Instead of improvising, an agent can route a task to a named framework and follow its steps, which makes the reasoning inspectable and the output consistent across sessions.

The breadth is the value. One install covers brainstorming (SCAMPER, Six Hats, Design Thinking), prioritization (Eisenhower, RICE, MoSCoW), strategy (Wardley, SWOT, Cynefin, JTBD) and retrospectives (AAR, postmortem, retro), so a single suite spans the whole planning-to-review cycle rather than one narrow domain.

For builders, the slash-command shape matters: several skills accept `$ARGUMENTS` and are user-invocable, so they slot into an agent's command surface as first-class verbs instead of background guidance.

## Usage

| You say | What happens |
|---|---|
| "Should I accept this job offer?" | The ooda skill runs Observe, Orient, Decide, Act over the decision. |
| "Why did this deployment fail?" | The 5whys skill drills from the symptom to a root cause. |
| "Prioritize these five features" | The rice skill scores each by Reach, Impact, Confidence and Effort. |
| "Find the risks in this launch plan" | The premortem and redteam skills surface failure modes before launch. |
| "Brainstorm ways to improve checkout" | The scamper skill applies its seven creative prompts. |
| "Run a retrospective on last sprint" | The retro skill produces Start, Stop, Continue columns. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/neurofoo/agent-skills/main/feynman/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/neurofoo/agent-skills/main/ooda/SKILL.md | head -12
```

After a manual install, the skills should appear in the agent's skills menu and be invocable directly (for example `/ooda`).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| feynman | Pass | Pass | Pass |
| socratic | Pass | Pass | Pass |
| 5whys | Pass | Pass | Pass |
| design | Pass | Pass | Pass |
| redteam | Pass | Warn | Pass |
| scamper | Pass | Pass | Pass |
| ooda | Pass | Pass | Pass |
| premortem | Pass | Pass | Pass |
| jtbd | Pass | Pass | Pass |
| swot | Pass | Pass | Pass |
| rice | Pass | Pass | Pass |
| eisenhower | Pass | Pass | Pass |
| sixhats | Pass | Pass | Pass |
| postmortem | Pass | Pass | Pass |
| cynefin | Pass | Pass | Pass |
| moscow | Pass | Pass | Pass |
| eos-style | Pass | Pass | Pass |
| aar | Pass | Pass | Pass |
| wardley | Pass | Pass | Pass |
| retro | Pass | Pass | Pass |

The sample covers 20 of 23 indexed listings. One listing (redteam) carries a Warn on Socket; the remaining 59 verdicts across the three scanners are Pass, with no Fail results.

## Limitations

- Snapshot data, verified 2026-12-21: 3,487 combined installs across 23 indexed listings; 129 GitHub stars; MIT license; last pushed 2026-01-19. Counts drift over time.
- Three indexed listings (wrap, eos-usage and eos-composition) are not covered by the sampled verdict table.
- The skills are prose and markdown only; they carry no tooling or runtime beyond the commands they suggest.
- Install is documented for Claude Code and manual copies; other agents install by copying the skill directories themselves.
- Some skills are best used together (for example premortem with redteam), which the marketplace categories help you group.

## Related

- [Agents Inc Skills - Atomic Skills Marketplace Setup](/hermes/skills/catalog/agents-inc-skills-setup)
- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [Creative Writing Skills - Fiction Agent Suite Setup](/hermes/skills/catalog/creative-writing-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the marketplace category you actually use instead of all 23 skills; each skill is self-contained.
- Use `/feynman` after any deep-learning session to surface what still does not stick.
- Pair `premortem` with `redteam` before a launch: one imagines failure, the other attacks the plan.
- Invoke the slash-command form with a concrete question or artifact as `$ARGUMENTS` for the best output.
- Prefer `rice` or `moscow` over a gut call when everything feels equally important.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
