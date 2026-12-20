---
title: "Design Engineering Skills - UI Craft for Agents"
description: "agentsorg/design-engineering: 0.4K combined installs across 1 listing; UI-craft skill graph with 13 specialist agents, a design council and a grader."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/agentsorg-design-engineering-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "ui design", "design engineering", "code review"]
---

# Design Engineering Skills - Setup Guide

**Source:** [agentsorg/design-engineering](https://www.skills.sh/agentsorg/design-engineering) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 74 stars, MIT license, `main` branch, last pushed 2026-11-13, a single skill graph at `skills/design-engineering/SKILL.md` plus 13 agents and scripts (714 files).
**Category:** UI design / design engineering
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

design-engineering writes the details that make UI feel right as a skill graph for coding agents. It loads a graph of linked design nodes, runs thirteen specialist agents that check their own work, and adds a cross-model design council and a grader that scores design episodes on six axes. It runs in Claude Code, Codex, Cursor, Gemini CLI and OpenCode.

The project draws on Emil Kowalski's practice, Benji Taylor's Agentation and Stageshow, transitions.dev, guidelines.sh, Vercel, Index, Apple's audio-haptic principles and 47 launch films measured frame by frame. A local benchmark compares the same model with and without the skill, and the repo is candid that its measured gain on Opus 5.5 was within noise.

## Installation

Install the skill:

```bash
npx skills add AgentsORG/design-engineering
```

A one-line installer wires the skill, the Claude Code plugin, the agents for every harness it finds and the design-check hook:

```bash
curl -fsSL https://raw.githubusercontent.com/AgentsORG/design-engineering/main/install.sh | bash
```

On Windows use the PowerShell installer instead (`irm https://raw.githubusercontent.com/AgentsORG/design-engineering/main/install.ps1 | iex`). Add a dry-run flag to preview every change first, and use the uninstall flag to remove exactly what the installer wrote. For Claude Code 2.1.275 or later, the plugin-only path is `/plugin install design-engineering --marketplace AgentsORG/design-engineering`. Install the skill one way only, or it is listed twice.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| design-engineering | 382 | Review, polish, motion, a11y, tokens, sound, council, grade, svg, stage, mobile, break, ship, film and diagram verbs over UI code, routed by one skill graph. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A single flat skill cannot hold everything an agent needs to review UI code well. design-engineering solves that with a skill graph: SKILL.md links to a hub per theme, and each node is one complete thought with wikilinks that resolve by name, so the agent loads only the cluster that matches the change in front of it.

The surrounding machinery is what makes it more than a style guide. Thirteen specialist agents loop over act, verify, fix for three rounds with a findings ledger, a cross-model council scores before and after evidence until every judge passes, and a grader runs deterministic checks before any model so a check can only cap a score, never raise it.

For builders, the benchmark is the honest part worth copying: it measures whether the skill actually improves output against a no-skill arm, reports confidence intervals, and publishes a null result when the gap is inside the noise floor. That is a stronger bar than most skill repos bother to meet.

## Usage

| You say | What happens |
|---|---|
| "Review this diff" | Produces a Before / After / Why table scoped to the change, citing the node that owns each rule. |
| "This screen feels flat" | Routes the request to the owning node and returns the verb menu with suggested verbs. |
| "Run the design council on this change" | Fans one judge brief to every provider and loops until every judge clears the threshold. |
| "Grade this design episode" | Scores craft, motion, restraint, access, verification and direction with evidence. |
| "Does this look AI-made?" | Returns AI-default tells in UI, code and copy as a deletion list. |
| "Audit accessibility for this screen" | Runs an evidence-only audit tied to WCAG 2.2 criteria. |
| "Fork the taste layer" | Copies a pov.md fork over the taste file to change the visual language. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/AgentsORG/design-engineering/main/skills/design-engineering/SKILL.md | head -20
```

After installing, run `/design-engineering` with no arguments to see the verb menu, and confirm the installer's manifest lists what it wrote. The repo's own self-test is `node <skill folder>/scripts/grade.mjs --self-test`, which should exit 0.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| design-engineering | Pass | Pass | Fail |

The single sampled skill passes the Gen Agent Trust Hub and Socket and carries a Fail on Snyk. The one-line installer downloads and runs a remote shell script, so review it or use a dry-run first, and read the council and grader scripts before running them against your code.

## Limitations

- Snapshot data, verified 2026-12-19: 382 combined installs across 1 indexed listing; 74 GitHub stars; MIT license; last pushed 2026-11-13. Counts drift over time.
- The skill carries a Snyk Fail, and the installer executes a remote script, so review both before production use.
- The repo's own benchmark reports no measurable gain over Opus 5.5 (a 4.6-point gap within a +/- noise interval), so treat it as craft guidance rather than a proven quality lift.
- Thirteen agents and five harness formats make the install surface wide; use the dry-run to confirm what each harness receives.
- The council and grader spend model budget and run on your own CLI credentials.

## Related

- [Council Skills - Multi-Model Code Review and Build Setup](/hermes/skills/catalog/chaseai-yt-council-setup)
- [Willem4130 Claude Code Skills - PowerPoint Designer](/hermes/skills/catalog/willem4130-claude-code-skills-setup)
- [Token Optimizer - Token-Cost Auditing Skills Setup](/hermes/skills/catalog/alexgreensh-token-optimizer-setup)
- [StyleSeed Skills - Design Method Engine Setup](/hermes/skills/catalog/bitjaru-styleseed-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one way only; skills.sh and the plugin give different entry names and both together list the skill twice.
- Fork the taste layer into pov.md for your product so the default visual language matches your brand.
- Use `review` for one diff and `council` only when you want cross-model consensus before shipping.
- Run a dry-run of the installer and read its plan before letting it write settings files.
- Browse the graph in Obsidian to see how the nodes link before editing any of them.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
