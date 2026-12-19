---
title: "ThinkingAI Scenario Skills - Data Analytics Suite Setup"
description: "thinkingaiagenticengine/scenario-skills: 4.0K combined installs across 79 listings; ThinkingData analytics and game-ops scenario skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/thinkingaiagenticengine-scenario-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "analytics", "game operations", "data analysis", "retention"]
---

# ThinkingAI Scenario Skills - Setup Guide

**Source:** [thinkingaiagenticengine/scenario-skills](https://www.skills.sh/thinkingaiagenticengine/scenario-skills) via skills.sh - 4.0K combined installs across 79 indexed listings; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 7 stars, no LICENSE file, `release/6.1` branch, last pushed 2026-12-17, 79 skills under `skills/` organized by business category (acquisition, analysis-guides, automation, data-troubleshooting, forecasting, game-operations, monetization, performance, retention, user-insight) with a `catalog.json` index (738 files).
**Category:** Data analytics and game operations
**Quality Tier:** 🟡 Yellow. 20 of 79 sampled skills, 3 scanners each: 54 Pass, 6 Warn, 0 Fail.

ThinkingAI Scenario Skills is a curated collection of ThinkingData and ThinkingEngine (TE) scenario skills for coding agents, organized by business category and product version. The repo ships 79 skills across acquisition, analysis guides, automation, data troubleshooting, forecasting, game operations, monetization, performance, retention and user insight, each with its own SKILL.md, i18n and meta files plus reference docs and helper scripts.

The skills target product and game-operations analysts: they turn "why did this funnel convert badly" or "is our game economy balanced" into a scripted workflow that queries the AE (AgenticEngine) platform and produces a structured report. The installer groups skills by category and supports a release-line pin (release/6.1).

## Installation

The README installs via `npx skills` with an interactive category picker:

```bash
npx skills@latest add ThinkingAIAgenticEngine/scenario-skills
```

Pin a release line:

```bash
npx skills@latest add "ThinkingAIAgenticEngine/scenario-skills#release/6.1"
```

List without installing, or install selected skills:

```bash
npx skills@latest add ThinkingAIAgenticEngine/scenario-skills --list
npx skills@latest add ThinkingAIAgenticEngine/scenario-skills --skill <skill-name>
```

The README warns not to pass `-y` or `--all` when you want the interactive category picker, and automation must pass `--skill` explicitly to avoid installing every skill.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| analysis-scope-alignment | 66 | Explaining and aligning the scope of dashboards, reports, queries, SQL, tags, cohorts and virtual attributes. |
| generate-sql | 64 | Writing Trino SQL from requirements and system data specs, then running it via `ae-cli analysis adhoc run`. |
| funnel-misconceptions | 64 | Diagnosing funnel counting rules and troubleshooting funnel or conversion-rate anomalies. |
| te-model-selector | 63 | Recommending the right AE analysis model from 12 and generating its configuration with field mapping. |
| system-field-reference | 62 | Exposing system preset fields to frontend analysis models via virtual properties. |
| channel-quality-analysis | 62 | Scoring game channels on CPI, retention, payment, LTV and ROI with budget optimization. |
| ad-delivery-analysis | 62 | Campaign performance across channel efficiency, funnels, attribution, retention quality and ROI. |
| dashboard-no-data-troubleshooting | 62 | Investigating dashboards that show no data, all zeros or abnormal drops. |
| data-inconsistency-debug | 61 | Comparing models, definitions, filters and configs to locate report discrepancies. |
| payment-attribution-analysis | 61 | Breaking payment drivers into Revenue = Active x Rate x ARPPU to attribute changes. |
| single-user-inspector | 60 | Querying one user's profile, behavior events, payments and game progress, and diagnosing churn. |
| ltv-analysis | 60 | LTV calculation, monitoring dashboards and cross-dimension optimization. |
| game-economy-balance | 60 | Diagnosing game economy imbalance from production-consumption ratios down to source attribution. |
| game-activity-evaluation | 60 | Evaluating game activity ROI across growth, retention and payment. |
| first-purchase-analysis | 60 | First-purchase funnel, channel segmentation and activity optimization. |
| user-tag-system-designer | 59 | Designing hierarchical user tag systems with business definitions and calculation logic. |
| repeat-purchase-analysis | 59 | Repeat-purchase behavior for subscriptions, memberships and e-commerce. |
| pricing-evaluation | 59 | Pricing rationality via conversion, competitor and willingness-to-pay analysis. |
| payment-funnel-analysis | 59 | Payment conversion funnels, tracking config and A/B-driven optimization. |
| journey-intent-parser | 59 | Parsing journey-canvas descriptions into structured intent JSON for node orchestration. |
| gift-pack-penetration-analysis | 59 | Gift-pack penetration funnels, tier segmentation and timing strategies. |

The remaining 58 indexed listings range from 6 to 58 installs.

## Why This Matters for Hermes Agents

Data teams spend most of their time re-deriving the same definitions. ThinkingAI's scenario skills turn a business question into a scripted pipeline: align the scope, pick the model, query the platform, validate the output and write a report with a reproducible rule set. For an agent wired into the ThinkingEngine platform, that is the difference between "write me some SQL" and a defensible, repeatable analysis.

The suite is unusually deep on game operations, with dedicated skills for economy balance, economy inspection, level churn, PvP winrate, activity evaluation, puzzle IAA analytics and first-day test reports. That specificity means the agent routes to a purpose-built workflow instead of improvising one.

Many skills ship executable helpers and validation scripts (preflight checks, report generators, scorecard query scripts), so the agent can run the same gates a human analyst would. The installer's category picker and release pin also make it easy to install a subset and keep it versioned.

## Usage

| You say | What happens |
|---|---|
| "Which AE model should I use for LTV?" | te-model-selector recommends a model and generates its configuration. |
| "Why is my funnel conversion count wrong?" | funnel-misconceptions diagnoses funnel counting rules and pitfalls. |
| "This dashboard shows no data" | dashboard-no-data-troubleshooting checks config, spot-checks a report and verifies the event source. |
| "Is our game economy balanced?" | game-economy-balance diagnoses production-consumption imbalance and proposes interventions. |
| "Why did this user churn?" | single-user-inspector pulls the user's profile, events, payments and progress. |
| "Attribute this revenue drop" | payment-attribution-analysis breaks Revenue into Active x Rate x ARPPU and isolates the driver. |
| "Design our user tag system" | user-tag-system-designer defines tags, calculation logic and value tiers from tracking data. |

## Verification

Confirm a skill file exists on the `release/6.1` branch before installing (this is the one listed skill whose description is not in the repo README):

```bash
curl -fsSL https://raw.githubusercontent.com/ThinkingAIAgenticEngine/scenario-skills/release/6.1/skills/monetization/gift-pack-penetration-analysis/SKILL.md | head -20
```

Then run `npx skills@latest add ThinkingAIAgenticEngine/scenario-skills --list` to confirm the roster before a full install. Note the default branch is `release/6.1`, not `main`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| analysis-scope-alignment | Pass | Pass | Pass |
| generate-sql | Pass | Pass | Pass |
| funnel-misconceptions | Pass | Pass | Pass |
| te-model-selector | Pass | Pass | Pass |
| system-field-reference | Pass | Pass | Pass |
| channel-quality-analysis | Pass | Pass | Pass |
| ad-delivery-analysis | Pass | Pass | Pass |
| dashboard-no-data-troubleshooting | Pass | Pass | Pass |
| data-inconsistency-debug | Pass | Pass | Pass |
| payment-attribution-analysis | Pass | Pass | Pass |
| single-user-inspector | Pass | Pass | Warn |
| ltv-analysis | Pass | Pass | Warn |
| game-economy-balance | Pass | Pass | Pass |
| game-activity-evaluation | Pass | Pass | Warn |
| first-purchase-analysis | Pass | Pass | Pass |
| user-tag-system-designer | Pass | Pass | Warn |
| repeat-purchase-analysis | Pass | Pass | Pass |
| pricing-evaluation | Pass | Pass | Warn |
| payment-funnel-analysis | Pass | Pass | Pass |
| journey-intent-parser | Pass | Pass | Warn |

The sample covers 20 of 79 indexed listings. Every sampled skill passes the Gen Agent Trust Hub and Socket; six carry a Warn on Snyk and none carries a Fail. The remaining 59 listings were not sampled and have no verdicts recorded on skills.sh.

## Limitations

- Snapshot data, verified 2026-12-19: 3,991 combined installs across 79 indexed listings; 7 GitHub stars; no LICENSE file; last pushed 2026-12-17. Counts drift over time.
- Only 20 of 79 listings have skills.sh verdicts; the other 59 have not been sampled.
- The default branch is `release/6.1`, not `main`; keep the release pin in install and raw URLs.
- The install index outruns the documentation: most skills carry install counts but have no per-skill description in the repo README.
- Skills are tied to the ThinkingData/ThinkingEngine platform and its AE CLI, so they are not useful without platform access.
- No LICENSE file is present in the tree.

## Related

- [Data Analytics Skills - 31-Skill Analyst Suite Setup](/hermes/skills/catalog/data-analytics-skills-setup)
- [Shiplight Agent Skills - Test Automation Review Setup](/hermes/skills/catalog/shiplightai-agent-skills-setup)
- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [Purrfold Scaffold - Frontend App Generation Skills](/hermes/skills/catalog/c3sc0-scaffold-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use `--list` first to see the roster, then install one category or a few `--skill` names.
- Pin the release line with the `#release/6.1` suffix to stay on a known version.
- Prefer te-model-selector before writing custom SQL so the analysis lands in the right AE model.
- Run the skill's own validation and preflight scripts when present; many ship them.
- Keep the interactive picker (no `-y`/`--all`) for manual installs, and pass `--skill` explicitly in automation.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
