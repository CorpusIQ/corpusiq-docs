---
title: "Chief of Staff Skills - Founder Coaching Setup"
description: "acossta/chief-of-staff-oss: 0.2K combined installs across 4 listings; executive coaching and strategy skills for startup founders."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/acossta-chief-of-staff-oss-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "founder", "coaching", "strategy", "negotiation"]
---

# Chief of Staff Skills - Setup Guide

**Source:** [acossta/chief-of-staff-oss](https://www.skills.sh/acossta/chief-of-staff-oss) via skills.sh - 0.2K combined installs across 4 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 6 stars, no LICENSE file, `main` branch, last pushed 2026-02-11, four skills under `.claude/skills/` each with a `references/` directory (37 files).
**Category:** Executive coaching and strategy
**Quality Tier:** 🟡 Yellow. 4 of 4 sampled skills, 3 scanners each: 12 Pass, 0 Warn, 0 Fail.

Chief of Staff is an AI-powered executive coaching framework for Claude Code. Its four skills channel specific schools of thought: startup and life advice from Paul Graham's essays, executive coaching from Bill Campbell, Jerry Colonna and Marshall Goldsmith, negotiation methods from Harvard, Kellogg, Wharton, HBS and the FBI, and business strategy from Porter, Christensen and Helmer.

Each skill ships as a slash command that the founder invokes directly, with a `references/` directory holding the frameworks, playbooks and source material behind it. The skills are coaching-oriented: they ask questions and structure reflection rather than handing down answers.

## Installation

The repo README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add acossta/chief-of-staff-oss
```

The README installs by cloning and copying the skills directory:

```bash
git clone https://github.com/acossta/chief-of-staff-oss.git
cd chief-of-staff-oss
cp -r .claude/skills ~/.claude/
```

Then invoke the skills as slash commands in Claude Code.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| paul-graham | 77 | Startup and life advice channeling Paul Graham's essays and YC experience. |
| founder-coach | 77 | Executive coaching from Bill Campbell, Jerry Colonna, Marshall Goldsmith and others. |
| strategy | 42 | Business strategy coaching combining Porter, Christensen, Helmer and founder playbooks. |
| negotiation | 18 | Negotiation coaching from Harvard, Kellogg, Wharton, HBS and FBI methods. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Founder decisions are high-stakes and underspecified, which is exactly where a language model is both useful and dangerous. These skills anchor the agent in named, citable frameworks instead of generic advice, so the answer cites BATNA, Five Forces or Default Alive rather than vibes.

The reference-directory pattern is the transferable part. Each skill keeps its source material, frameworks and playbooks in a `references/` folder, so the coaching stays grounded in what a specific thinker actually wrote instead of a paraphrase of a paraphrase.

The coaching stance matters too: the founder-coach skill asks powerful questions rather than giving advice, which is a reminder that the best agent output for a founder is often a better question, not a confident answer.

## Usage

| You say | What happens |
|---|---|
| "Should I raise money or stay default alive?" | Loads `paul-graham` and applies the essays and YC frameworks. |
| "Coach me through this co-founder conflict" | Loads `founder-coach` and structures the reflection with guiding questions. |
| "Is this market entry a good idea?" | Loads `strategy` and runs Five Forces and 7 Powers analysis. |
| "Prepare me for this salary negotiation" | Loads `negotiation` and works BATNA, anchoring and tactical empathy. |
| "What would Paul Graham say about this idea?" | Loads `paul-graham` and answers in the essay's framing. |
| "Analyze this competitive threat" | Loads `strategy` and applies disruption and industry-structure lenses. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/acossta/chief-of-staff-oss/main/.claude/skills/founder-coach/SKILL.md | head -12
```

After installing, confirm the four skill directories appear under `~/.claude/skills/` and that the slash commands resolve in Claude Code.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| paul-graham | Pass | Pass | Pass |
| founder-coach | Pass | Pass | Pass |
| strategy | Pass | Pass | Pass |
| negotiation | Pass | Pass | Pass |

The sample covers all 4 indexed listings, and every skill carries Pass across the Gen Agent Trust Hub, Socket and Snyk. These are pure instruction and reference skills with no executable scripts, so the surface area for supply-chain risk is small.

## Limitations

- Snapshot data, verified 2026-12-19: 214 combined installs across 4 indexed listings; 6 GitHub stars; no LICENSE file; last pushed 2026-02-11. Counts drift over time.
- The README and its badge state MIT, but the repository tree carries no LICENSE file, so the effective licence is unclear.
- The skills are Claude Code slash commands; other SKILL.md-capable agents can read the instruction layer but lose the slash-command entry point.
- The advice skills are opinionated and cite specific thinkers, so their framing is a lens, not neutral counsel.

## Related

- [Content Strategy - Full Planning Framework for Hermes](/hermes/skills/catalog/content-strategy-setup)
- [Founder Skills - Startup Strategy From Your Terminal Setup](/hermes/skills/catalog/emotixco-claude-skills-founder-setup)
- [Stock Checker - Ticker Analysis for Agents Setup](/hermes/skills/catalog/gracefullight-stock-checker-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Invoke `founder-coach` when the founder seems stuck or stressed, not just when a decision is pending.
- Keep the `references/` folders intact; they are what ground each skill in its source material.
- Use `strategy` before a market entry or pivot, and `negotiation` before any high-stakes conversation.
- Treat the advice as a structured lens and pair it with your own judgment on irreversible decisions.
- Since the licence is unclear, check the repo before redistributing any skill content.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
