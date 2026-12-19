---
title: "LLM Council - Multi-Agent Decision Review Setup"
description: "tenfoldmarc/llm-council-skill: 0.4K combined installs across 1 listing; run decisions through 5 debating AI advisors and get a reviewed verdict."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tenfoldmarc-llm-council-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "decision making", "multi-agent", "review"]
---

# LLM Council - Setup Guide

**Source:** [tenfoldmarc/llm-council-skill](https://www.skills.sh/tenfoldmarc/llm-council-skill) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 1,130 stars, no LICENSE file (the README says MIT), `main` branch, last pushed 2026-04-18, a single root `SKILL.md` (3 files).
**Category:** Decision support / multi-agent review
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

LLM Council is a single Claude Code skill based on Andrej Karpathy's LLM Council methodology, adapted to run entirely inside Claude Code using sub-agents with different thinking styles. It runs any decision through five advisors who argue, peer-review each other anonymously, and hand back a verdict you can actually trust.

The five advisors are the Contrarian (hunts for what will fail), the First Principles Thinker (asks if you are solving the right problem), the Expansionist (looks for upside), the Outsider (responds with zero context to catch the curse of knowledge) and the Executor (cares only about Monday-morning actions). A Chairman synthesizes where the council agrees, where it clashes, the blind spots it caught, a recommendation and one concrete next step, then emits a visual HTML report plus a full markdown transcript.

## Installation

Option 1, git clone (recommended):

```bash
git clone https://github.com/tenfoldmarc/llm-council-skill ~/.claude/skills/llm-council
```

Option 2, manual: create `~/.claude/skills/llm-council/`, drop `SKILL.md` inside it, and restart Claude Code.

The README carries no `npx skills add` line; the skills.sh listing command is:

```bash
npx skills add tenfoldmarc/llm-council-skill
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| llm-council | 398 | Run a decision through 5 AI advisors with anonymous peer review and a synthesized verdict. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The core problem this skill targets is agent agreeableness: ask "should I launch this?" and an agent finds five reasons to, reframe the question and it finds five reasons against. For decisions, that is dangerous, and a five-advisor council with a Chairman is a direct countermeasure.

The reusable mechanics are worth copying: scan the workspace for context, frame the question neutrally, run the advisors in parallel, anonymize before peer review, and have a single synthesizer own the verdict. For any Hermes workflow that produces a recommendation, an adversarial review pass like this catches the blind spots a single pass misses.

It is also honest about scope: the README lists when to skip the council (factual questions, pure creation, summaries, validation-seeking), which keeps it from being applied where it adds no value.

## Usage

| You say | What happens |
|---|---|
| "council this: pivot from a $297 course to a $97 workshop?" | Five advisors argue and the Chairman returns a verdict with a next step. |
| "run the council on these 3 positioning angles" | The council weighs each angle and picks the strongest. |
| "pressure-test this landing page copy" | Advisors review the copy and flag weak or unprovable claims. |
| "war room this: hire a VA or build automation first?" | The council recommends one path and the next Monday-morning action. |
| "stress-test this launch plan" | Advisors hunt for failure modes and blind spots the plan misses. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/tenfoldmarc/llm-council-skill/main/SKILL.md | head -12
```

After installing, type `council this: [decision]` and confirm the HTML report opens alongside the markdown transcript.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| llm-council | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings: 3 Pass, 0 Warn and 0 Fail. The skill is a single prompt-only SKILL.md that spawns sub-agents, with no code to execute.

## Limitations

- Snapshot data, verified 2026-12-19: 398 combined installs across 1 indexed listing; 1,130 GitHub stars; no LICENSE file (the README says MIT); last pushed 2026-04-18. Counts drift over time.
- There is no LICENSE file in the repo despite the README's MIT claim.
- The skill is written for Claude Code sub-agents; other agents need equivalent sub-agent support to run it.
- It is for judgment calls, not factual questions, pure creation or summaries; the README lists when to skip it.
- Each council run spawns several sub-agents and takes about four minutes in-session.
- The council "tells you things you don't want to hear" by design; it is not a rubber stamp.

## Related

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Give the council rich context; the README says the richer the input, the sharper the output.
- Use it for decisions with a real fork (pricing, positioning, hiring), not for facts with one right answer.
- Skip it for pure creation and validation-seeking where you already know the answer.
- Expect disagreement; where the council clashes is usually the most useful signal.
- Read the Chairman's "one concrete next step" before anything else.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
