---
title: "Lovrabet CLI - Runtime Business Operation Skills Setup"
description: "lovrabet/lovrabet-cli: 0.2K combined installs across 2 listings; runtime CLI skills for operating the Lovrabet enterprise business platform."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lovrabet-lovrabet-cli-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "cli", "business operations", "data"]
---

# Lovrabet CLI - Setup Guide

**Source:** [lovrabet/lovrabet-cli](https://www.skills.sh/lovrabet/lovrabet-cli) via skills.sh - 0.2K combined installs across 2 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 3 stars, Apache-2.0 license, `main` branch, last pushed 2026-11-24, skills under `skills/<name>/SKILL.md` with reference and guide files, 46 files.
**Category:** Enterprise business platform CLI skills (data query, SQL, backend functions, approvals, OCR)
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 1 Warn, 1 Fail.

lovrabet/lovrabet-cli is the public entry point for the Lovrabet (Yuntu) runtime, an enterprise AI-native business system platform. The lovrabet command bundles the application directory, datasets, data operations, SQL, backend functions and diagnostics of an existing business system into stable commands an AI agent can call.

The two indexed skills are the main lovrabet runtime skill (a large Chinese-language skill covering the full CLI) and lovrabet-report-generation (daily, weekly and summary reports). The README and skill descriptions are written in Chinese; this guide summarizes them in English.

## Installation

```bash
npm install -g @lovrabet/lovrabet-cli@latest
lovrabet cli-skill install
```

The first installs the CLI; the second installs the matching built-in skill from the CLI package. Run `lovrabet doctor` to check versions, then `lovrabet auth login` and `lovrabet app list`. `npx skills add lovrabet/lovrabet-cli` is the skills.sh listing command; the README installs via npm and the CLI's own skill installer.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| lovrabet | 216 | Run the Lovrabet runtime CLI: app resolution, dataset query, data operations, SQL and backend functions, OCR and approvals. |
| lovrabet-report-generation | 2 | Generate daily, weekly and summary business reports, or fix an existing report. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

A stable, parameterizable CLI is exactly what an agent needs to operate a business system safely: instead of clicking through a back office, the agent resolves an app, inspects a dataset, runs a read query and reuses a published SQL or backend function. Commands are auditable and reusable where page clicks are not.

The built-in skill encodes the command ordering, app-resolution rules and risk boundaries, which reduces the guess-the-app and guess-the-field failures that come from prompting an agent against a bare API. The report skill turns raw data pulls into a business report.

Because the primary skill is written in Chinese and scoped to the Lovrabet platform, it is most useful to teams already running Lovrabet (or evaluating it) rather than as a general-purpose tool.

## Usage

| You say | What happens |
|---|---|
| "List our datasets" | dataset list resolves the app and lists datasets. |
| "Show me the customer dataset schema" | dataset detail shows fields, enums and return structure. |
| "Filter customer records" | data filter queries with parameters and shows real results. |
| "Run this published SQL" | sql exec reuses a published query for a stats check. |
| "Generate this week's summary" | lovrabet-report-generation produces the report. |
| "Check my pending approvals" | approval lists and handles to-dos. |
| "Extract fields from this ticket image" | OCR extracts text and structured fields. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/lovrabet/lovrabet-cli/main/skills/lovrabet/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| lovrabet | Pass | Pass | Fail |
| lovrabet-report-generation | Pass | Pass | Warn |

The sample covers both listings: 4 Pass, 1 Warn, 1 Fail. The main lovrabet skill carries a Snyk Fail; it can write business data (create, update, delete), so review its page before granting write access.

## Limitations

- Snapshot data, verified 2026-12-24: 218 combined installs across 2 indexed listings; 3 GitHub stars; Apache-2.0; last pushed 2026-11-24. Counts drift over time.
- The skill and README are written in Chinese, so non-Chinese readers rely on the CLI's own help and this summary.
- The main skill can write business data (create, update, delete), so scope its permissions to the read paths unless writes are intended.
- The CLI is tied to the Lovrabet platform; it has little use outside a Lovrabet deployment.

## Related

- [OpenShell - Agent Runtime Sandbox Skills Setup](/hermes/skills/catalog/openshell-setup)
- [AnyCap Skills - Capability Harness Setup](/hermes/skills/catalog/anycap-setup)
- [App Store Connect CLI Skills - Mobile Release](/hermes/skills/catalog/app-store-connect-cli-skills-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run lovrabet cli-skill install after installing or upgrading the CLI so the built-in skill stays version-matched.
- Resolve the app first (workspace init or --app) before querying datasets.
- Prefer dataset detail then data filter to learn real field shapes before writing anything.
- Keep writes (data create, update, delete) gated behind explicit approval.
- Use lovrabet doctor to surface a missing or mismatched built-in skill.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
