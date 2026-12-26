---
title: "Value Realization - Product Value Analysis Skill Setup"
description: "done-0/value-realization: 0.4K combined installs across 1 listing; an analytical skill judging whether a product idea delivers real user value."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/done-0-value-realization-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "product value", "analysis"]
---

# Value Realization - Setup Guide

**Source:** [done-0/value-realization](https://www.skills.sh/done-0/value-realization) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 26, 2026 (morning sweep)
**GitHub:** 535 stars, MIT license, main branch, last pushed 2026-08-01, a single top-level SKILL.md with two reference files (scoring rubric and worked example), 9 files.
**Category:** Product value analysis (scenario-based value judgment, evidence vs assumption weighting)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

done-0/value-realization is a single analytical skill that judges whether a product idea will deliver clear value to end users, by landing it in a concrete scenario, separating conclusions that rest on evidence from those that are still assumption, and probing how deep each direction has been taken. skills.sh indexes one listing (value-realization) with 422 combined installs.

The skill ships as a top-level SKILL.md with two reference files (scoring-rubric.md and worked-example.md), plus Chinese variants (SKILL-zh.md and README-zh.md). It is an analytical framework rather than a build tool: it scores four dimensions (Value Scenario, Value Conditions, Value Timeline, Value Delivery), each on direction and on how solidly it rests on evidence.

## Installation

The README carries no install commands. The skills.sh listing command is:

```bash
npx skills add done-0/value-realization
```

The skill is a single SKILL.md plus two reference files, so you can also copy SKILL.md, references/scoring-rubric.md and references/worked-example.md straight from the repo.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| value-realization | 422 | Judge whether a product idea delivers clear end-user value by anchoring it in a concrete scenario, separating evidence from assumption, and scoring four dimensions on direction and solidity. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Judging value is where most product work quietly goes wrong. The failure is rarely "did nothing"; it is weighting: people verify against the wrong target, name a scenario that is too fuzzy, copy a case without its preconditions, or cannot tell which parts of a claim rest on evidence. This skill forces each analysis to state the target, the depth of probing, and what is still assumption.

For a Hermes agent asked "is this idea any good", the skill replaces a binary holds-or-not verdict with two separate scores: direction (does it hold) and solidity (how much rests on evidence). A green light can mean "confirmed to hold" or merely "assumed to hold", and the skill makes that difference explicit.

It is also framed as a sustained conversation rather than a one-shot form: each round tightens the scenario and raises solidity from thin toward solid, which fits the way an agent and a user iterate on an idea. That makes it useful as a pre-build gate before anyone writes code or spends budget.

## Usage

| You say | What happens |
|---|---|
| "Is this product idea actually valuable?" | Runs the four-dimension analysis, scoring each dimension on direction and solidity. |
| "Does this feature map to a real scenario?" | Anchors the judgment to who, in what state, stuck on what problem. |
| "How much of my claim rests on evidence?" | Separates evidence-backed conclusions from assumptions and marks each one. |
| "Who should I talk to next?" | States the next target to probe and who to ask, per the analysis. |
| "Is this still true now?" | Checks whether the supporting conditions and timeline still hold as the environment has shifted. |

## Verification

Confirm the skill file exists on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/done-0/value-realization/main/SKILL.md | head -20
```

After install, open the reference files (references/scoring-rubric.md and references/worked-example.md) to see the direction and solidity scales applied to a real case.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| value-realization | Pass | Pass | Pass |

The single sampled skill carries 3 Pass across the three scanners with no Warn or Fail.

## Limitations

- Snapshot data, verified 2026-12-26: 422 combined installs across 1 indexed listing; 535 GitHub stars; MIT; last pushed 2026-08-01. Counts drift over time.
- The framework is analytical only: it judges value but does not build or ship the product.
- The README flags weak fits: enterprise software where the buyer is not the end user, monopoly products, and products with inherently delayed value under stable conditions.
- A single skill with a single sampled verdict; broad claims should be re-checked against the full methodology in SKILL.md.
- English and Chinese variants ship side by side (SKILL.md vs SKILL-zh.md), with the reference files duplicated per language.

## Related

- [Unlearn Skills - Product Development Workflow Setup](/hermes/skills/catalog/unlearndev-skills-setup)
- [PLG Skills - Product-Led Growth Skill Suite Setup](/hermes/skills/catalog/skenetechnologies-plg-skills-setup)
- [Duolingo Skills - Product Playbook Skill Pack Setup](/hermes/skills/catalog/hktitan-duolingo-setup)
- [Startup Validation Skills - Design, Pitch and Positioning](/hermes/skills/catalog/startup-validation-skills-setup)
[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the analysis as a conversation, not a one-shot form: each round should tighten the scenario and raise solidity.
- Ask for direction and solidity separately so a green light is not mistaken for a confirmed hold.
- Keep the scoring rubric handy to anchor the direction and solidity scales.
- State the target explicitly before judging: who, in what state, stuck on what problem.
- Flag your own assumptions before asking the skill so evidence gaps surface early.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
