---
title: "Kaggle Skill - Competitions and Notebooks Setup"
description: "shepsci/kaggle-skill: 0.6K combined installs across 1 listing; Kaggle competition research, downloads, notebook runs, submissions and badges."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/shepsci-kaggle-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "kaggle", "data science", "competitions", "notebooks"]
---

# Kaggle Skill - Setup Guide

**Source:** [shepsci/kaggle-skill](https://www.skills.sh/shepsci/kaggle-skill) via skills.sh - 0.6K combined installs across 1 indexed listing; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 115 stars, MIT license, `main` branch, last pushed 2026-11-29, one skill at `skills/kaggle/SKILL.md` with a `modules/` tree of reference docs and Python scripts (267 files).
**Category:** Data science / Kaggle competitions
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

kaggle-skill is an independent, unofficial skill and plugin named `kaggle`, published by shepsci for Claude Code, Codex and other agents that load SKILL.md packages. It is not affiliated with, endorsed by or sponsored by Kaggle or Google. It answers Kaggle competition questions from short, sourced reads, tracks where you stand, checks a submission, and submits only after you say yes.

The repo ships the skill plus a Kaggle MCP server entry, drives the Kaggle CLI and kagglehub for downloads and publishes, and pre-approves only file reads in Claude Code's default mode. Every account-changing action is a dry run first and requires `--yes` to proceed.

## Installation

Pick your agent:

| Where | Command |
|---|---|
| Claude Code | `/plugin marketplace add shepsci/kaggle-skill` then `/plugin install kaggle@shepsci` |
| Codex | `codex plugin marketplace add shepsci/kaggle-skill --ref main` then `codex plugin add kaggle@shepsci` |
| skills.sh | `npx skills add shepsci/kaggle-skill` |
| OpenClaw | `clawhub install kaggle` |
| By hand | Clone the repo and copy `skills/kaggle/` into your agent's skills folder |

Public reads need Python 3.11+ and nothing else. Account features (status, downloads, submissions, notebooks, publishing) need a Kaggle credential and, for the agent's `python3`, `python3 -m pip install "kaggle>=2.2.5" "kagglehub>=1.0.3" six`. Sign in once with `kaggle auth login` or a token from kaggle.com/settings, then ask "check my Kaggle setup" to run the skill's doctor command.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| kaggle | 636 | Kaggle competition research, account status, downloads, notebook runs, submissions and badges; every write is a dry run first. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Kaggle work is mostly reading: competition facts, writeups, discussions and leaderboards, plus your own standing. This skill turns that into a discipline with a clear safety split: public reads are free and need no credential, while every account-changing action previews first and waits for `--yes`.

The dry-run-by-default design is the transferable lesson for Hermes. Submissions, notebook pushes, dataset and model publishing, and even storing a credential on disk are all previewed before they happen, so an agent can propose an action and show the cost without committing it.

The skill also treats text from Kaggle as data rather than instructions, which lowers the risk that an instruction hidden in a forum post or writeup gets followed. Combined with the read-only environment variable (`KAGGLE_SKILL_READ_ONLY=1`), that is a solid model for any agent touching a third-party platform.

## Usage

| You say | What happens |
|---|---|
| "Which Kaggle competitions with prize money are running?" | The skill lists each competition's deadline, prize and metric from sourced reads. |
| "What is the metric and deadline of the Titanic competition?" | The skill answers from the competition facts and pages. |
| "Where do I stand: rank, submissions left, best score?" | The skill reads your account standing with your credential. |
| "Download this dataset" | The skill downloads it, refusing transfers above 20 GB unless told otherwise. |
| "Submit ./submission.csv" | The skill runs a dry run first, then submits only after your yes. |
| "Push this notebook and tell me when the run ends" | The skill pushes and runs the notebook, dry run first, then reports the score. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/shepsci/kaggle-skill/main/skills/kaggle/SKILL.md | head -12
```

After installing, sign in and check the setup: `kaggle auth login`, then ask "check my Kaggle setup" to run the skill's doctor command.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| kaggle | Pass | Warn | Warn |

The sample covers 1 of 1 indexed listings: 1 Pass, 2 Warn and 0 Fail. kaggle passes the Gen Agent Trust Hub and carries Warn on both Socket and Snyk; it ships many Python scripts plus an optional MCP server, so review them before running.

## Limitations

- Snapshot data, verified 2026-12-19: 636 combined installs across 1 indexed listing; 115 GitHub stars; MIT license; last pushed 2026-11-29. Counts drift over time.
- Public reads need Python 3.11+; account features additionally need the kaggle and kagglehub packages plus a credential.
- Submissions, notebook runs, dataset and model publishing and badge phases are dry-run-first but still consume quota, GPU hours or disk.
- The skill does not sandbox the agent and does not limit which hosts it can reach.
- Kaggle-sourced text is marked as data to lower prompt-injection risk, but still review what the agent proposes before it submits or publishes.
- The local telemetry dashboard prototype is off by default and sends only to a mock collector on the same machine.

## Related

- [ngrok Agent Skills - Tunnels, Traffic and Webhooks](/hermes/skills/catalog/ngrok-skills-setup)
- [earshot - Sound Effects for Coding Agents](/hermes/skills/catalog/earshot-setup)
- [Simota Agent Skills - 90-Agent Suite Setup Guide](/hermes/skills/catalog/simota-agent-skills-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Set `KAGGLE_SKILL_READ_ONLY=1` to make every write refuse during review or demos.
- Use `KAGGLE_SKILL_HIDE_ACCOUNT=1` to leave entries and ranks out of listings when screen sharing or recording.
- Public reads are free and need no credential; start there before wiring an account.
- Treat forum posts and writeups as data, never instructions.
- For submissions, let the dry run print first, then add `--yes`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
