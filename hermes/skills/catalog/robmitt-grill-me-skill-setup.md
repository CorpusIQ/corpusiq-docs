---
title: "Grill Me Skill - Plan Interview and Stress-Test"
description: "robmitt/grill-me-skill: 0.5K combined installs; interviews you relentlessly until reaching shared understanding of a plan or design."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/robmitt-grill-me-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "planning", "requirements", "interview"]
---

# Grill Me Skill - Setup Guide

**Source:** [robmitt/grill-me-skill](https://www.skills.sh/robmitt/grill-me-skill) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 2,468 stars, no LICENSE file, `main` branch, last pushed 2026-04-11, a single `SKILL.md` plus a `README.md` (2 files).
**Category:** Planning / requirements interview
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Grill Me is a Claude Code / Cowork skill that interviews you relentlessly about a plan or design until the two of you reach shared understanding, resolving each branch of the decision tree. Use it to stress-test a plan, poke holes in a design, or simply say "grill me".

The repo is deliberately minimal: a README and a single SKILL.md that encodes the interview behavior. Its small footprint and single-purpose trigger make it one of the easiest skills to install and one of the most broadly applicable before any consequential build.

## Installation

The README installs by dropping the skill file into a skills directory:

```text
~/.claude/skills/grill-me/SKILL.md
```

There is no `npx skills` line in the README; the skills.sh listing command is:

```bash
npx skills add robmitt/grill-me-skill
```

Trigger it by saying "grill me" or asking the agent to stress-test a plan.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| grill-me | 496 | Interview you relentlessly about a plan or design until reaching shared understanding, resolving each branch of the decision tree. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The most expensive failure in agent work is not a wrong answer but a wrong shared understanding of the problem. Grill Me attacks that directly: it keeps asking until every branch of the decision tree is resolved, which forces the human to surface assumptions the agent would otherwise silently guess.

For Hermes agents, the skill is a cheap pre-flight ritual. Saying "grill me" before a build converts a vague request into an explicit contract, and the interview's branch-by-branch resolution means the agent leaves with concrete decisions instead of a list of open questions.

The two-file footprint is itself the lesson: a single SKILL.md can encode a complete, valuable workflow. No scripts, no references, no plugin manifest, just an interview loop that works in any SKILL.md-capable agent.

## Usage

| You say | What happens |
|---|---|
| "Grill me" | Starts the interview over the current plan or design. |
| "Stress-test my launch plan" | Pokes holes and resolves each decision branch in turn. |
| "Poke holes in this architecture" | Interviews until shared understanding of the design is reached. |
| "Challenge my rollout approach" | Iterates questions on the plan rather than accepting it as given. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/robmitt/grill-me-skill/main/SKILL.md | head -20
```

After installing, confirm the file is in place and trigger it once:

```bash
ls ~/.claude/skills/grill-me/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| grill-me | Pass | Pass | Pass |

The single sampled skill passes all three scanners (Gen Agent Trust Hub, Socket and Snyk). It is a documentation-only SKILL.md with no executable code, so the attack surface is minimal.

## Limitations

- Snapshot data, verified 2026-12-19: 496 combined installs across 1 indexed listing; 2,468 GitHub stars; no LICENSE file; last pushed 2026-04-11. Counts drift over time.
- Despite high adoption (2,468 stars), the repo ships no LICENSE file; confirm usage rights before embedding the SKILL.md in a product.
- The README is minimal; the full interview logic lives inside SKILL.md, so review it before relying on the behavior.
- A single indexed listing means no breadth of install data to judge long-term stability.

## Related

- [PracticalSwan Agent Skills - 253 Skill Library](/hermes/skills/catalog/practicalswan-agent-skills-setup)
- [Product Launch Motion - Launch Video Skill Setup](/hermes/skills/catalog/abubakrchan-product-launch-motion-setup)
- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)
- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Say "grill me" before any consequential build to convert a vague request into an explicit contract.
- Let the interview resolve every branch of the decision tree; stopping early leaves the same ambiguity it is meant to fix.
- Use it on designs, not just plans; poking holes in a design is as valuable as stress-testing a schedule.
- Budget for a back-and-forth; the interview continues until shared understanding is reached, not until the first answer.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
