---
title: "Super Hermes Skills - Analytical Prompt Setup"
description: "cranot/super-hermes: 0.5K combined installs across 5 listings; skills that teach Hermes Agent to write its own analytical prompts."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cranot-super-hermes-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "prompting", "analysis", "meta-cognition"]
---

# Super Hermes Skills - Setup Guide

**Source:** [cranot/super-hermes](https://www.skills.sh/cranot/super-hermes) via skills.sh - 0.5K combined installs across 5 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 530 stars, MIT license, `master` branch, last pushed 2026-07-27, one skill per `skills/prism-<name>/SKILL.md` with reference files under prism-scan, 39 files.
**Category:** Analytical prompting (agent meta-cognition: structured analysis, conservation laws, constraint transparency)
**Quality Tier:** 🟢 Green. 5 of 5 sampled skills, 3 scanners each: 15 Pass, 0 Warn, 0 Fail.

cranot/super-hermes teaches Hermes Agent to write its own thinking instructions. Instead of a fixed prompt, each skill generates a custom analytical "prism" for the specific artifact, executes it, then reports both what it found and what it could not see. The five skills are prism-scan (generate an optimal lens), prism-full (multi-pass with adversarial self-correction), prism-3way (WHERE, WHEN and WHY operations), prism-discover (map analysis domains) and prism-reflect (constraint transparency).

The suite ships seven proven prisms as reference files inside prism-scan, battle-tested analytical lenses validated on real open-source codebases such as Starlette, Click and Tenacity. The differentiator is prism-reflect, which produces a constraint report naming what the analysis maximized and what it sacrificed, so an agent can tell you where its own blind spots are.

## Installation

The README targets the Hermes skills hub and carries no `npx skills add` line, so the skills.sh listing command is:

```bash
npx skills add cranot/super-hermes
```

Install one skill at a time with the Hermes skills hub. Installing prism-scan also pulls its seven reference prisms:

```bash
hermes skills install Cranot/super-hermes/skills/prism-scan
hermes skills install Cranot/super-hermes/skills/prism-full
hermes skills install Cranot/super-hermes/skills/prism-3way
hermes skills install Cranot/super-hermes/skills/prism-discover
hermes skills install Cranot/super-hermes/skills/prism-reflect
```

To make all five searchable inside Hermes, add the repository as a tap once, then search:

```bash
hermes skills tap add Cranot/super-hermes
hermes skills search prism
```

Manual install is a clone plus copy, or the included `install.sh`:

```bash
git clone https://github.com/Cranot/super-hermes.git
cd super-hermes
bash install.sh
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| prism-reflect | 103 | Structural analysis plus a report of what the analysis concealed. |
| prism-full | 95 | Multi-pass analysis with adversarial self-correction of its own findings. |
| prism-scan | 94 | Generates an optimal analytical lens for an artifact and executes it. |
| prism-3way | 92 | Three orthogonal WHERE, WHEN and WHY operations with cross-synthesis. |
| prism-discover | 91 | Maps every analysis domain worth investigating for an artifact. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

A prompt that says "analyze this code" gets a surface checklist; the same model given a construction protocol finds structural trade-offs that enumeration cannot reach. Super Hermes makes the difference procedural, not a matter of model quality, so a cheap model with a good prism can beat an expensive one without it.

The constraint-report idea is the strongest signal for builders: an agent that names what it did not examine is far more trustworthy than one that reports findings with no account of the gaps. prism-reflect turns that into a per-project feedback loop, writing its constraint report to `.prism-history.md` so later scans adjust to cover previously missed angles.

For a Hermes agent, the skills load as slash commands and the seven proven prisms also work standalone as system-prompt files with any tool that accepts them, including Claude CLI and the Anthropic API.

## Usage

| You say | What happens |
|---|---|
| "Analyze this code file deeply" | Loads prism-scan, generates a custom lens and executes it. |
| "Attack my own findings" | Loads prism-full and runs adversarial passes against the first result. |
| "Look at this from three angles" | Loads prism-3way and runs WHERE, WHEN and WHY with synthesis. |
| "What could I even analyze here" | Loads prism-discover and maps the possible analysis domains. |
| "Tell me what you missed" | Loads prism-reflect and writes a constraint report. |
| "Scan this with a pre-built lens" | Loads prism-scan and uses one of the seven proven reference prisms. |

## Verification

Confirm the skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/cranot/super-hermes/master/skills/prism-scan/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/cranot/super-hermes/master/skills/prism-reflect/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| prism-reflect | Pass | Pass | Pass |
| prism-full | Pass | Pass | Pass |
| prism-scan | Pass | Pass | Pass |
| prism-3way | Pass | Pass | Pass |
| prism-discover | Pass | Pass | Pass |

All five indexed listings were sampled, with 15 Pass and no Warn or Fail across the three scanners. This is a documentation-only suite with no network or filesystem side effects beyond writing `.prism-history.md`, and every scanner clears it.

## Limitations

- Snapshot data, verified 2026-12-28: 475 combined installs across 5 indexed listings; 530 GitHub stars; MIT; last pushed 2026-07-27. Counts drift over time.
- Skills analyze one file at a time; cross-file architectural analysis is not supported yet.
- The `.prism-history.md` feedback loop is an append-only text file with no pruning or semantic indexing.
- Depth scores in the README come from AI-evaluated experiments, not standardized external benchmarks.
- The skills require Hermes Agent; the seven standalone prisms work with any system-prompt-capable tool.
- The `master` branch is the default, not `main`, so raw URLs must use `master`.

## Related

- [find-skills - Skill Discovery Tool for Hermes Agents](/hermes/skills/catalog/find-skills-setup)
- [AgentMemory Setup - Persistent Memory for Hermes Agents](/hermes/skills/catalog/agentmemory-setup)
- [Claude Handoff - Session Handoff Pattern for Hermes Agents](/hermes/skills/catalog/claude-handoff-setup)
- [Delegate Skills - Background Agent Delegation Setup Guide](/hermes/skills/catalog/delegate-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with prism-discover to see the possible angles, then prism-scan the most promising one.
- Use prism-reflect on important artifacts so its constraint report feeds the next scan in the same project.
- Load a proven prism directly with skill_view when you want a fixed lens instead of a generated one.
- Approve the depth you need: prism-scan is one pass, prism-full is the multi-pass adversarial version.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
