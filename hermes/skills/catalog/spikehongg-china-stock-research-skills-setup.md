---
title: "China A-Share Research Skills - Agent Workflow Setup"
description: "spikehongg/china-stock-research-skills: 1.2K combined installs across 7 listings; source-cited A-share research skills for structured Chinese reports."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/spikehongg-china-stock-research-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "a-share", "equity research", "china stocks"]
---

# China A-Share Research Skills - Setup Guide

**Source:** [spikehongg/china-stock-research-skills](https://www.skills.sh/spikehongg/china-stock-research-skills) via skills.sh - 1.2K combined installs across 7 indexed listings; first seen Dec 26, 2026 (evening sweep)
**GitHub:** 20 stars, MIT license, `main` branch, last pushed 2026-11-06, seven skills each in `skills/<name>/SKILL.md` with shared references, 62 files.
**Category:** A-share and China stock equity research with source citations
**Quality Tier:** 🟡 Yellow. 7 of 7 sampled skills, 3 scanners each: 19 Pass, 2 Warn, 0 Fail.

A seven-skill suite for China A-share equity research, built on public information and designed to return source-cited, structured Chinese reports. One orchestrator skill routes a company deep-dive across six core modules (business decomposition, financial health, industry and moat, risk and catalysts, valuation, business transition), with shared references and overlays loaded only when a company matches the pattern.

Install uses the open skills CLI via bun (`bunx skills add`). The repo's SKILLS.md documents the module map and a typical usage path; install specifics live in INSTALL.md, which is available in both Chinese and English.

## Installation

```bash
bunx skills add spikeHongg/china-stock-research-skills
bunx skills add spikeHongg/china-stock-research-skills --list
```

From a local clone, run `bunx skills add . --list` then `bunx skills add .`. The skills.sh source URL is lowercase `spikehongg`; INSTALL.md spells the owner `spikeHongg`. GitHub treats the path case-insensitively, so both resolve.

After install you should see seven skills. Start with the orchestrator and default all intermediate and final outputs to Simplified Chinese.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| china-stock-research-orchestrator | 297 | Identify A-share analysis patterns, route modules, choose overlays and merge outputs into one source-backed framework. |
| valuation-investment-strategy | 201 | Convert a source-backed view into valuation scenarios and an investment plan with method choice and assumptions. |
| business-decomposition-order-quality | 152 | Analyze segment mix, customers, projects, backlog and order quality into a business-quality and pipeline view. |
| industry-competition-moat | 151 | Assess industry structure, peers, supply-demand and moat strength into a competitive-landscape view. |
| financial-health | 149 | Score earnings quality, working capital, leverage, solvency and impairment into a financial-health scorecard. |
| risk-warning-catalysts | 137 | Build a risk dashboard, catalyst calendar and monitoring thresholds with source links. |
| strategy-business-transition | 136 | Assess business history, transformation path, legacy drag and management strategy. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

This suite solves the two things that matter most in financial research: provenance and process. Every output must include accessible source links, so an agent cannot hand back numbers without showing where they came from. The orchestrator wraps the whole thing in a routing layer that picks modules and overlays by the company's actual business pattern instead of running every lens on every name.

For Hermes agents, it is a clean example of a modular research architecture: one parent skill plus six focused modules plus shared references, with a final output contract that merges module results. That separation keeps each module's prompt small and lets an agent load only the references a given company needs.

The default Simplified-Chinese output makes it a natural fit for CN-market workflows, while the source registry and citation standard keep the research auditable.

## Usage

| You say | What happens |
|---|---|
| "Deep-dive this A-share company" | Loads china-stock-research-orchestrator and returns a source-backed research framework in Chinese. |
| "Score this company's financial health" | Loads financial-health and checks earnings quality, working capital, leverage and impairment. |
| "Map the competitive landscape" | Loads industry-competition-moat and analyzes structure, peers and moat strength. |
| "Set up ongoing risk monitoring" | Loads risk-warning-catalysts and builds a dashboard and catalyst calendar. |
| "Value this business" | Loads valuation-investment-strategy and produces source-backed valuation scenarios. |

## Verification

Confirm the orchestrator skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/spikehongg/china-stock-research-skills/main/skills/china-stock-research-orchestrator/SKILL.md | head -12
```

After installing, run the orchestrator once and confirm it lists the six core modules before relying on a deep-dive.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| china-stock-research-orchestrator | Pass | Pass | Pass |
| valuation-investment-strategy | Pass | Pass | Pass |
| business-decomposition-order-quality | Pass | Pass | Pass |
| industry-competition-moat | Pass | Pass | Warn |
| financial-health | Pass | Pass | Pass |
| risk-warning-catalysts | Pass | Pass | Warn |
| strategy-business-transition | Pass | Pass | Pass |

All 7 indexed listings are sampled, scoring 19 Pass, 2 Warn and 0 Fail across the three scanners. The two Warn cells land on industry-competition-moat and risk-warning-catalysts (Snyk).

## Limitations

- Snapshot data, verified 2026-12-26: 1,223 combined installs across 7 indexed listings; 20 GitHub stars; MIT; last pushed 2026-11-06. Counts drift over time.
- Output defaults to Simplified Chinese, and the research is scoped to China and A-share public-information workflows.
- Built on public information only and is not investment advice; every output must carry source links.
- A small, single-author suite with modest install counts across all seven skills.
- The repo's README.md fetch is intermittently unavailable, so install and module docs live in INSTALL.md and SKILLS.md.

## Related

- [Awesome A-Stock Skills - OpenClaw Market Research Setup](/hermes/skills/catalog/kirkluokun-awesome-a-stock-openclawskills-setup)
- [Serenity Skills - Equity Research Skill Suite Setup](/hermes/skills/catalog/haskaomni-serenity-skill-setup)
- [UZI Skill - Stock Deep Analysis Setup](/hermes/skills/catalog/wbh604-uzi-skill-setup)
- [Claude for Financial Services CN - A-Share Analyst Suite](/hermes/skills/catalog/claude-for-financial-services-cn-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with the orchestrator and let it route; do not run every module on every company.
- Load the shared references first (source-registry, citation-standard, language-output-standard) so citations stay consistent.
- Load overlays only when the company clearly matches the pattern, such as asset-heavy ramp or IDC exposure.
- Keep all outputs in Simplified Chinese to match the suite default and the language-output-standard reference.
- Treat the source links as mandatory; a research output without them is incomplete.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
