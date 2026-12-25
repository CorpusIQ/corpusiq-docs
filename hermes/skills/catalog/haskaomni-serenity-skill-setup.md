---
title: "Serenity Skills - Equity Research Skill Suite Setup"
description: "haskaomni/serenity-skill: 0.4K combined installs across 6 listings; Codex equity research skills for valuation, trend health and stock memos."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/haskaomni-serenity-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "equity research", "valuation", "stock analysis"]
---

# Serenity Skills - Setup Guide

**Source:** [haskaomni/serenity-skill](https://www.skills.sh/haskaomni/serenity-skill) via skills.sh - 0.4K combined installs across 6 indexed listings; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 632 stars, MIT license, `main` branch, last pushed 2026-07-15, one skill per folder under `skills/<name>/SKILL.md` with an `agents/openai.yaml` and a `references/original-framework.md`, 22 files.
**Category:** Equity research and stock analysis (valuation, trend health, research memos)
**Quality Tier:** 🟡 Yellow. 6 of 6 sampled skills, 3 scanners each: 15 Pass, 3 Warn, 0 Fail.

haskaomni/serenity-skill is a set of six Codex skills for translating market information into testable investment research frameworks. The listings cover news-to-alpha translation, Bayesian intrinsic-growth valuation, trend-health scoring, TAM-adjusted PEG valuation, buy-side equity research memos and Juglar fixed-asset cycle classification.

Each skill ships as an independent Codex skill under `skills/<name>/SKILL.md` with an OpenAI agents config and an original-framework reference. Reports use adaptive Mermaid visualizations and always keep the adjacent markdown table, so the analysis stays complete when a renderer lacks Mermaid support.

## Installation

The README installs by copying skills into the Codex skills folder:

```bash
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -R skills/* "${CODEX_HOME:-$HOME/.codex}/skills/"
```

Install one skill by copying its folder (for example `skills/serenity-alpha`), then invoke it with `$serenity-alpha` and restart Codex if it does not appear. The skills.sh listing command is `npx skills add haskaomni/serenity-skill`, which the README does not carry.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| serenity-alpha | 107 | Translate market-moving news into investable alpha hypotheses. |
| gf-dma-health-index | 80 | Score a stock's valuation and trend health with the GF-DMA Health Index. |
| bayesian-intrinsic-growth-valuation | 77 | Value a company's real 3-5 year growth with a Bayesian model. |
| tam-adj-peg | 75 | Evaluate valuation with TAM-Adj-PEG, adjusting PEG by runway and quality. |
| buy-side-equity-research-memo | 29 | Generate source-backed buy-side equity research memos from a ticker. |
| juglar-cycle-stock-stage | 6 | Classify a company and industry into Juglar fixed-asset cycle stages. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

Equity research is exactly the kind of task where an unguided agent produces plausible but unfalsifiable analysis. These skills force structure: a buy-side memo anchors every claim to SEC filings and IR, the Bayesian valuation separates intrinsic growth from FOMO, and each framework lists falsification conditions so a conclusion can be tested rather than asserted.

The suite is composable. A Hermes agent can translate news into an alpha hypothesis with serenity-alpha, value the runway with tam-adj-peg, score trend health with gf-dma-health-index, place the cycle with juglar-cycle-stock-stage, and wrap it all in a buy-side memo. That is a research workflow, not a single black-box call.

For builders, the value is the explicit method: every skill documents its framework and its original reference, so an agent can cite the reasoning behind a valuation instead of hand-waving.

## Usage

| You say | What happens |
|---|---|
| "Analyze ticker NVDA for me" | Loads buy-side-equity-research-memo and builds a source-backed memo. |
| "Is this growth stock cheap or expensive?" | Loads tam-adj-peg to adjust PEG by TAM runway and quality. |
| "Score this stock's trend health" | Loads gf-dma-health-index with the DMA and estimate-revision score. |
| "Turn this news into an investment idea" | Loads serenity-alpha and maps demand to revenue lines. |
| "Where are we in the capex cycle?" | Loads juglar-cycle-stock-stage with stage probabilities. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/haskaomni/serenity-skill/main/skills/serenity-alpha/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/haskaomni/serenity-skill/main/skills/gf-dma-health-index/SKILL.md | head -8
```

After installing, confirm the copied skill folder is present under the Codex skills directory and restart Codex if a freshly copied skill does not appear.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| serenity-alpha | Pass | Pass | Pass |
| gf-dma-health-index | Pass | Pass | Warn |
| bayesian-intrinsic-growth-valuation | Pass | Pass | Pass |
| tam-adj-peg | Pass | Pass | Warn |
| buy-side-equity-research-memo | Pass | Pass | Warn |
| juglar-cycle-stock-stage | Pass | Pass | Pass |

The sample covers all 6 of 6 indexed listings, with 15 Pass, 3 Warn and 0 Fail across the three scanners. The Warn cells sit in gf-dma-health-index, tam-adj-peg and buy-side-equity-research-memo (all Snyk).

## Limitations

- Snapshot data, verified 2026-12-25: 374 combined installs across 6 indexed listings; 632 GitHub stars; MIT; last pushed 2026-07-15. Counts drift over time.
- Install is a manual copy into the Codex skills folder; the README carries no npx skills add command.
- The skills are research frameworks, not financial advice; the README frames position posture conditionally.
- The skills target Codex with `$`-prefixed invocation and OpenAI agents configs, so other agents may need the SKILL.md files copied directly.

## Related

- [Serenity Skill - Supply Chain Stock Research Setup](/hermes/skills/catalog/serenity-skill-setup)
- [Awesome Finance Skills - Market Analysis Pack](/hermes/skills/catalog/awesome-finance-skills-setup)
- [browser-act - Record-and-Replay Browser Automation](/hermes/skills/catalog/browser-act-setup)
- [Claude for Financial Services CN - A-Share Analyst Suite](/hermes/skills/catalog/claude-for-financial-services-cn-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with buy-side-equity-research-memo for a full memo, then cross-check with the other five lenses.
- Keep the Mermaid diagrams but rely on the adjacent tables for renderers without Mermaid support.
- Copy one skill at a time and restart Codex if a freshly copied skill does not appear.
- Provide a ticker and current news to get the most out of serenity-alpha's news-to-alpha path.
- Treat outputs as research frameworks with falsification points, not personalized investment advice.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
