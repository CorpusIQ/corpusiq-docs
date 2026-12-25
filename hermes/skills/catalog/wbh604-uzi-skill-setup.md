---
title: "UZI Skill - Stock Deep Analysis Setup"
description: "wbh604/uzi-skill: 0.9K combined installs across 5 listings; A-share, HK and US stock deep analysis with a 66-investor panel, free data sources."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/wbh604-uzi-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "stock analysis", "quant", "a-shares"]
---

# UZI Skill - Setup Guide

**Source:** [wbh604/uzi-skill](https://www.skills.sh/wbh604/uzi-skill) via skills.sh - 0.9K combined installs across 5 indexed listings; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 7,869 stars, MIT license, `main` branch, last pushed 2026-12-21, four skills under `skills/` plus a root SKILL.md backed by a large Python pipeline, 518 files.
**Category:** Stock analysis and quantitative research (A-shares, Hong Kong, US equities)
**Quality Tier:** 🟠 Orange. 5 of 5 sampled skills, 3 scanners each: 9 Pass, 3 Warn, 3 Fail.

wbh604/uzi-skill (UZI) is a Chinese-language stock deep analysis engine for A-shares, Hong Kong and US equities. Give it a ticker and an agent runs 22 data dimensions, applies 22 institutional methods and convenes a 66-investor panel across nine schools, then writes a self-contained HTML report in the style of a Bloomberg note.

The suite runs on free data sources with no API key. Its pipeline separates data collection (scripts) from analysis (agent role-play), and a mechanical self-review gate refuses to emit a report when a critical check fails. The README is maintained in Chinese with English and Japanese translations, and it warns explicitly that scores are rule-engine simulations, not investment advice.

## Installation

The repository README carries no `npx skills add` line; the skills.sh listing command is `npx skills add wbh604/uzi-skill`. The README installs through plugin marketplaces or a direct CLI instead.

Claude Code:

```text
/plugin marketplace add wbh604/UZI-Skill
/plugin install stock-deep-analyzer@uzi-skill
```

Gemini CLI and Cursor:

```bash
gemini extensions install https://github.com/wbh604/UZI-Skill
```

```text
/add-plugin stock-deep-analyzer
```

Hermes (the README notes that `hermes skills install` is blocked by a Skills Guard false positive, so it ships a one-line script):

```bash
curl -fsSL https://raw.githubusercontent.com/wbh604/UZI-Skill/main/install-hermes.sh | bash
```

Direct CLI:

```bash
git clone https://github.com/wbh604/UZI-Skill.git && cd UZI-Skill && pip install -r requirements.txt && python run.py 600519
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| deep-analysis | 210 | The main stock-analysis skill: 22 data dimensions, 22 institutional methods and a 66-investor panel producing a self-contained HTML report. |
| investor-panel | 185 | The 66-investor jury across nine schools scoring a stock; run alone with the panel-only command. |
| trap-detector | 178 | Pig-butchering scheme detector: scans 8 signals and returns a risk rating when a tip looks like a scam. |
| lhb-analyzer | 178 | Dragon-Tiger list analyzer: identifies hot-money seats and institutional-vs-hot-money contests on the daily limit list. |
| uzi | 146 | The umbrella skill that installs the suite and drives analysis for A-share, HK and US tickers. |

No indexed listings fall below the cutoff; all 5 appear above.

## Why This Matters for Hermes Agents

Stock analysis is exactly the kind of job where a generic agent invents numbers, so this suite pins every step to collected data and refuses to guess. The pipeline collects 22 dimensions from free sources, the agent role-plays 66 investor personas against their own quantitative rules, and a mechanical self-review gate blocks the report when a critical check fails.

Builders get two things worth copying: a hard separation between scripted data work and agent judgment, and a gate that physically refuses to output when coverage or evidence is missing. That is the difference between a chat wrapper and a tool that can say "insufficient data".

For Hermes agents, the suite is a worked example of running a large Python pipeline behind a skill, with per-skill SKILL.md files, persona YAML and a regression test suite. It also ships an install-hermes.sh path because the standard `hermes skills install` is currently blocked by a Skills Guard false positive.

## Usage

| You say | What happens |
|---|---|
| "Analyze 600519" | Runs deep-analysis and returns a full 22-dimension, 66-investor HTML report after 5-8 minutes. |
| "Quick-scan 002217" | Returns a 30-second verdict from the lite depth tier. |
| "Is 002217 a scam" | Runs scan-trap and returns a risk rating from 8 signals. |
| "Who is buying this on the Dragon-Tiger list" | Runs lhb-analyzer and identifies hot-money seats. |
| "Show just the investor votes for 600519" | Runs panel-only and returns the 66-investor panel. |
| "DCF for 600519" | Runs the dcf command and returns a WACC-based valuation with a sensitivity table. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/wbh604/uzi-skill/main/skills/deep-analysis/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/wbh604/uzi-skill/main/skills/investor-panel/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| deep-analysis | Fail | Warn | Fail |
| investor-panel | Pass | Pass | Pass |
| trap-detector | Pass | Pass | Warn |
| lhb-analyzer | Pass | Pass | Pass |
| uzi | Fail | Warn | Pass |

The sample covers all 5 indexed listings, with 9 Pass, 3 Warn and 3 Fail across the three scanners. deep-analysis carries two Fail cells (Gen Agent Trust Hub and Snyk) plus a Warn (Socket); uzi carries a Fail (Gen Agent Trust Hub) and a Warn (Socket).

## Limitations

- Snapshot data, verified 2026-12-24: 897 combined installs across 5 indexed listings; 7,869 GitHub stars; MIT; last pushed 2026-12-21. Counts drift over time.
- The README, SKILL.md and docs are primarily Chinese; README_EN.md and README_JA.md provide translations.
- Scores and commentary are rule-engine simulations of 66 investor personas, not real people's views; the repository states plainly that it is not investment advice.
- Data sources are free with zero API key, but web-search quality varies (the README flags DuckDuckGo Chinese search as occasionally returning irrelevant results).
- The standard `hermes skills install` path is blocked by a Skills Guard false positive, so the repository ships install-hermes.sh as a workaround.

## Related

- [Agentic QE Skills - Test Automation and Quality Engineering](/hermes/skills/catalog/agentic-qe-skills-setup)
- [Allium Skills - Onchain Data Analysis Setup](/hermes/skills/catalog/allium-labs-skills-setup)
- [AMD Skills - ROCm, Ryzen AI and Kernel Authoring](/hermes/skills/catalog/amd-skills-setup)
- [AnyCap Skills - Capability Harness Setup](/hermes/skills/catalog/anycap-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the full `/stock-deep-analyzer:<cmd>` namespace on every command; short names do not always resolve.
- Start with quick-scan (lite) on first install; the pipeline auto-downgrades to lite on a cold cache or when network preflight fails.
- Read `.cache/<ticker>/_review_issues.json` after a run and fix every critical before trusting the report.
- Use `--depth deep` only when you need the Bull-Bear debate and segmental build-up; it takes 15-20 minutes.
- Treat the score as one signal among many; the repository's own FAQ says it is not a buy recommendation.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
