---
title: "Lightdash Skills - Agentic BI and Analytics Setup"
description: "lightdash/lightdash: 0.6K combined installs across 15 listings; agent skills for Lightdash BI development, preview and review workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lightdash-lightdash-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "lightdash", "analytics", "bi"]
---

# Lightdash Skills - Setup Guide

**Source:** [lightdash/lightdash](https://www.skills.sh/lightdash/lightdash) via skills.sh - 0.6K combined installs across 15 indexed listings; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 6,297 stars, NOASSERTION license, `main` branch, last pushed 2026-12-15, skills under `skills/<name>/` and `.claude/skills/<name>/` across a 14,333-file monorepo.
**Category:** Agentic BI and analytics
**Quality Tier:** 🟠 Orange. 15 of 15 sampled skills, 3 scanners each: 30 Pass, 11 Warn, 2 Fail.

`lightdash/lightdash` is an open-source Agentic BI platform (metrics, dashboards, AI agents and data apps as code) that ships 15 agent skills, most of them internal contributor workflows for the repo itself. Only developing-in-lightdash is a broad user-facing skill; the rest cover PR hygiene, dependency bumps, release review and endpoint deprecation inside the Lightdash monorepo.

Five of the fifteen indexed listings (investigate-pylon, graphite, agent-harness, hydra and debug) have no SKILL.md in the current tree, so their behavior cannot be reviewed from the repo alone.

## Installation

The README installs skills through the Lightdash CLI:

```bash
lightdash install-skills
lightdash preview
lightdash validate
```

Local development of the repo itself uses:

```bash
git clone https://github.com/lightdash/lightdash.git
cd lightdash
./scripts/install.sh
```

The 15 indexed listings are mostly internal repo contributor skills. Only developing-in-lightdash is documented as a broad user skill.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| developing-in-lightdash | 550 | Work with Lightdash YAML, dbt models and the CLI (deploy, preview, lint) to build charts, dashboards, metrics and data apps as code. |
| investigate-pylon | 21 | No counterpart in the current repo tree; description not available. |
| lightdash-release-review | 7 | Review shipped Lightdash features and updates over a date range, on demand or on a schedule. |
| upgrade-preflight | 7 | Check whether a self-hosted Lightdash upgrade is safe to run via lightdash upgrade-check and migrate preflight. |
| graphite | 5 | No counterpart in the current repo tree; description not available. |
| yoda | 4 | Review a Lightdash PR, branch or diff through lenses, or explain a system, bug or change. |
| breakup-pr | 3 | Split a large PR into vertical feature slices delivered as stacked PRs via gh stack. |
| fix-vulnerability | 2 | Fix a Snyk vulnerability PR by regenerating the pnpm lockfile and posting findings as a PR comment. |
| deprecate-endpoint | 2 | Deprecate or remove a backend HTTP API endpoint with logging, sunset dates and Sentry alerting. |
| agent-harness | 2 | No counterpart in the current repo tree; description not available. |
| renovate-pr | 1 | Test and assess an open Renovate dependency-bump PR for safe merge. |
| hydra | 1 | No counterpart in the current repo tree; description not available. |
| debug | 1 | No counterpart in the current repo tree; description not available. |
| creating-pull-requests | 1 | Create and title PRs via gh pr create or gh stack submit, including what must and must not appear in the description. |
| add-onboarding-tour | 1 | Add a first-run guided tour, coachmarks or empty-state sample data to a Lightdash frontend feature. |

No indexed listings fall below the threshold; all 15 appear above.

## Why This Matters for Hermes Agents

Lightdash treats analytics like software: metrics and dashboards live as files that agents can build, preview from the CLI and validate in CI. developing-in-lightdash is the skill that makes that real for a coding agent, covering the YAML, dbt metadata and the lightdash CLI surface end to end.

The rest of the suite is a window into how Lightdash runs its own repo with agents: PR splitting via gh stack, Renovate bump triage, Snyk fixes, endpoint deprecation and release review. For builders wiring agents into a large monorepo, these are copyable workflows, not just product features.

The drift is worth noting: five indexed listings have no tree counterpart, so the install index runs ahead of what the repo actually ships today.

## Usage

| You say | What happens |
|---|---|
| "Build a dashboard as code for this dbt project" | developing-in-lightdash works with YAML, dbt models and the lightdash CLI to create the dashboard. |
| "Preview and validate my Lightdash changes" | The skill runs lightdash preview and lightdash validate against the project. |
| "/yoda review this PR for security issues" | yoda reviews the PR or diff through lenses such as security, performance or ui. |
| "Split this huge PR into reviewable slices" | breakup-pr divides the change into vertical feature slices as stacked PRs via gh stack. |
| "Test this Renovate dependency bump" | renovate-pr checks out the branch, exercises affected code paths and reports whether the bump is safe. |
| "Is this self-hosted upgrade safe to run?" | upgrade-preflight runs lightdash upgrade-check and reads the result without over-reading it. |
| "Add a first-run tour to this feature" | add-onboarding-tour adds a guided tour, coachmarks or empty-state sample data. |

## Verification

Probe the skills before installing. The main skill and two others return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/lightdash/lightdash/main/skills/developing-in-lightdash/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/lightdash/lightdash/main/skills/yoda/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/lightdash/lightdash/main/.claude/skills/add-onboarding-tour/SKILL.md | head -20
```

Skills live under skills/<name>/ (developing-in-lightdash, lightdash-release-review, upgrade-preflight, yoda) and .claude/skills/<name>/ (add-onboarding-tour, breakup-pr, creating-pull-requests, deprecate-endpoint, fix-vulnerability, renovate-pr). Five indexed listings have no matching SKILL.md in the current tree.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| developing-in-lightdash | Pass | Pass | Fail |
| investigate-pylon | Pass | Pass | Warn |
| lightdash-release-review | Pass | Pass | Warn |
| upgrade-preflight | Pass | Pass | Pass |
| graphite | Pass | Pass | Pass |
| yoda | Pass | Pass | Warn |
| breakup-pr | Pass | Warn | Warn |
| fix-vulnerability | Warn | Pass | Warn |
| deprecate-endpoint | Pass | Pass | Warn |
| agent-harness | Pass | Pass | Fail |
| renovate-pr | Pass | Warn | Warn |
| hydra | Pass | Pass | Warn |
| debug | None | Pass | None |
| creating-pull-requests | Pass | Pass | Pass |
| add-onboarding-tour | Pass | Pass | Pass |

The sample covers 15 of 15 indexed listings. Two skills carry a Snyk Fail (developing-in-lightdash and agent-harness), and the debug row has no Gen Agent Trust Hub or Snyk verdict (None), which drives the Orange tier.

## Limitations

- Snapshot data, verified 2026-12-16: 608 combined installs across 15 indexed listings; 6,297 GitHub stars; NOASSERTION license; last pushed 2026-12-15. Counts drift over time.
- The license field is NOASSERTION, so the repo does not declare a standard SPDX license; check the repo LICENSE before reuse.
- Five indexed listings (investigate-pylon, graphite, agent-harness, hydra, debug) have no counterpart in the current repo tree.
- The repo is a 14,333-file monorepo, and most of the 15 skills are internal contributor workflows rather than general user skills.
- Two skills carry a Snyk Fail (developing-in-lightdash, agent-harness) and debug has no Trust Hub or Snyk verdict.

## Related

- [MotherDuck Skills - Analytics Apps on DuckDB Data](/hermes/skills/catalog/motherduckdb-agent-skills-setup)
- [Omni Agent Skills - Analytics Semantic Layer Setup](/hermes/skills/catalog/exploreomni-omni-agent-skills-setup)
- [Altimate Data Engineering Skills - dbt and Snowflake Setup](/hermes/skills/catalog/altimateai-data-engineering-skills-setup)
- [dbt Agent Skills - Official dbt Labs Analytics Suite Setup](/hermes/skills/catalog/dbt-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use developing-in-lightdash for user-facing analytics work; treat the other 14 skills as contributor tooling inside the monorepo.
- Pair developing-in-lightdash with the Lightdash MCP server to build charts, dashboards and data apps from an editor or terminal.
- Gate every change with lightdash preview and lightdash validate before opening a PR, per the README workflow.
- Re-check the debug listing's security pages manually, since skills.sh reports no Trust Hub or Snyk verdict for it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
