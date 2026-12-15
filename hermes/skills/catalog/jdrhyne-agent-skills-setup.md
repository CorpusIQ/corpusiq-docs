---
title: "Jdrhyne Agent Skills - Marketing and Ops Integrations Setup"
description: "Setup guide for jdrhyne/agent-skills: 1.8K combined installs across 27 listings; GA4, GSC, Google Ads, Jira, Salesforce and planning skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jdrhyne-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "marketing analytics", "salesforce", "jira", "ga4"]
---

# Jdrhyne Agent Skills - Marketing and Ops Integrations Setup

**Source:** [jdrhyne/agent-skills](https://www.skills.sh/jdrhyne/agent-skills) via skills.sh - 1.8K combined installs across 27 indexed listings; first seen December 2026 (Dec 14, 2026 evening sweep)

**GitHub:** 239 stars, MIT license, `main` branch, last pushed 2026-11-30. Skills live at `skills/<name>/SKILL.md`; several integration skills ship helper scripts (GA4, GSC) and `references/`, `tests/` or `_meta.json` files, alongside a `clawdbot/` tree and a `codex/` workflow.

**Category:** Marketing analytics and ops integrations for agent harnesses

**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 42 Pass, 16 Warn, 2 Fail.

jdrhyne/agent-skills is a collection of AI agent skills for Clawdbot, Claude Code and Codex, built around marketing analytics and engineering operations. The indexed suite spans Google Ads, GA4, Search Console, Jira, Salesforce, Zendesk, Gong and planning, plus a Nordic-aesthetic PDF report generator and a multi-agent task coordinator.

The install index and the current tree have drifted: 27 listings are indexed, but several are retired or removed per the README's replacement notes. The top four installs are google-ads (335), ga4 (271), elegant-reports (267) and gsc (252). Every package carries its own instructions and runtime requirements, and compatibility is tracked per package in `COMPATIBILITY.md`.

## Installation

The README documents a clone-and-copy flow. Clone the repo, pick a skill folder from the catalog, and install the whole folder so its scripts, templates and references travel with `SKILL.md`:

```bash
git clone https://github.com/jdrhyne/agent-skills.git
mkdir -p "$HOME/.agents/skills"
test ! -e "$HOME/.agents/skills/ga4" && cp -R skills/ga4 "$HOME/.agents/skills/ga4"
```

Install locations by host: Codex uses `~/.agents/skills/` (account) or `.agents/skills/` (project); Claude Code uses `~/.claude/skills/` or `.claude/skills/`; OpenClaw uses the `skills/` directory in the agent workspace. Open the selected package's `SKILL.md` for its prerequisites; services, plugins, credentials and delegation tools depend on your environment.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| google-ads | 335 | Query, audit and optimize Google Ads campaigns, defaulting to read-only reporting. |
| ga4 | 271 | Read Google Analytics 4 reporting data through the GA4 Data API. |
| elegant-reports | 267 | Generate Nordic-aesthetic PDF reports and presentations from Markdown and HTML. |
| gsc | 252 | Read Google Search Console properties, Search Analytics, URL Inspection and sitemaps. |
| sysadmin-toolbox | 125 | Sysadmin inventory and diagnostics; source removed after failing a verification baseline over unsafe command routing. |
| task-orchestrator | 82 | Coordinate an authorized multi-agent implementation across Git worktrees. |
| jira | 54 | Read, search, draft, create or update Jira work. |
| planner | 49 | Create structured plans for multi-task projects for the task-orchestrator skill. |
| salesforce | 44 | Query and manage Salesforce CRM data via the Salesforce CLI (sf). |
| context-recovery | 39 | Recover missing conversation context after compaction or truncation. |
| nutrient-openclaw | 36 | Convert, OCR, extract, redact, watermark or sign documents via the pinned Nutrient OpenClaw plugin. |
| parallel-task | 33 | Retired; use task-orchestrator to run an existing plan in dependency order. |
| zendesk | 32 | Manage Zendesk tickets, users and support workflows through the Zendesk API. |
| gong | 31 | Search Gong calls, transcripts and conversation intelligence via the Gong API. |
| nudocs | 29 | Retired from the collection; preserved in an earlier catalog revision. |
| last30days | 29 | Retired; the original author's research skill has different runtime and credential requirements. |
| design-audit | 28 | Premium UI/UX design audit with a Jobs/Ive philosophy. |
| frontend-design | 27 | Retired; see Anthropic's frontend design skill as an alternative. |

The remaining 9 indexed listings range from 1 to 26 installs.

## Why This Matters for Hermes Agents

This collection turns the usual marketing and ops integrations into named, credential-aware skills, so a Hermes agent can pull GA4 or Search Console data, audit a Google Ads account, or drive Jira and Salesforce work through documented commands instead of improvising API calls. The top four skills alone cover the reporting surface a growth team touches daily.

The engineering side is the second half of the suite. task-orchestrator coordinates multi-agent implementation across Git worktrees with specified acceptance checks, and planner feeds it structured plans with dependencies, which is the kind of bounded delegation a builder wants for multi-issue projects.

The caveat is drift. Ten of the 27 indexed listings are retired or removed, and the README's replacement notes are the authoritative map. Read `COMPATIBILITY.md` before installing, and treat retired listings as historical rather than current.

## Usage

| You say | What happens |
|---|---|
| "Audit my Google Ads account" | google-ads reviews goals, conversion tracking and spend with a preview before any change. |
| "Report on site traffic" | ga4 checks metric and dimension compatibility and pulls the report. |
| "Turn this brief into a PDF" | elegant-reports renders the Markdown through a Nordic report template and PDF conversion. |
| "Inspect our indexed URLs" | gsc reports search performance and inspects indexed URLs. |
| "Draft this Jira ticket" | jira reads, searches, drafts or updates the issue in the configured tracker. |
| "Coordinate these issues across worktrees" | task-orchestrator runs the plan across Git worktrees with acceptance checks. |

## Verification

Confirm a chosen skill folder exists and probe its SKILL.md on the `main` branch (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/jdrhyne/agent-skills/main/skills/ga4/SKILL.md
```

Several indexed listings (sysadmin-toolbox, parallel-task, nudocs, last30days, frontend-design) have no `skills/<name>/` directory in the current tree; check `COMPATIBILITY.md` and the README's replacement notes before installing them.

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| google-ads | Pass | Pass | Warn |
| ga4 | Pass | Pass | Warn |
| elegant-reports | Pass | Pass | Fail |
| gsc | Pass | Pass | Warn |
| sysadmin-toolbox | Warn | Warn | Warn |
| task-orchestrator | Pass | Pass | Warn |
| jira | Pass | Pass | Warn |
| planner | Pass | Pass | Pass |
| salesforce | Pass | Pass | Warn |
| context-recovery | Fail | Pass | Warn |
| nutrient-openclaw | Pass | Pass | Pass |
| parallel-task | Pass | Pass | Pass |
| zendesk | Pass | Pass | Warn |
| gong | Pass | Pass | Warn |
| nudocs | Pass | Pass | Pass |
| last30days | Pass | Pass | Warn |
| design-audit | Pass | Pass | Pass |
| frontend-design | Pass | Pass | Pass |
| web-design-guidelines | Pass | Warn | Warn |
| remotion-best-practices | Pass | Pass | Warn |

The sample covers 20 of 27 indexed listings.

## Limitations

- Snapshot data, verified December 14, 2026: 1,838 combined installs across 27 indexed listings; 239 GitHub stars; MIT; last pushed 2026-11-30. Counts drift over time.
- Several indexed listings are retired or removed: sysadmin-toolbox was removed (commit 885b846) after failing a verification baseline, while parallel-task, nudocs, last30days and frontend-design are retired per the README's replacement notes.
- Security sampling covers 20 of 27 listings; the notable flags are a Snyk Fail on elegant-reports, a Gen Agent Trust Hub Fail on context-recovery, and Warn across all three scanners on sysadmin-toolbox.
- remotion and web-design-guidelines are now maintained upstream, and the README points to the maintainers' repositories rather than shipping the source.
- Several skills need external credentials or accounts (Google Ads, GA4, GSC, Salesforce, Gong, Zendesk), and nutrient-openclaw consumes credit-backed document processing that requires a bounded estimate and action-time confirmation.

## Related

- [Semrush SEO Skills - Setup Guide](/hermes/skills/catalog/semrush-skills-setup)
- [PostHog Skills - 293 Product Analytics Agent Skills](/hermes/skills/catalog/posthog-analytics-skills-setup)
- [PinguApps Skills - PR and Linear Delivery Loop Setup](/hermes/skills/catalog/pinguapps-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the whole skill folder, not just SKILL.md, so its scripts and references travel with it.
- Read COMPATIBILITY.md first; it maps each package to its runtime and host requirements.
- Use planner to build the plan and task-orchestrator to run it, in that order.
- Treat the retired listings as historical; follow the README's replacement notes for parallel-task, nudocs and frontend-design.
- For Google Ads work, keep the default read-only mode and require the preview before any account mutation.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
