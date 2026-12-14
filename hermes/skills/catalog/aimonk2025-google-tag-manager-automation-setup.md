---
title: "Google Tag Manager Automation - Setup Guide"
description: "Setup guide for aimonk2025/google-tag-manager-automation: 1.2K combined installs across 11 indexed listings; GTM setup, audit and reporting."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aimonk2025-google-tag-manager-automation-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "google tag manager", "gtm", "analytics"]
---

# Google Tag Manager Automation - Setup Guide

**Source:** [aimonk2025/google-tag-manager-automation](https://www.skills.sh/aimonk2025/google-tag-manager-automation) via skills.sh - 1.2K combined installs across 11 indexed listings; first seen December 2026 (Dec 13, 2026 evening sweep)

**GitHub:** 9 stars, no LICENSE file, `main` branch, last pushed 2026-10-27. Eleven skills live under `skills/<name>/SKILL.md` with shared references and templates.

**Category:** Marketing analytics (Google Tag Manager setup and audit)

**Quality Tier:** 🟡 Yellow. 11 of 11 sampled skills, 3 scanners each: 32 Pass, 1 Warn, 0 Fail.

aimonk2025/google-tag-manager-automation is a GTM automation toolkit for Claude Code that packages the analytics implementation lifecycle into eleven specialized skills. The skills run from first audit through production reporting, with utility skills for quickstart previews, pipeline status, fix guides and container diffing. Most output is machine-readable (audit-report.json, gtm-tracking-plan.json, gtm-implementation-log.json), so state passes cleanly from one skill to the next.

Each skill declares its own trigger phrases, so a coding agent loads the right stage automatically when the task touches tracking. That lets a Hermes agent run the same sequence, audit to reporting, and enforce one consistent naming convention and event taxonomy across a codebase instead of re-litigating it in review.

## Installation

Install all skills:

```bash
npx skills add aimonk2025/google-tag-manager-automation
```

Or install specific skills only:

```bash
npx skills add aimonk2025/google-tag-manager-automation --skill gtm-analytics-audit gtm-strategy
```

List available skills before installing:

```bash
npx skills add aimonk2025/google-tag-manager-automation --list
```

Skills are installed into your `~/.claude/skills/` directory and available across all projects. To install manually, clone the repo and copy the skills directory into your agent's skills folder:

```bash
git clone https://github.com/aimonk2025/google-tag-manager-automation.git
cp -r google-tag-manager-automation/skills/* ~/.claude/skills/
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| gtm-implementation | 163 | Implements complete GTM tracking: dataLayer events in code plus variables, triggers and tags via API. |
| gtm-analytics-audit | 154 | Scans HTML/JSX/TSX/Vue for clickable elements and assesses analytics readiness before implementing tracking. |
| gtm-testing | 135 | Validates tracking across Playwright headless tests, browser console, GTM Preview mode and GA4 DebugView. |
| gtm-setup | 119 | Automates GTM API setup: googleapis install, OAuth credential creation, token management and prerequisites validation. |
| gtm-strategy | 110 | Plans tracking strategy with product manager expertise: maps business goals to events and creates tracking plans. |
| gtm-reporting | 105 | Generates implementation docs, GA4 report configurations, audience definitions and stakeholder summaries. |
| gtm-dom-standardization | 90 | Standardizes click-related IDs and CSS classes across the codebase for clean analytics tracking. |
| gtm-diff | 83 | Compares the live GTM container against the last known state to surface manual changes. |
| gtm-quickstart | 80 | Runs audit and strategy back to back and outputs the top 5 tracking opportunities. |
| gtm-fix-guide | 79 | Turns failed GTM test results into plain-English, step-by-step fix instructions. |
| gtm-status | 75 | Shows which pipeline skills have run, current coverage and the recommended next step. |

All 11 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

Google Tag Manager automation is usually a hand-rolled, error-prone sequence: scan the site, name the tracking IDs, define events, configure the container, test, then document. This suite turns that sequence into eleven skills that each own one stage, so a Hermes agent can run the whole audit-to-reporting lifecycle without improvising naming conventions or dataLayer payloads. The output files are the shared contract: audit-report.json feeds strategy, gtm-tracking-plan.json feeds implementation, and gtm-implementation-log.json feeds gtm-diff, so state survives across skill invocations instead of living in conversation memory. Two utility skills, gtm-quickstart and gtm-status, give a fast preview and a progress check without side effects, which matters when an agent picks up a half-finished project. The correctness payoff is consistency: standardized cta_* and js-track classes, a versioned container, and four-tier testing all reduce the chance that tracking silently breaks after a deploy.

## Usage

| You say | What happens |
|---|---|
| "Show me my top tracking opportunities" | gtm-quickstart runs audit and strategy and lists the top 5 opportunities with rationale and effort. |
| "Audit my site for tracking" | gtm-analytics-audit scans for clickable elements and assesses analytics readiness. |
| "Implement the tracking plan" | gtm-implementation adds dataLayer events and creates GTM variables, triggers and tags via API. |
| "Test my GTM events" | gtm-testing runs Playwright headless tests, then browser console, Preview and DebugView tiers. |
| "What changed in my container?" | gtm-diff compares the live container against the implementation log. |
| "My tests failed, what do I fix?" | gtm-fix-guide turns failing results into plain-English fix steps. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/aimonk2025/google-tag-manager-automation/main/skills/gtm-analytics-audit/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| gtm-implementation | Pass | Pass | Pass |
| gtm-analytics-audit | Pass | Pass | Pass |
| gtm-testing | Pass | Pass | Pass |
| gtm-setup | Pass | Pass | Pass |
| gtm-strategy | Pass | Pass | Pass |
| gtm-reporting | Pass | Pass | Pass |
| gtm-dom-standardization | Pass | Pass | Pass |
| gtm-diff | Pass | Pass | Pass |
| gtm-quickstart | Pass | Warn | Pass |
| gtm-fix-guide | Pass | Pass | Pass |
| gtm-status | Pass | Pass | Pass |

The sample covers 11 of the 11 indexed listings.

## Limitations

- Snapshot data, verified Dec 13, 2026: 1,193 combined installs across 11 indexed listings; 9 GitHub stars; no LICENSE file; last pushed 2026-10-27. Counts drift over time.
- The repo carries no LICENSE file even though the README states MIT; confirm licensing with the author before commercial use.
- The API-based skills (gtm-setup, gtm-implementation) require a Google Cloud project with the Tag Manager API enabled plus OAuth credentials.
- Shopify and WordPress custom themes get partial support: the DOM standardization and implementation skills expect JSX/TSX syntax and need manual adaptation for PHP/Liquid.
- Skills do not share context automatically; each starts fresh and passes state through output files like audit-report.json and gtm-tracking-plan.json.

## Related

- [SEO Skills - Search Console, Audit and AI Visibility Setup](/hermes/skills/catalog/iannuttall-seo-skills-setup)
- [GEO Skills - AI Visibility Audit and Fix Suite Setup](/hermes/skills/catalog/cognitic-labs-geoskills-setup)
- [Claude SEO AI - GEO and AEO Audit Toolkit Setup](/hermes/skills/catalog/soyenriquerocha-claude-seo-ai-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with gtm-quickstart to see the top 5 tracking opportunities before committing to the full pipeline.
- Run the core pipeline in order: audit, standardization, strategy, setup, implementation, testing, reporting; each output feeds the next.
- Use gtm-diff after every implementation run to catch manual edits made in the GTM UI.
- Add gtm-token.json and gtm-credentials.json to .gitignore as soon as gtm-setup writes them.
- Use gtm-status when returning to a half-finished project to see what is done and what comes next.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
