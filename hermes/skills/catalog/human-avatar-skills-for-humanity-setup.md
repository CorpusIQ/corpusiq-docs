---
title: "Skills for Humanity - Reasoning Methods Setup"
description: "human-avatar/skills-for-humanity: 4.8K combined installs across 96 listings; 200+ structured reasoning methods from history's rigorous thinkers."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/human-avatar-skills-for-humanity-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "reasoning", "decision making", "critical thinking"]
---

# Skills for Humanity - Setup Guide

**Source:** [human-avatar/skills-for-humanity](https://www.skills.sh/human-avatar/skills-for-humanity) via skills.sh - 4.8K combined installs across 96 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 252 stars, MIT license, `main` branch, last pushed 2026-07-15, one directory per skill under `skills/` (200+ methods across 34 domains, 436 files).
**Category:** Reasoning / decision frameworks
**Quality Tier:** 🟡 Yellow. 20 of 96 sampled skills, 3 scanners each: 59 Pass, 1 Warn, 0 Fail.

Skills for Humanity (the `s4h` methods layer) packages structured reasoning methodologies from history's most rigorous thinkers as Claude Code skills. The publisher, human-avatar, frames it as the missing layer between knowledge (training) and tools (MCP): a library of procedures the model actually runs, rather than a prompt it improvises around.

The library spans 34 domains in 5 clusters: Think Sharper (logic, probability, decision, game theory, epistemology), Think Differently (creativity, analogy, design), Think About People (psychology, ethics, narrative, writing, linguistics), Think in Time and Systems (systems, strategy, network, ecology), and See More Clearly (aesthetic, sensory). Each domain routes to 4 to 20 individual methods, and entry-point skills such as `s4h-psychology` or `s4h-emotional` dispatch to the right specific tool.

## Installation

The README installs the suite as an npm package and runs it through the `/s4h` slash command; it carries no `npx skills add` line. The skills.sh listing command is:

```bash
npx skills add human-avatar/skills-for-humanity
```

The README's own install is the npm package:

```bash
npx @human-avatar/skills-for-humanity
```

Then invoke the entry point with `/s4h` and describe the situation; the skill routes to the right method. Every method states its read and asks how deep to go before it runs.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| s4h-psychology | 68 | Entry point for the psychology toolkit; routes to the right psychology skill. |
| s4h-writing-dialogue | 67 | Diagnose and repair dialogue for subtext, voice differentiation and momentum. |
| s4h-emotional | 67 | Entry point for the emotional intelligence toolkit; routes to the right skill. |
| s4h-psychology-motivation | 61 | Diagnose what actually drives behavior, surface vs root motivation. |
| s4h-writing-character-development | 61 | Engineer compelling characters by mapping want vs need and defining contradiction. |
| s4h-psychology-cognitive-biases | 60 | Diagnose which cognitive biases are distorting thinking in a situation. |
| s4h-psychology-behavior-change | 57 | Diagnose what maintains a behavior and design the intervention to shift it. |
| s4h-linguistics-pragmatics | 54 | Analyze what is implied rather than said, the gap between content and meaning. |
| s4h-writing-executive-summary | 53 | Produce executive summaries and one-page briefs, answer-first. |
| s4h-writing-argument | 53 | Build and repair persuasive arguments by surfacing warrants and evidence. |
| s4h-psychology-heuristics | 53 | Assess the fast-thinking pattern and whether to trust or override it. |
| s4h-logic-argument-validation | 53 | Check whether premises support a conclusion and find fallacies. |
| s4h-creativity-lateral-thinking | 53 | Apply de Bono lateral thinking to escape dominant patterns. |
| s4h-emotional-motivation-mapping | 53 | Map what genuinely drives people beyond stated reasons. |
| s4h-social-power-mapping | 52 | Map who holds power, formal and informal, and how it flows. |
| s4h-social-incentive-analysis | 52 | Map actual incentives behind behavior vs stated motivations. |
| s4h-psychology-persuasion | 52 | Identify the right influence approach and construct it for the context. |
| s4h-logic-consistency-check | 52 | Surface internal contradictions in a document, spec or plan. |
| s4h-creativity-other-perspectives | 52 | Apply de Bono OPS to genuinely think from other people's perspectives. |
| s4h-investigation-counter-hypothesis | 52 | Generate the best alternative explanations for the same observations. |

The remaining 76 indexed listings range from 48 to 51 installs.

## Why This Matters for Hermes Agents

Most agent skills teach an agent what to know or how to call a tool; s4h teaches it how to reason. The suite turns a vague request into a repeatable procedure: classify the decision by reversibility, run a premortem, map the incentive structure, then check the argument for fallacies. That is the difference between an agent that gives a balanced-sounding answer and one that applies a specific method with a known track record.

The routing design is the practical win for Hermes. Entry-point skills such as `s4h-psychology`, `s4h-emotional` and `s4h-writing` mean an agent does not need to memorize 200 method names; it invokes one hub and the hub dispatches. Composable methods chain cleanly, so a decision feeds a premortem which feeds an incentive map.

The quality bar is also unusually explicit. Every method states its read and asks how deep to go before running, and the roster draws on de Bono, Meadows, Altshuller, Minto, Goldratt, Tetlock, Kahneman and others, so the reasoning is traceable to named frameworks rather than improvised heuristics.

## Usage

| You say | What happens |
|---|---|
| "Should I leave my stable role for this startup?" | Routes to decision methods such as reversibility analysis and premortem to classify the move and stress-test it. |
| "Why does this pricing model keep failing despite making economic sense?" | Runs incentive mapping and coordination diagnosis to find the collective-action failure. |
| "My character feels flat" | Dispatches to character development to map want vs need, wound and defining contradiction. |
| "Validate this argument before I send it" | Runs argument validation plus a consistency check for premises, fallacies and contradictions. |
| "What is really being said in this message?" | Applies linguistics pragmatics to separate literal content from implied meaning. |
| "What else could explain this evidence?" | Generates the best rival hypotheses for the same observations. |
| "Audit my reasoning on this decision" | Chains logic, probability and decision methods into a findings-style review. |

## Verification

Confirm the entry-point skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/human-avatar/skills-for-humanity/main/skills/s4h-psychology/SKILL.md | head -12
```

After installing, run `/s4h` and describe a real problem; the entry point should route to a specific method and state its read before running.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| s4h-psychology | Pass | Pass | Pass |
| s4h-writing-dialogue | Pass | Pass | Pass |
| s4h-emotional | Pass | Pass | Pass |
| s4h-psychology-motivation | Pass | Pass | Pass |
| s4h-writing-character-development | Pass | Pass | Pass |
| s4h-psychology-cognitive-biases | Pass | Pass | Pass |
| s4h-psychology-behavior-change | Pass | Pass | Pass |
| s4h-linguistics-pragmatics | Pass | Pass | Pass |
| s4h-writing-executive-summary | Pass | Pass | Pass |
| s4h-writing-argument | Pass | Pass | Pass |
| s4h-psychology-heuristics | Pass | Pass | Pass |
| s4h-logic-argument-validation | Pass | Pass | Warn |
| s4h-creativity-lateral-thinking | Pass | Pass | Pass |
| s4h-emotional-motivation-mapping | Pass | Pass | Pass |
| s4h-social-power-mapping | Pass | Pass | Pass |
| s4h-social-incentive-analysis | Pass | Pass | Pass |
| s4h-psychology-persuasion | Pass | Pass | Pass |
| s4h-logic-consistency-check | Pass | Pass | Pass |
| s4h-creativity-other-perspectives | Pass | Pass | Pass |
| s4h-investigation-counter-hypothesis | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings. Of the 60 scanner verdicts, 59 are Pass and 1 is a Snyk Warn on s4h-logic-argument-validation; there are no Fails. The remaining 76 listings have not been sampled, so treat them as unreviewed before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 4,839 combined installs across 96 indexed listings; 252 GitHub stars; MIT license; last pushed 2026-07-15. Counts drift over time.
- The README frames the repo as Claude Code skills with `/s4h` slash-command routing; Hermes and other SKILL.md-capable agents can read the skill layer, but the slash-command and `allowed-tools` conventions are Claude Code specific.
- The index carries 96 listings but the skills.sh security sample covers only 20; the other 76 skills are present in the tree but unverified by scanners.
- The methods are reasoning procedures, not execution tools; they produce analysis and plans, not changes to systems or data.
- Installation via the npm package and via skills.sh both exist; the npm route pins the package name, while the skills.sh listing command is not documented in the README.

## Related

- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)
- [Author Toolkit - Fiction and Nonfiction Writing Setup](/hermes/skills/catalog/author-toolkit-setup)
- [Claude Code Thinking Skills - Mental Models Setup](/hermes/skills/catalog/cc-thinking-skills-setup)
- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start at `/s4h` and describe the situation rather than guessing a method name; the entry point routes for you.
- Chain methods deliberately: a decision feeds a premortem, which feeds an incentive map, for a fuller picture.
- Every method states its read and asks how deep to go; answer honestly to keep the analysis scoped.
- The domain reference in the README maps each slash command to a short purpose, useful for picking between overlapping methods.
- Treat method output as reasoning support, not authority; verify the key claim against your own evidence before acting.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
