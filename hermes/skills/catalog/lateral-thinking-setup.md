---
title: "Lateral Thinking - Creative Ideation Skills Setup"
description: "Setup guide for danium/lateral-thinking: 3.6K combined installs across 10 listings; eight lateral thinking techniques plus a router for stuck agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lateral-thinking-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "lateral thinking", "creative ideation", "brainstorming"]
---

# Lateral Thinking - Creative Ideation Skills Setup

**Source:** [danium/lateral-thinking](https://www.skills.sh/danium/lateral-thinking) via skills.sh - 3.6K combined installs across 10 indexed listings; first seen December 2026 (Dec 14, 2026 morning sweep)

**GitHub:** 343 stars, MIT license, `main` branch, last pushed 2026-09-13. Each skill is a single `skills/<name>/SKILL.md`; the technique skills carry worked examples and question banks under `references/`, and the `lateral` router plus the `post` skill round out the ten.

**Category:** Creative ideation (lateral thinking techniques)

**Quality Tier:** 🟡 Yellow. 10 of 10 sampled skills, 3 scanners each: 29 Pass, 1 Warn, 0 Fail.

danium/lateral-thinking is a compact suite of ten skills that give an AI agent eight structured ways to find a better product direction, plus a router that diagnoses how it is stuck and a post skill that routes a social reply through the toolkit. Built on Edward de Bono's lateral thinking methods alongside other sourced techniques, it targets coding agents that keep producing predictable ideas.

Every technique carries an abandonment rule (a stated condition for giving up) and a meta-pattern step, so the agent shows its work and names the structural insight instead of padding its output. Install as one bundle; the router needs its sibling techniques.

## Installation

Any agent (recommended):

```bash
npx skills add danium/lateral-thinking
```

Or a single skill:

```bash
npx skills add danium/lateral-thinking --skill lateral
```

Claude Code via the plugin marketplace:

```
/plugin marketplace add danium/lateral-thinking
/plugin install lateral-thinking@lateral-thinking
```

The toolkit installs as one bundle, because the `lateral` router needs its sibling techniques. Manual install: clone the repo and copy `skills/*` into your agent's skills directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| lateral | 408 | Router that diagnoses how you are stuck and picks the matching technique. |
| random-stimulus | 396 | Force-fitting a random object onto a creative target to break association patterns. |
| scamper | 392 | Running one idea through seven transformations for disciplined variations. |
| six-hats | 389 | Examining a decision through six sequential perspectives without blending them. |
| analogy | 387 | Mapping the problem onto a structurally similar system from another domain. |
| inversion | 385 | Flipping assumptions behind the current approach to find new openings. |
| provocation | 377 | Stating something deliberately wrong to extract useful movement from it. |
| concept-fan | 377 | Climbing to the concept behind a solution and fanning out alternatives. |
| worst-idea | 371 | Designing terrible solutions then inverting their mechanisms into features. |
| post | 106 | Writing a non-obvious social post or reply via the toolkit. |

No indexed listings fall below the threshold; all 10 appear above.

## Why This Matters for Hermes Agents

Agents are good at producing the obvious answer and less good at noticing when the obvious answer is the problem. danium/lateral-thinking gives a Hermes agent eight structured divergence techniques plus a router that diagnoses how it is stuck, so a request for fresh product direction produces genuinely different directions rather than variations on one idea.

What sets these skills apart is the honesty mechanics. Every technique carries an abandonment rule (a stated condition for giving up, shown to the user) and a meta-pattern step that names the structural insight across the batch. The agent cannot pad its output; the visible failures are what make the rest credible.

For operators building or steering products, this is a decision-quality tool rather than a prompt pack. It is scoped to creative and product ideation, and the skill descriptions explicitly steer the agent away from using these techniques for analytical work like debugging or code review.

## Usage

| You say | What happens |
|---|---|
| "Use the lateral skill" | The router diagnoses how you are stuck and selects the matching technique. |
| "I need variations of this feature" | scamper runs the idea through seven transformations and reports which came up empty. |
| "We are going in circles" | random-stimulus force-fits an unrelated object onto the target to break familiar patterns. |
| "What if the opposite were true" | inversion flips the assumptions behind the approach and asks where each could hold. |
| "Everyone agrees too quickly" | six-hats examines the decision through six sequential perspectives. |
| "Write a non-obvious take on this post" | post routes the topic through the toolkit and shapes drafts you can send. |
| "Design the worst possible version" | worst-idea names the mechanism that makes each bad idea fail, then inverts them. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/danium/lateral-thinking/main/skills/lateral/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| lateral | Pass | Pass | Pass |
| random-stimulus | Pass | Pass | Pass |
| scamper | Pass | Pass | Pass |
| six-hats | Pass | Pass | Pass |
| analogy | Pass | Pass | Pass |
| inversion | Pass | Pass | Pass |
| provocation | Pass | Pass | Pass |
| concept-fan | Pass | Pass | Pass |
| worst-idea | Pass | Pass | Pass |
| post | Pass | Pass | Warn |

The sample covers 10 of 10 indexed listings.

## Limitations

- Snapshot data, verified Dec 14, 2026: 3,588 combined installs across 10 indexed listings; 343 GitHub stars; MIT; last pushed 2026-09-13. Counts drift over time.
- Security verdicts cover all 10 of 10 listings in this snapshot; the only flagged cell is a Snyk Warn on post, while the other 9 listings show clean Pass across all three scanners.
- Auto-invocation is best-effort: the agent may not reach for a skill on its own, so name the skill or ask for the router for reliable results.
- The techniques are for creative and product ideation; the skill descriptions say not to use them for analytical work like debugging, code review or implementation.
- The repo has been quiet since the September 2026 push, so the techniques are stable but no recent additions are reflected.

## Related

- [Creative Ideation - Skill Setup Guide](/hermes/skills/catalog/ideation-setup)
- [James Rochabrun Skills - Creative & Teaching Suite Setup](/hermes/skills/catalog/jamesrochabrun-skills-setup)
- [p5js - Creative Coding & Generative Art Setup](/hermes/skills/catalog/p5js-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install as one bundle; the lateral router needs its sibling techniques to work.
- Tell the agent "use the lateral skill" and let the router diagnose, or name a technique directly for a known symptom.
- Keep these for ideation and product direction; use analytic skills for debugging and code review.
- Read the worked example under each skill's references/ directory to see the abandonment rule in action.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
