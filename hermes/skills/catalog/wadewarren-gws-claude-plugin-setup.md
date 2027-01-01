---
title: "GWS Claude Plugin - Google Workspace Skills Setup"
description: "wadewarren/gws-claude-plugin: 2.3K combined installs; a Claude Code plugin of Google Workspace skills for Gmail, Drive, Sheets and Docs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/wadewarren-gws-claude-plugin-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "google workspace", "gmail", "calendar", "sheets"]
---

# GWS Claude Plugin - Setup Guide

**Source:** [wadewarren/gws-claude-plugin](https://www.skills.sh/wadewarren/gws-claude-plugin) via skills.sh - 2.3K combined installs across 92 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 40 stars, Apache-2.0 license, `main` branch, last pushed 2026-07-27, one skill per folder (`skills/<name>/SKILL.md`) plus a `.claude-plugin/` manifest, 97 files.
**Category:** Google Workspace automation (Gmail, Drive, Calendar, Sheets, Docs, Chat, Slides, Forms, Tasks, Keep, Meet, Classroom)
**Quality Tier:** 🟡 Yellow. 20 of 92 sampled skills, 3 scanners each: 50 Pass, 10 Warn, 0 Fail.

wadewarren/gws-claude-plugin is a Claude Code plugin that gives an agent full read/write access to Google Workspace services through the `gws` CLI. Its 92 skills cover Gmail, Drive, Calendar, Sheets, Docs, Chat, Slides, Forms, Tasks, Keep, Meet and Classroom, organized into core services, personas (executive assistant, IT admin, sales ops) and step-by-step recipes (post-mortem setup, expense tracking, team announcements).

The plugin fills gaps in Claude's native Google Workspace connectors, which are read-only for Drive and Docs, cannot reach email attachments, cannot edit Sheets or Slides, and can only draft rather than send Gmail. It targets Claude Code or Cowork, and requires the `gws` CLI on your `$PATH`.

## Installation

Add the marketplace and install the plugin, then authenticate:

```bash
claude plugin marketplace add https://github.com/WadeWarren/gws-claude-plugin
claude plugin install gws
```

Authenticate with browser OAuth, or point at a service account:

```bash
gws auth login
export GOOGLE_APPLICATION_CREDENTIALS=/path/to/key.json
```

For multi-account setup (work plus personal), see the gws-shared skill.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| gws-shared | 44 | Shared gws CLI patterns for authentication, global flags and output formatting. |
| gws-people | 38 | Manage Google People contacts and profiles. |
| gws-workflow | 27 | Cross-service productivity workflows across Google Workspace. |
| gws-tasks | 27 | Manage Google Tasks task lists and tasks. |
| gws-sheets-read | 27 | Read values from a Google Sheets spreadsheet. |
| gws-sheets-append | 27 | Append a row to a Google Sheets spreadsheet. |
| gws-calendar | 27 | Manage Google Calendar calendars and events. |
| persona-content-creator | 27 | Create, organize and distribute content across Workspace. |

The remaining 84 indexed listings range from 24 to 26 installs.

## Why This Matters for Hermes Agents

Google Workspace is where most business automation actually lands: email triage, calendar scheduling, sheet reports and doc generation. Claude's built-in connectors stop short of the write path, so an agent that can only draft email or cannot edit a sheet is half a worker. This plugin hands the full CRUD surface to the agent through the `gws` CLI, so it can triage, reply, schedule, upload and report end to end.

The persona and recipe skills are the real win: instead of prompting an agent to "be an executive assistant", you load persona-exec-assistant with its own instructions, and instead of re-deriving a weekly digest you load recipe-generate-report-from-sheet. That turns one-off prompts into repeatable, auditable workflows.

The dependency is real: everything routes through the `gws` CLI, so the agent host needs that binary plus Google OAuth or a service account, and 72 of the 92 listings carry no sampled security verdict here.

## Usage

| You say | What happens |
|---|---|
| "/gws-gmail-triage" | Shows an unread inbox summary (sender, subject, date). |
| "/gws-gmail-send" | Sends an email from the account. |
| "/gws-calendar-agenda" | Lists upcoming events across all calendars. |
| "/gws-sheets-read" | Reads values from a spreadsheet. |
| "/recipe-post-mortem-setup" | Sets up a post-mortem document workflow. |
| "/persona-exec-assistant" | Loads the executive assistant persona for a task. |
| "/gws-drive-upload" | Uploads a file to Google Drive. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/WadeWarren/gws-claude-plugin/main/skills/gws-gmail-triage/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/WadeWarren/gws-claude-plugin/main/skills/gws-shared/SKILL.md | head -8
```

After installing, run `claude plugin list` to confirm the plugin loaded, then read a skill's SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| gws-shared | Pass | Pass | Warn |
| gws-people | Pass | Pass | Pass |
| gws-workflow | Pass | Pass | Warn |
| gws-tasks | Pass | Pass | Pass |
| gws-sheets-read | Pass | Pass | Warn |
| gws-sheets-append | Pass | Pass | Pass |
| gws-calendar | Pass | Pass | Warn |
| persona-content-creator | Pass | Pass | Pass |
| gws-sheets | Pass | Pass | Warn |
| gws-gmail-triage | Pass | Pass | Warn |
| gws-gmail-send | Pass | Pass | Pass |
| gws-docs | Pass | Pass | Warn |
| gws-calendar-agenda | Pass | Pass | Warn |
| recipe-log-deal-update | Pass | Pass | Pass |
| recipe-generate-report-from-sheet | Pass | Pass | Pass |
| recipe-find-free-time | Pass | Pass | Pass |
| recipe-create-task-list | Pass | Pass | Pass |
| recipe-create-events-from-sheet | Pass | Pass | Warn |
| persona-it-admin | Pass | Pass | Warn |
| gws-workflow-file-announce | Pass | Pass | Pass |

The sample covers 20 of 92 indexed listings, with 50 Pass, 10 Warn and 0 Fail across the three scanners. All ten Warn cells sit in Snyk; the Gen Agent Trust Hub and Socket columns are all Pass. The other 72 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2027-01-01: 2,310 combined installs across 92 indexed listings; 40 GitHub stars; Apache-2.0; last pushed 2026-07-27. Counts drift over time.
- Requires the `gws` CLI on your `$PATH` plus Google OAuth or a service account.
- Only 20 of the 92 listings carry a sampled security verdict above; the rest are unreviewed here.
- Read/write access spans sensitive services, so scope the OAuth permissions and review what the agent can touch.
- The README and skills.sh both count 92 skills, so there is no listing drift, but individual install counts are small and clustered.

## Related

- [Gog CLI - Google Workspace Terminal Skills Setup](/hermes/skills/catalog/gogcli-setup)
- [Hermes Google Workspace Skills - CorpusIQ Docs](/hermes/skills/catalog/google-workspace)
- [AgentMail Skills - Agent Email Inbox Setup](/hermes/skills/catalog/agentmail-skills-setup)
- [Spark CLI Skills - Email, Calendar and Meetings for Agents](/hermes/skills/catalog/spark-cli-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install as a plugin for Claude Code; plugin namespacing loads the skills as `/gws-...` commands.
- Use double quotes for sheet ranges (zsh: `"Sheet1!A1:D10"`) instead of single quotes.
- Keep gws-shared handy for multi-account setup between work and personal.
- Run `claude plugin list` to confirm the plugin loaded before relying on it.
- Read each recipe's SKILL.md before running it the first time.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
