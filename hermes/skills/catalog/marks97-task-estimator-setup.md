---
title: "Task Estimator - Data-Driven Coding Time Estimates Setup"
description: "marks97/task-estimator: 2.6K combined installs across 1 listing; estimate coding task duration from your own measured history, not intuition."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/marks97-task-estimator-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "estimation", "project management", "metrics"]
---

# Task Estimator - Setup Guide

**Source:** [marks97/task-estimator](https://www.skills.sh/marks97/task-estimator) via skills.sh - 2.6K combined installs across 1 indexed listing; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 0 stars, MIT license, `master` branch, last pushed 2026-10-01, a single skill at `task-estimator/SKILL.md` with prompts, references and a `scripts/` directory of Node measurement tools (24 files).
**Category:** Estimation and project planning
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Task Estimator is a Claude Code skill by Marc Amoros (marks97) that replaces gut-feel estimates with the user's own measured history. Instead of guessing, it backfills a task ledger from past Claude Code transcripts, records actuals for finished tasks, and re-runs calibration so future estimates track real outcomes. The repo ships the skill plus a `scripts/` directory of Node modules for auditing, classifying, scoring and recording tasks, and reference notes on estimation science.

The skill triggers on any estimate-shaped request (ETA, timeline, deadline, "how long will this take") and equally on skeptical follow-ups ("is that realistic", "why did that take three days"), plus the ledger machinery behind the estimates.

## Installation

Via skills.sh:

```bash
npx skills add marks97/task-estimator
```

Or copy the `task-estimator/` folder into your `.claude/skills/` directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| task-estimator | 2,553 | Estimating coding task duration from measured history; calibrating, backfilling the ledger and recording actuals. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Estimation is a weak point for both humans and agents because both default to intuition over data. This skill makes the correction concrete: keep a ledger of past tasks with their actuals, backfill it from existing transcripts, and calibrate so the numbers come from history instead of confidence. Builders shipping to clients or juggling deadlines get defensible timelines rather than optimistic guesses.

The methodology is wrapped in a small, self-contained skill with a real toolchain behind it, so an agent can invoke the estimate loop without carrying the ledger logic in its own prompt.

## Usage

| You say | What happens |
|---|---|
| "How long will this refactor take?" | Estimates the task against the ledger of past work. |
| "Give me an ETA for this ticket" | Sizes the ticket against similar past tasks. |
| "Record this task as done" | Logs actuals into the ledger. |
| "Calibrate my estimates" | Re-runs calibration against recorded actuals. |
| "Backfill from my Claude Code transcripts" | Seeds the ledger from past session history. |
| "Is that estimate realistic?" | Checks past estimate accuracy before committing. |

## Verification

Confirm the skill file exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/marks97/task-estimator/master/task-estimator/SKILL.md | head -8
```

The skill directory also holds `prompts/`, `references/` and `scripts/` for the estimate, classify, audit and record steps.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| task-estimator | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings. All three scanners return Pass; the scripts only read and write local task-ledger data and do not execute remote code.

## Limitations

- Snapshot data, verified 2026-12-19: 2,553 combined installs across 1 indexed listing; 0 GitHub stars; MIT license; last pushed 2026-10-01. Counts drift over time.
- Estimates are only as good as the ledger; first estimates fall back until history accumulates.
- The skill targets Claude Code conventions; other agents can read the skill layer but some triggers are Claude-specific.
- The repo is a small, single-maintainer project with zero stars and a last push of 2026-10-01.
- The default branch is `master`, not `main`; keep `master` in any raw URLs.

## Related

- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [AG-UI Skills - Agent-User Interaction Protocol Setup](/hermes/skills/catalog/ag-ui-protocol-ag-ui-setup)
- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [AWS Well-Architected Skills - Review and Steering Setup](/hermes/skills/catalog/aws-well-architected-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Record actuals after every finished task; the ledger is what makes estimates accurate.
- Backfill from existing Claude Code transcripts before trusting the first estimate.
- Re-run calibration after each batch of completed tasks so drift is caught early.
- Let the skill trigger on its own; it matches estimate phrasing without being asked by name.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
