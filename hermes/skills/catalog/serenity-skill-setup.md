---
title: "Serenity Skill - Supply Chain Stock Research Setup"
description: "muxuuu/serenity-skill: 2.5K combined installs across 1 indexed listing. Serenity-inspired agent skill for supply-chain bottleneck stock research."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/serenity-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "equity research", "supply chain", "stock research"]
---

# Serenity Skill - Setup Guide

**Source:** [muxuuu/serenity-skill](https://www.skills.sh/muxuuu/serenity-skill) via skills.sh - 2.5K combined installs across 1 indexed listing.

**GitHub:** [muxuuu/serenity-skill](https://github.com/muxuuu/serenity-skill), 4,196 stars, MIT license, branch main, last pushed 2026-10-11, not archived.

**Category:** Equity Research - supply-chain bottleneck stock research

**Quality Tier:** 🟡 Yellow. 1 of 1 skills sampled: 2 Pass, 1 Warn, 0 Fail verdicts across the three scanners.

muxuuu/serenity-skill packages the Serenity-style research method into a single agent skill. It starts from a hot theme such as AI semiconductors, robotics, CPO, compute, power equipment or innovative drugs, decomposes the theme into its industry chain, finds the supply-chain bottleneck, screens candidate stocks and fund directions, then checks announcements, filings, customers, capacity and risk to produce a prioritized research list.

The primary README (README.md) is written in Chinese, with an English variant in README.en.md. The skill is an independent public methodology project inspired by the research patterns observable in the public content of Serenity (@aleabitoreddit on X). It is research support only: it ranks and reasons, and the final buy or sell decision always stays with the user.

## Installation

The skill needs an agent client that can read skill files, plus the client's own web search, browser or announcement-data tools. It ships the research method only and does not bundle a real-time market-data service or data account. Research itself does not depend on Python; the structural check in Verification needs Python 3.

Clone the repository and enter it:

```bash
git clone https://github.com/muxuuu/serenity-skill.git
cd serenity-skill
```

Codex user-level install:

```bash
SERENITY_DIR="$HOME/.agents/skills/serenity-skill"
mkdir -p "$SERENITY_DIR"
cp -R SKILL.md LICENSE references assets examples agents "$SERENITY_DIR"/
```

Claude Code user-level install:

```bash
SERENITY_DIR="$HOME/.claude/skills/serenity-skill"
mkdir -p "$SERENITY_DIR"
cp -R SKILL.md LICENSE references assets examples agents "$SERENITY_DIR"/
```

For a single project, point SERENITY_DIR at `.agents/skills/serenity-skill` (Codex) or `.claude/skills/serenity-skill` (Claude Code) under the project root instead. After installing, open a new session and confirm the skill is found. The README and maintenance files, including scripts/validate_skill.py, do not need to be copied into the runtime directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| serenity-skill | 2,477 | Supply-chain bottleneck stock research, from a hot theme to a prioritized research list |

All 1 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

This is a disciplined, evidence-first research workflow packaged so an agent can follow it step by step. It turns a vague hot theme into a concrete decomposition: downstream demand, system integration, chips and devices, equipment, materials, packaging and test, and infrastructure. It then screens for the segments that are hard to bypass when a system expands: low supplier counts, long validation cycles, hard-to-expand capacity, strict customer certification and high material purity requirements. Every company-level claim is forced back to primary evidence such as announcements, exchange filings, financial reports, earnings calls, regulatory and project documents, patents, standards, credible media and professional analysis, and candidates are ranked by evidence strength rather than a composite numeric score. The bundled reference files (an evidence ladder, a market-source playbook, and risk and compliance notes) encode that verification discipline directly, so the output is something an agent can defend rather than a bare list of tickers.

## Usage

| You say | What happens |
|---|---|
| "AI semiconductors are hot; where should I start?" | The skill decomposes the industry chain, then ranks the directions closest to real demand and capacity bottlenecks |
| "In the robotics chain, which segments show opportunity first?" | It compares supply-demand tightness, competitive landscape and evidence strength across segments |
| "Challenge whether this company is a core CPO supplier" | It checks the company's real position in the chain, customer evidence, revenue quality and key risks |
| "Which upstream segments should a robotics themed fund focus on?" | It finds the core beneficiary chain behind the fund and flags holding directions to verify |
| "Compare companies A, B and C: whose upside logic is clearest?" | It ranks them by chain position, evidence strength, valuation pressure and risk points |
| "Teach me Serenity-style chain research, one question at a time" | It builds a research framework step by step from theme, demand, bottleneck, evidence to risk |

## Verification

After install, confirm the skill is registered and discoverable:

```bash
npx skills list
```

Review the SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/muxuuu/serenity-skill/main/SKILL.md
```

The repository also documents a structural check (needs Python 3) that validates the skill name, description and directory layout but not the investment conclusions:

```bash
python3 scripts/validate_skill.py .
```

## Security

skills.sh verdicts for the skill (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| serenity-skill | Pass | Pass | Warn |

The single indexed skill returned Pass from Gen Agent Trust Hub and Socket, and Warn from Snyk.

## Limitations

- Snapshot data, verified 2026-12-02: 2,477 combined installs across 1 indexed listings; 4,196 GitHub stars; MIT license; last pushed 2026-10-11. Counts drift over time.
- Single-skill scope: one research method covering supply-chain themes, not a multi-skill suite.
- The primary README is Chinese; the English variant (README.en.md) is the fuller reference for English-speaking users.
- Research support only: the skill ranks and reasons about priorities; it does not execute trades, manage accounts or make the final buy or sell call.
- Manual install surface: you copy SKILL.md and its references into the client's skill directory by hand, with no packaged installer and no bundled market data.

## Related

- [Research Workflow Skills - Academic Research Setup](/hermes/skills/catalog/research-workflow-skills-setup)
- [Marketing Skills - AI Agent Marketing Suite Setup](/hermes/skills/catalog/syntax-syndicate-marketing-setup)
- [Skills Catalog](/hermes/skills/catalog)
- [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start from a theme and let the skill decompose the chain rather than jumping straight to a ticker.
- Challenge a recommendation by asking the skill to verify whether a company really is a core supplier before trusting it.
- Keep the research boundary in mind: the skill ranks and reasons, but you own the final buy or sell decision.
- Use assets/thesis-template.md when you need a full report with chain position, confirmed facts, missing evidence and invalidation conditions.
- Copy only SKILL.md, LICENSE, references, assets, examples and agents into the runtime directory; leave the README and scripts/validate_skill.py behind.
- When upgrading, move the old serenity-skill directory out of the search path first so a stale copy does not double-load.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
