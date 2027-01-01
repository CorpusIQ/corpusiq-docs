---
title: "AgentTeam Email Skills - Agent Email CLI Setup"
description: "agentteamhq/agentteam-email: 1.1K combined installs across 1 listing; the at-email CLI skill for operating agent mailboxes."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/agentteamhq-agentteam-email-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "email", "agent mailbox", "cli"]
---

# AgentTeam Email Skills - Setup Guide

**Source:** [agentteamhq/agentteam-email](https://www.skills.sh/agentteamhq/agentteam-email) via skills.sh - 1.1K combined installs across 1 indexed listing; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 51 stars, MIT license, `main` branch, last pushed 2026-08-01, the skill lives at skills/at-email-cli/SKILL.md within a larger product monorepo, 1,173 files.
**Category:** Agent email infrastructure (operating agent mailboxes via the at-email CLI)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

AgentTeam Email is open-source email infrastructure for AI agents. It gives every agent a dedicated mailbox, lets operators review untrusted mail safely, and sends outbound mail from connected domains. The product ships a portable at-email CLI plus a bundled agent skill that operates authorized mailboxes.

The single indexed listing is the at-email-cli skill. It wraps the at-email command for checking mailbox status, listing and reading inbox messages, searching mail, marking messages read, archiving, sending and replying, with JSON output for automation.

## Installation

The repository README installs the at-email CLI directly rather than a skill, and it carries no npx skills add line. As a skills.sh listing, the skill installs with:

```bash
npx skills add agentteamhq/agentteam-email
```

The CLI itself is available one-off through npm:

```bash
npx --yes @agentteamhq/email@latest --version
```

Then connect an agent mailbox:

```bash
at-email agent connect
at-email agent trial
at-email agent enroll TOKEN
```

The bundled skill lives in skills/at-email-cli. The full product runs self-hosted with Docker Compose or Helm, with Cloudflare integration for sending and receiving through a domain.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| at-email-cli | 1,138 | Operate an agent mailbox: status, inbox, safe message reads, search, mark read, archive, send, reply and JSON output. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Giving an agent your inbox is a bad idea, but agents need mail for vendor accounts, outreach and follow-up. AgentTeam Email solves the boundary: each agent gets a scoped mailbox, and untrusted mail is opened in a dedicated product surface rather than handed straight to the agent.

The at-email skill matters because it turns that boundary into an agent-callable interface. A Hermes agent can check status, list messages and read safe content through the CLI, with JSON output for scripting, instead of reaching for raw IMAP or a personal account.

Self-hosting keeps ownership: operators run it themselves and adapt it to their workflow under a permissive license. Human review remains possible for outbound mail, so agents draft and people approve.

## Usage

| You say | What happens |
|---|---|
| "Check my mailbox status" | Runs at-email to report the mailbox state. |
| "List my inbox" | Lists inbox messages through the CLI. |
| "Read the latest safe message" | Reads message content through the safe review surface. |
| "Search mail for invoices" | Searches the mailbox and returns matching messages. |
| "Reply to this thread" | Drafts and sends a reply through the scoped mailbox. |
| "Give me JSON for my inbox" | Returns JSON output for automation. |

## Verification

Confirm the at-email-cli skill file exists on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/agentteamhq/agentteam-email/main/skills/at-email-cli/SKILL.md | head -8
```

Check local CLI availability with `command -v at-email` and `at-email --version`. After installing the skill, read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| at-email-cli | Pass | Pass | Warn |

The single sampled listing shows two Pass and one Snyk Warn. Re-check the skills.sh security page before production use, and report vulnerabilities through the repository's GitHub Security Advisories path rather than public issues.

## Limitations

- Snapshot data, verified 2027-01-01: 1,138 combined installs across 1 indexed listing; 51 GitHub stars; MIT; last pushed 2026-08-01. Counts drift over time.
- Only one skill is indexed; the rest of the repository is a product monorepo (web app, mail services, charts, docs).
- The CLI skill assumes the at-email binary is reachable, either on PATH or via the bundled wrapper helper.
- The full product needs self-hosting (Docker Compose or Helm) plus Cloudflare and R2 for a complete mailbox stack.
- The README carries no npx skills add line; the listing command above is the skills.sh entry point.

## Related

- [AgentMail Skills - Agent Email Inbox Setup](/hermes/skills/catalog/agentmail-skills-setup)
- [Courier Skills - Notification Building Setup](/hermes/skills/catalog/trycourier-courier-skills-setup)
- [Novu Skills - Multi-Channel Notification Setup](/hermes/skills/catalog/novu-skills-setup)
- [Spark CLI Skills - Email, Calendar and Meetings for Agents](/hermes/skills/catalog/spark-cli-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Connect an agent mailbox with `at-email agent connect` before expecting the skill's commands to work.
- Use JSON output for automation, and the safe read path for untrusted messages.
- Keep human review on outbound mail so agents draft and people approve.
- Self-host the stack if mailbox ownership and data control matter for the workflow.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
