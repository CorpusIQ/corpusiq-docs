---
title: "Dexter - Autonomous Financial Research Agent Setup"
description: "virattt/dexter: 0.2K combined installs across 3 listings; a financial research agent with DCF valuation, X sentiment and memo-writing skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/virattt-dexter-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "financial research", "valuation", "equity research"]
---

# Dexter - Setup Guide

**Source:** [virattt/dexter](https://www.skills.sh/virattt/dexter) via skills.sh - 0.2K combined installs across 3 indexed listings; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 28,118 stars, no LICENSE file, main branch, last pushed 2026-09-23, skills under src/skills/<name>/SKILL.md inside a TypeScript agent, 239 files.
**Category:** Autonomous financial research (task planning, live market data, DCF valuation, X sentiment and investment memos)
**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 7 Pass, 2 Warn, 0 Fail.

Dexter is an autonomous financial research agent that thinks, plans and learns as it works, built specifically for financial research rather than general coding. It decomposes a complex query into structured research steps, gathers live market data, self-validates and refines until it has a confident, data-backed answer, with built-in loop detection and step limits.

Three skills ship inside the TypeScript agent under src/skills/: discounted cash flow valuation, X/Twitter sentiment research and investment memo writing. The README states MIT but the repository carries no LICENSE file, and the project is presented for educational and informational use rather than real trading.

## Installation

Clone the repository, install dependencies with Bun, and configure the API keys:

```bash
git clone https://github.com/virattt/dexter.git
cd dexter
bun install
cp env.example .env
# edit .env and add your API keys (OpenAI, Financial Datasets, optional Exa)
```

Run the agent interactively with `bun start` (or `bun dev` for watch mode). The README carries no npx skills add command; the skills.sh listing command is `npx skills add virattt/dexter`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| dcf-valuation | 113 | Discounted cash flow (DCF) valuation to estimate intrinsic value per share, with sensitivity analysis. |
| x-research | 42 | X/Twitter public sentiment research for market sentiment, expert opinions and breaking news. |
| write-memo | 11 | Draft a professional investment memo (HTML) for a long or short equity idea. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Dexter demonstrates the financial-research loop an agent should follow: turn a vague question into an explicit plan, run it against live data, check the work and refine. The valuation skill encodes the eight-step DCF checklist (gather data, estimate WACC, project cash flows, terminal value, sensitivity analysis) so an agent produces a defensible intrinsic value instead of a headline number.

The x-research skill grounds a thesis in what the market is actually saying, and write-memo forces the output into the structure a hedge fund analyst would present to a portfolio manager. For a Hermes agent, the trio is a reusable pattern: quantify, sentiment-check, then write up with caveats.

The repository is also a large TypeScript agent with subagent, memory, permission and scheduling subsystems, but the skills themselves are self-contained SKILL.md files an agent can reuse.

## Usage

| You say | What happens |
|---|---|
| "What is AAPL worth?" | Loads dcf-valuation and runs the DCF workflow to estimate intrinsic value per share. |
| "What are people saying about this stock on X?" | Loads x-research and pulls real-time sentiment and expert opinion. |
| "Write up a thesis on this ticker" | Loads write-memo and drafts a one-page HTML investment memo. |
| "Is this stock over or undervalued?" | Loads dcf-valuation and compares the current price to fundamental value. |
| "Pitch this short idea to the team" | Loads write-memo and formats the short thesis as a memo. |
| "Check market sentiment on the sector" | Loads x-research and scans X for community discourse and breaking news. |

## Verification

Confirm two skill files exist on the main branch before using them:

```bash
curl -fsSL https://raw.githubusercontent.com/virattt/dexter/main/src/skills/dcf/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/virattt/dexter/main/src/skills/x-research/SKILL.md | head -8
```

The dcf-valuation listing lives at src/skills/dcf/SKILL.md (the directory is dcf, the skill's internal name is dcf-valuation), so confirm the path before wiring it up.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| dcf-valuation | Pass | Pass | Pass |
| x-research | Pass | Pass | Warn |
| write-memo | Pass | Pass | Warn |

The sample covers all 3 indexed listings, with 7 Pass, 2 Warn and 0 Fail across the three scanners. The two Warn cells are Snyk on x-research and write-memo; Gen Agent Trust Hub and Socket pass every sampled skill.

## Limitations

- Snapshot data, verified 2026-12-30: 166 combined installs across 3 indexed listings; 28,118 GitHub stars; no LICENSE file; last pushed 2026-09-23. Counts drift over time.
- The repository carries no LICENSE file even though the README states MIT, so treat the license status as uncertain before reuse.
- The project is educational, entertainment and informational only, not financial advice; outputs may be incorrect, incomplete or out of date, and it is not intended for real trading.
- The dcf-valuation listing maps to the src/skills/dcf/ directory, so the indexed name and the on-disk directory differ.
- Running the agent needs an OpenAI key and a Financial Datasets API key, with an optional Exa key for web search; Bun is required.

## Related

- [GPT Researcher - Autonomous Deep Research Agent Setup](/hermes/skills/catalog/gpt-researcher-setup)
- [Valyu Search Skills - Web Search and Research APIs](/hermes/skills/catalog/valyuai-skills-setup)
- [Octagon Finance Skills - Market Data and Analyst Workflows](/hermes/skills/catalog/octagon-finance-skills-setup)
- [AlterLab Academic Skills - Research to Submission](/hermes/skills/catalog/alterlab-academic-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pair dcf-valuation with x-research: quantify the intrinsic value, then check whether the market narrative supports or fights it.
- Always run the sensitivity analysis step in the DCF workflow before trusting a fair value number.
- Treat write-memo output as a working thesis, not a recommendation; the README is explicit that the project is informational only.
- Reuse the three SKILL.md files directly rather than running the full agent if you only need the valuation, sentiment or memo pattern.
- Keep an Exa API key configured for web search, or the agent falls back to Tavily.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
