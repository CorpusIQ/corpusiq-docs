---
title: "Gog CLI - Google Workspace Terminal Skills Setup"
description: "openclaw/gogcli: 6,557 combined installs across 32 listings - the gog terminal client and skills for Gmail, Calendar, Drive, Docs, Sheets, and Workspace."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gogcli-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "google workspace", "gmail", "terminal"]
---

# Gog CLI - Setup Guide

**Source:** [openclaw/gogcli](https://www.skills.sh/openclaw/gogcli) via skills.sh - 6,557 combined installs across 32 indexed listings; first seen 2026-12-05 (morning sweep).

**GitHub:** [openclaw/gogcli](https://github.com/openclaw/gogcli), 8,631 stars, MIT license, branch main, last pushed 2026-12-04, not archived. 31 SKILL.md files under `.agents/skills/<name>/` in a 2,455-file tree.

**Category:** Google Workspace Skills - a terminal client plus agent skills for Gmail, Calendar, Drive, Docs, Sheets, and the wider Workspace surface.

**Quality Tier:** 🟠 Orange - 20 sampled skills carry a Snyk Fail on gog plus 17 Warn cells.

openclaw/gogcli ships `gog`, one command-line client for Gmail, Calendar, Drive, Docs, Sheets, and the wider Google Workspace surface, plus 31 agent SKILL.md files under `.agents/skills/<name>/`. The repository has 8,631 stars, an MIT license, and was last pushed 2026-12-04 on the main branch. skills.sh lists 32 indexed skill listings with 6,557 combined installs.

The README documents Homebrew (`brew install openclaw/tap/gogcli`) and Go (`go install github.com/openclaw/gogcli/cmd/gog@latest`) installs. The CLI exposes `--readonly` and `--json` flags, `--plain` TSV output, exact command allowlists, a Gmail no-send policy, and least-privilege Gmail auth scopes (`--gmail-scope send` for sending only, or `read-send`). The top-level `gog` skill is the shared entry point; each remaining service skill maps to one Google surface.

## Installation

```bash
# Homebrew (macOS and Linux; prebuilt macOS binaries need macOS 15+)
brew install openclaw/tap/gogcli
gog --version

# Go install
go install github.com/openclaw/gogcli/cmd/gog@latest
gog --version
```

Docker images, Windows archives, raw macOS/Linux binaries, and source builds are covered in the repo's `docs/install.md`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| gog | 646 | Shared gog CLI entry point: account, auth, output, and safety guidance for every service skill; use when a Google connector lacks an operation or shell automation needs stable JSON. |
| gog-gmail | 384 | Gmail through gog: search, messages, threads, drafts, sending, labels, filters, and settings. |
| gog-sheets | 331 | Google Sheets through gog: cells, formulas, formatting, notes, validation, and sheet structure. |
| gog-calendar | 328 | Google Calendar through gog: calendars, events, availability, and scheduling. |
| gog-drive | 315 | Google Drive through gog: file search, uploads, downloads, sharing, folders, and metadata. |
| gog-docs | 274 | Google Docs through gog: text, formatting, tabs, comments, and document exports. |
| gog-slides | 241 | Google Slides through gog: presentations, slides, text, images, speaker notes, and exports. |
| gog-contacts | 236 | Google Contacts through gog: personal contacts, contact groups, other contacts, and directory lookup. |
| gog-tasks | 215 | Google Tasks through gog: task lists, creation, updates, completion, and materialized repeats. |
| gog-inbox-triage | 211 | Gmail inbox triage with gog: prioritize unread mail, inspect safely, and prepare reply drafts. |
| gog-save-attachments | 200 | Gmail attachment download and Google Drive archival with gog. |
| gog-meeting-prep | 188 | Google Calendar meeting preparation with gog, including attendees and linked Workspace files. |
| gog-weekly-digest | 186 | Read-only weekly digest across Google Calendar, Gmail, and Tasks with gog. |
| gog-drive-audit | 184 | Read-only Google Drive sharing and permission audits with gog. |
| gog-meet | 179 | Google Meet through gog: spaces, configuration, call history, and participants. |
| gog-forms | 175 | Google Forms through gog: structure, questions, responses, and watches. |
| gog-people | 167 | Google People through gog: caller profile, a person profile, or Workspace directory search. |
| gog-appscript | 164 | Apps Script through gog: projects, source files, deployments, and executions. |
| gog-youtube | 163 | YouTube through gog: search, videos, channels, activities, comments, playlists, and subscriptions. |
| gog-chat | 162 | Google Chat through gog: spaces, messages, threads, and members. |

The remaining 12 indexed listings range from 55 to 160 installs.

## Why This Matters for Hermes Agents

For a Hermes agent this is a single, scriptable bridge to the Google Workspace surface. `gog` is one binary that an agent can invoke from the shell, with `--json` for machine-readable output and `--plain` for stable TSV, so results parse cleanly instead of requiring screen-scraping. The `--readonly` flag, exact command allowlists, and the Gmail no-send policy let a builder hand the agent a narrower execution boundary than the raw Google APIs would allow. Each service skill is a plain SKILL.md with YAML frontmatter, so the agent can read the contract directly before acting, and the top-level `gog` skill centralizes account, auth, output, and safety guidance for every service skill. Least-privilege auth matters here: `gog auth add --gmail-scope send` grants sending only, and `read-send` adds read access without mailbox-modification or settings-management permissions. The binary generates its command schema, reference pages, and agent skills from one command tree, so `gog schema --json` and the SKILL.md files stay in sync with the installed version.

## Usage

| You say | What happens |
|---|---|
| "Search my unread Gmail from the last week" | `gog --readonly gmail search 'is:unread newer_than:7d' --max 10 --json` returns matching messages as JSON. |
| "What is on my calendar today" | `gog --readonly calendar events --today --json` lists today's events. |
| "Audit Drive sharing on this folder" | `gog --readonly drive audit sharing --parent <folderId> --json` reports sharing and permissions. |
| "Authorize only Gmail send access" | `gog auth add you@example.com --services gmail --gmail-scope send` grants a least-privilege Gmail scope. |
| "Add a second account and switch to it" | `gog auth add other@example.com`, then `gog --account other@example.com ...` routes to that account. |
| "What is my auth and config status" | `gog auth doctor --check` reports local auth and config state. |

## Verification

```bash
# Confirm the binary landed
gog --version

# Confirm a skill landed (skills.sh form)
ls ~/.claude/skills/gog/SKILL.md

# Fetch the raw SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/openclaw/gogcli/main/.agents/skills/gog/SKILL.md | head -n 5

# Confirm the README the tree describes
curl -s https://raw.githubusercontent.com/openclaw/gogcli/main/README.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| gog | Pass | Pass | Fail |
| gog-gmail | Pass | Pass | Warn |
| gog-sheets | Pass | Pass | Warn |
| gog-calendar | Pass | Pass | Warn |
| gog-drive | Pass | Pass | Warn |
| gog-docs | Pass | Pass | Warn |
| gog-slides | Pass | Pass | Warn |
| gog-contacts | Pass | Pass | Warn |
| gog-tasks | Pass | Pass | Warn |
| gog-inbox-triage | Pass | Pass | Warn |
| gog-save-attachments | Pass | Pass | Warn |
| gog-meeting-prep | Pass | Pass | Warn |
| gog-weekly-digest | Pass | Pass | Warn |
| gog-drive-audit | Pass | Pass | Pass |
| gog-meet | Pass | Pass | Warn |
| gog-forms | Pass | Pass | Warn |
| gog-people | Pass | Pass | Warn |
| gog-appscript | Pass | Pass | Pass |
| gog-youtube | Pass | Pass | Warn |
| gog-chat | Pass | Pass | Warn |

Of the 60 sampled cells, 42 are Pass, 17 are Warn, and 1 is Fail (gog, Snyk), so review gog before enabling it.

## Limitations

- Snapshot data, verified 2026-12-05: 6,557 combined installs across 32 indexed listings; 8,631 GitHub stars; MIT license; last pushed 2026-12-04. Counts drift over time.
- Only 20 of 32 indexed listings were security-sampled in this snapshot; the remaining 12 (including crabbox and gog-adsense) carry no verdict here.
- gog carries a Snyk Fail verdict, so vet it before production use.
- Admin Directory, Cloud Identity Groups, Chat, Keep, and domain-wide delegation require a managed Google Workspace domain.
- The skill set is generated from the gog command tree, so behavior depends on the installed binary version and the Google API scopes granted.

## Related

- [Hermes Google Workspace Skills - CorpusIQ Docs](/hermes/skills/catalog/google-workspace) - the native Hermes Google Workspace skill page this CLI complements.
- [Pi Skills - Search, Media and Google Tools](/hermes/skills/catalog/pi-skills-setup) - another Google tool surface for agents.
- [ara.so OpenClaw Config - Agent Operations Setup](/hermes/skills/catalog/adisinghstudent-ara-so-setup) - from the same OpenClaw ecosystem.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install once with `brew install openclaw/tap/gogcli`, register a Desktop OAuth client with `gog auth credentials set`, then authorize only the services you need with `gog auth add --services gmail,calendar,drive`.
- Prefer `--readonly --json` for any agent-driven read so output is stable and side effects stay off.
- Use `--gmail-scope send` or `read-send` for least-privilege Gmail auth instead of the full modify scope.
- Keep `gog auth doctor --check` in your verification step to confirm tokens and scopes before a run.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
