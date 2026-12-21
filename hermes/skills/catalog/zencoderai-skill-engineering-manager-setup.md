---
title: "Engineering Manager Skill - DORA Dashboard Setup"
description: "zencoderai/skill-engineering-manager: 0.3K combined installs across 1 listing; a live DORA and PR-cycle dashboard for engineering managers."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/zencoderai-skill-engineering-manager-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "engineering management", "dora", "metrics", "dashboard"]
---

# Engineering Manager Skill - Setup Guide

**Source:** [zencoderai/skill-engineering-manager](https://www.skills.sh/zencoderai/skill-engineering-manager) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-05-18, skill at repo root `SKILL.md` (20 files).
**Category:** Engineering management / metrics
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Engineering Manager Skill is a live engineering dashboard for engineering managers. It pulls DORA metrics, PR cycle time, sprint velocity and investment allocation from GitHub, Linear or Jira and Sentry, then renders a single-page HTML view that surfaces what is broken alongside what to measure. It is designed to be embedded in Zencoder or Zenflow, but the rendered HTML works in any browser.

The skill is triggered by natural-language phrases like "engineering dashboard", "DORA metrics", "PR health" and "sprint pulse". It degrades gracefully: missing integrations render as locked panels with a connect prompt instead of failing.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add zencoderai/skill-engineering-manager
```

In Zencoder, the documented install path is to go to Automations, then Engineering, and enable the Engineering Manager Dashboard; the skill is installed and scheduled automatically.

Prerequisites are Python 3 (standard library only) and the `gh` CLI authenticated against the GitHub account or org you want metrics for.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| engineering-manager | 276 | Render a live engineering dashboard: DORA metrics, PR cycle time, sprint velocity and investment allocation. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Engineering management metrics live scattered across GitHub, Linear or Jira and Sentry, and assembling them by hand is a weekly tax. This skill turns that into one data pull plus one HTML render, which is exactly the kind of read-heavy, cross-source task an agent should own.

The dashboard also makes a deliberate product decision worth copying: it never surfaces individual developer stats, only team-level metrics. That keeps the output useful for managers without becoming a surveillance tool.

For builders, the manual pipeline is the reusable part: gather to JSON, write a narrative, populate an HTML template, done. The metric computation is covered by 47 unit tests.

## Usage

| You say | What happens |
|---|---|
| "Show me the engineering dashboard" | Runs the pipeline and renders the HTML dashboard. |
| "What are our DORA metrics?" | Pulls deployment frequency, lead time, change failure rate and MTTR with trend windows. |
| "How is PR health this week?" | Computes pickup, review and merge stages per repo across recent merged PRs. |
| "Give me the sprint pulse" | Reports committed versus delivered per cycle from Linear, Jira or a weekly fallback. |
| "Where is our investment going?" | Splits completed work by feature, bug, tech debt and infrastructure. |

## Verification

Confirm the skill file exists at the repo root on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/zencoderai/skill-engineering-manager/main/SKILL.md | head -12
```

After installing, run the test suite to confirm the metric computation is sound:

```bash
python3 -m unittest tests.test_metrics
```

The skill lives at the repository root as `SKILL.md`, not under a `skills/` directory.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| engineering-manager | Pass | Warn | Pass |

The sample covers 1 of 1 indexed listings. The skill passes the Gen Agent Trust Hub and Snyk, with a Socket Warn. It reads repository and issue-tracker data through the `gh` CLI and Zencoder integrations, so scope the credentials to the org you want metrics for.

## Limitations

- Snapshot data, verified 2026-12-20: 276 combined installs across 1 indexed listing; 0 GitHub stars; no LICENSE file; last pushed 2026-05-18. Counts drift over time.
- The repository has no LICENSE file, so default copyright applies despite the permissive-looking structure.
- The dashboard requires the `gh` CLI plus Linear, Jira or Sentry integrations to populate; without them, panels render locked.
- The skill is designed for Zencoder or Zenflow embedding; the standalone HTML path is the manual pipeline documented in the README.
- Metrics are team-level only by design, so it cannot answer per-developer questions.

## Related

- [Manager Skills - Engineering Management Suite Setup](/hermes/skills/catalog/manager-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Set `repos:` in org-config.yaml to pin the exact repos; auto-discovery falls back through Zenflow projects, worktrees, then the configured org.
- Run `scripts/gather.py` with tee to keep the JSON for reuse across multiple renders.
- Pipe your narrative through `scripts/populate.py` as a file rather than inline to keep long reports clean.
- Rely on the graceful degradation: a locked panel tells you which integration to connect next.
- Run the 47-test suite after any config change to catch metric or normalization regressions early.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
