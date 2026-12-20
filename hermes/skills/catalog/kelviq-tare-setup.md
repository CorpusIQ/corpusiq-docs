---
title: "tare - Claude Code Usage Forensics Setup"
description: "kelviq/tare: 0.3K combined installs across 1 listing; ask Claude Code where your usage went, from the session logs already on your machine."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kelviq-tare-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "usage analytics", "cost forensics", "claude code"]
---

# tare - Setup Guide

**Source:** [kelviq/tare](https://www.skills.sh/kelviq/tare) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 303 stars, MIT license, `main` branch, last pushed 2026-08-28, a single skill at `skills/tare/SKILL.md` with three dependency-free Python scripts (ccaudit, ccreport, forensics) plus a slash command (18 files).
**Category:** Usage analytics / cost forensics
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

tare teaches Claude Code to read its own request logs so you can ask where your usage went. You hit a limit and do not know why, or your quota drains faster than it used to, and the answer is already on the machine because Claude Code keeps a log of every request.

The skill answers with a cause, not a wall of numbers: which tool, model, project, file, MCP server, skill or subagent is eating quota, whether a script is spawning hundreds of short sessions, and how full the rolling 5-hour window is. Everything runs locally and nothing leaves the machine.

## Installation

One command, in any terminal:

```bash
npx skills add kelviq/tare -g -y --copy --agent claude-code
```

Nothing else to set up: no accounts, no packages, no configuration. Start a new Claude Code session and type `/` to confirm `tare` appears. Other install routes (by hand, for a team, or as a Claude Code plugin) are in the repo's INSTALL.md.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| tare | 348 | Diagnose Claude Code usage limits: where tokens went and why a 5-hour or weekly limit was hit. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Usage forensics is the kind of tool that pays for itself in one incident. When a user is locked out of Claude Code ten minutes into an evening session, tare reconstructs the cause from the local logs: a background tool spawned thousands of short sessions, each rebuilding context from scratch, which is the most expensive way to spend tokens. That diagnosis, with evidence and a fix, is worth more than a token dashboard.

The design is also a privacy template. The scripts make no network connections, and the shareable summary strips prompts, file paths and account identifiers, leaving totals, dates and tool names only. For Hermes, which handles local logs and user data, that default of redacting by construction is worth adopting.

## Usage

| You say | What happens |
|---|---|
| "Why did I hit my usage limit yesterday?" | Reports the cause with evidence and what to change. |
| "Which of my projects is eating my quota?" | Attributes token spend to projects, models and tools. |
| "How full is my 5-hour window right now?" | Reads the rolling window and says whether a big task is safe. |
| "Is something running Claude Code in the background?" | Detects the short-parallel-session signature of automation. |
| "Export my usage to a spreadsheet" | Writes a CSV for offline analysis. |
| "Give me a summary I can post publicly" | Produces a redacted summary with nothing private in it. |

## Verification

Confirm the skill file resolves on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/kelviq/tare/main/skills/tare/SKILL.md | head -12
```

After install, start a new Claude Code session, type `/` and check that `tare` appears; then ask a plain question such as "Where did my tokens go this week?"

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| tare | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings and passes all three scanners. The scripts make no network connections, and the repo's SECURITY.md states exactly what each file reads, writes and sends, with a one-grep way to verify each claim.

## Limitations

- Snapshot data, verified 2026-12-19: 348 combined installs across 1 indexed listing; 303 GitHub stars; MIT license; last pushed 2026-08-28. Counts drift over time.
- It reads Claude Code logs only, not other coding agents, and requires Claude Code on macOS or Linux with Python 3.9+.
- The installer can miss the skill on machines where Claude Code has never installed a skill before; the INSTALL.md troubleshooting note covers that case.
- The shared summary deliberately omits prompts, paths and identifiers, so it trades detail for safe sharing.
- The 5-hour window is rolling, so work from four hours ago still counts against the current window.

## Related

- [Dotneet Claude Code Marketplace - Plugin Collection Setup](/hermes/skills/catalog/dotneet-claude-code-marketplace-setup)
- [Continuous Claude - Context Management for Claude Code Setup](/hermes/skills/catalog/parcadei-continuous-claude-v3-setup)
- [Tushare Finance Skill - China Market Data for Agents](/hermes/skills/catalog/tushare-finance-skill-setup)
- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with `--copy` so the skill files are materialized locally rather than referenced.
- Ask in plain words; a complaint about limits is enough to trigger the skill, no special phrasing needed.
- Use `/tare window` before starting a big task to check whether the rolling window has room.
- Grep the SECURITY.md verification lines to confirm the no-network claim yourself before trusting a shareable summary.
- Run `/tare week` to compare this week against last after changing a habit such as `/clear` between tasks.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
