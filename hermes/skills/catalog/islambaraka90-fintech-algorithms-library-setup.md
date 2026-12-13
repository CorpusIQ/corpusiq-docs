---
title: "Fintech Algorithms - Quantitative Finance Library Setup"
description: "Setup guide for islambaraka90/fintech-algorithms-library: 3.1K combined installs across 1 indexed listing; a zero-dependency TypeScript quant library."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/islambaraka90-fintech-algorithms-library-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "quantitative finance", "typescript", "market data"]
---

# Fintech Algorithms - Setup Guide

**Source:** [islambaraka90/fintech-algorithms-library](https://www.skills.sh/islambaraka90/fintech-algorithms-library) via skills.sh - 3.1K combined installs across 1 indexed listing; first seen December 2026 (Dec 13, 2026 morning sweep)

**GitHub:** 5 stars, MIT license, `main` branch, last pushed 2026-09-22. The single agent skill lives at `skills/fintech-algorithms/SKILL.md`, with reference files under `skills/fintech-algorithms/references/` and an offline lookup script at `skills/fintech-algorithms/scripts/lookup.mjs`.

**Category:** Quantitative finance and market-data algorithms (TypeScript library with an agent skill)

**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

islambaraka90/fintech-algorithms-library is a single-purpose reference library: 675 provider-agnostic, zero-dependency TypeScript implementations of the algorithms behind market data, statistical and financial-mathematics foundations, technical indicators, chart patterns, corporate actions, index construction, market breadth, microstructure, fundamental valuation, credit risk and model validation. Each algorithm ships as a plain function in `src/<topic>/<algorithm>/impl.ts`, importable directly from the npm package.

The repo also carries one agent skill, fintech-algorithms, that an agent loads on demand to look up the correct import path, parameters and result field names instead of guessing them. The skill ships in the repo and inside the npm tarball, version-matched to the docs it reads.

## Installation

Install the TypeScript library, then the agent skill:

```bash
# Install the library
npm install fintech-algorithms

# Install the agent skill (Agent Skills format; Claude Code, Codex, Cursor and others)
npx skills add IslamBaraka90/Fintech-Algorithms-Library
```

After the skill is installed, its offline lookup script answers from the installed docs.json:

```bash
node <skill-dir>/scripts/lookup.mjs show rsi
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| fintech-algorithms | 3,117 | Compute market-data, trading and quantitative analytics: statistical and financial-math foundations, technical indicators (RSI, MACD, moving averages, Bollinger Bands, ATR, OBV, Stochastic), candlestick and chart patterns, market breadth, bar construction from tick data, OHLC validation and cleaning, corporate actions, index and benchmark construction, market microstructure, matching engines, execution and TCA, credit risk, portfolio construction and model validation, as zero-dependency TypeScript functions. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The dominant failure mode when a model does quantitative work is not refusal but a confident wrong number: a plausible import path, a plausible parameter, or a plausible field name that does not exist. This skill replaces every one of those guesses with a lookup, and it carries routing rules for every topic, the five input shapes with executed examples, data-ingestion patterns for wiring up a market-data provider, and the failure modes that do not throw. For a Hermes agent doing financial or market-data analysis, that means statistics, indicators, chart patterns, corporate actions and portfolio math that are correct rather than approximated. The library is zero-dependency and provider-agnostic, so an agent can vendor the functions into any TypeScript pipeline without pulling a stack. The npm package and the docs site share the same subpath as the documentation URL, so the skill can point an agent at the exact import path it needs.

## Usage

| You say | What happens |
|---|---|
| "Compute RSI for this price series" | The skill looks up the RSI import path, parameters, warm-up and worked example so the agent calls the right function. |
| "Adjust these prices for a 2-for-1 split" | The agent uses the backward-split-adjustment function to divide pre-split prices and multiply volumes. |
| "Calculate an EMA" | The agent calls calculateEma and reads back the null-marked warm-up observations correctly. |
| "What are the import paths for corporate actions?" | The skill routes to the corporate-actions topic and returns the exact subpaths. |
| "Wire up a market-data provider" | The agent follows the ingestion patterns in the skill references to connect a provider. |
| "Validate my model scores" | The agent uses ROC/AUC, Brier and calibration checks from the classifier-validation set. |

## Verification

Confirm the library and skill landed, then review the shipped SKILL.md on `main` before relying on it (returns 200):

```bash
ls node_modules/fintech-algorithms/skills/fintech-algorithms/SKILL.md
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/IslamBaraka90/Fintech-Algorithms-Library/main/skills/fintech-algorithms/SKILL.md
node node_modules/fintech-algorithms/skills/fintech-algorithms/scripts/lookup.mjs show rsi
```

## Security

skills.sh verdicts for sampled skills (verified Dec 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| fintech-algorithms | Pass | Pass | Warn |

## Limitations

- Snapshot data, verified Dec 13, 2026: 3,117 combined installs across 1 indexed listing; 5 GitHub stars; MIT; last pushed 2026-09-22. Counts drift over time.
- The single skill's Snyk verdict is Warn; re-check the skills.sh security page before production use.
- The repo README describes 675 algorithms while the skill's own SKILL.md says 717; the two counts do not reconcile, so treat the lower figure as the safe headline.
- The library is TypeScript-only and provider-agnostic; it supplies the algorithms that process market data, not the market data itself.
- This is a small, lightly maintained project (5 stars, last pushed September 2026); verify it against your requirements before depending on it.

## Related

- [AI Research Skills - 100-Skill ML Research Library Setup](/hermes/skills/catalog/ai-research-skills-setup)
- [Gohypergiant Agent Skills - Engineering Collection](/hermes/skills/catalog/agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the agent skill before asking any model to use the library; a wrong import path or field name is the dominant failure mode across several hundred algorithms.
- Use the offline lookup script (node .../scripts/lookup.mjs show <algorithm>) to confirm a signature before writing code.
- The documentation URL and the import path are the same string: swap https://docs.thefintechbuilder.com/ for fintech-algorithms/ to get the import.
- Docs rebuild from docs.json on main and do not wait for a release; check version.json to confirm the docs and the npm version agree.
- Pass plain arrays in and expect plain arrays out, with null marking warm-up observations for indicators such as EMA.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
