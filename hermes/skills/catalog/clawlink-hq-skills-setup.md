---
title: "ClawLink Skills - Connect 1,000+ Apps to Agents Setup"
description: "clawlink-hq/skills: 0.6K combined installs across 96 listings; browser-login agent skills connecting 1,000+ apps to any agent via a hosted MCP server."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/clawlink-hq-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "mcp", "app integrations", "browser login"]
---

# ClawLink Skills - Setup Guide

**Source:** [clawlink-hq/skills](https://www.skills.sh/clawlink-hq/skills) via skills.sh - 0.6K combined installs across 96 indexed listings; first seen Dec 26, 2026 (morning sweep)
**GitHub:** 1 star, no LICENSE file, main branch, last pushed 2026-09-13, one skill per app folder (skills/<app>/SKILL.md), 171 files.
**Category:** App integrations (1,000+ SaaS apps via a hosted ClawLink MCP server, browser login, managed OAuth)
**Quality Tier:** 🟡 Yellow. 20 of 96 sampled skills, 3 scanners each: 40 Pass, 20 Warn, 0 Fail.

clawlink-hq/skills is a catalog of per-app agent skills for ClawLink, a hosted MCP server that connects 1,000+ apps (Gmail, Slack, Notion, Salesforce, HubSpot, Google Workspace, Shopify and more) to any agent with browser login and managed OAuth, so there is no per-provider API key to create or paste. skills.sh indexes 96 listings with 607 combined installs.

The README counts 169 focused per-app skills plus an app-integrations gateway that reaches the whole catalog; the skills.sh index is a 96-listing subset. Every skill drives the @useclawlink/cli: the agent runs npx @useclawlink/cli login, then connect <app>, and then lists, describes and runs actions for that app. Skills are generated from the ClawLink integration catalog and regenerated rather than hand-edited.

## Installation

Install the connector for one app by name:

```bash
npx skills add ClawLink-HQ/skills --skill gmail
npx skills add ClawLink-HQ/skills --skill notion
```

Or the catch-all gateway that reaches the whole catalog:

```bash
npx skills add ClawLink-HQ/skills --skill app-integrations
```

Each skill drives the @useclawlink/cli. Connect once per app:

```bash
npx @useclawlink/cli login
npx @useclawlink/cli connect gmail
```

login stores the credential at ~/.clawlink/credentials.json; connect opens the browser to authorize the app. Then list, inspect and run actions:

```bash
npx @useclawlink/cli actions gmail "what you want to do"
npx @useclawlink/cli describe gmail <action-id>
npx @useclawlink/cli run gmail <action-id> --input '<json>'
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| instagram | 120 | Publish content, manage comments and messaging, and get insights for an Instagram Business account. |
| mailchimp | 7 | Manage Mailchimp audiences, members, segments and campaigns. |
| tavily | 6 | Query Tavily search data and take actions in Tavily from chat. |
| slack | 6 | Send messages, search conversations, manage channels and automate workflows in Slack. |
| semrush | 6 | Keyword research, backlink analysis, site audits, domain comparison and paid-search data. |
| onedrive | 6 | Browse drives, search, upload and download files, and manage sharing links in OneDrive. |
| google-search-console | 6 | Query search analytics, inspect URL indexing, manage sitemaps and list verified sites. |
| google-drive | 6 | Search Drive, inspect files, create folders, upload files and manage sharing. |
| gmail | 6 | Send email, read messages, manage drafts and labels, and search the inbox. |
| giphy | 6 | Search GIFs and stickers, browse trending content and translate phrases into GIFs. |
| discord | 6 | Read and update Discord data and take actions in Discord from chat. |
| affinity | 6 | Read and update Affinity CRM and sales data. |

The remaining 84 indexed listings range from 5 to 5 installs.

## Why This Matters for Hermes Agents

The hardest part of app integrations is not the action itself but the credential plumbing: per-provider API keys, scopes, refresh tokens and secret storage. ClawLink collapses that into one hosted MCP server with browser login, so a Hermes agent can reach Gmail, Slack, Notion, Salesforce and hundreds more apps without holding any of their keys.

Because every app is the same small skill shape (login, connect, actions, describe, run), one pattern covers the whole catalog: the agent reads available actions first, inspects the inputs of any write, and only then executes. That makes the write-before-read failure mode hard to fall into.

The long tail matters for builders choosing what to ship: the top listing (instagram) carries 120 installs while 84 of 96 listings sit at 5, so the catalog is broad but shallow in adoption. The gateway skill is the practical entry point, since it reaches the whole catalog from one install.

## Usage

| You say | What happens |
|---|---|
| "Connect my Gmail" | Runs npx @useclawlink/cli connect gmail to authorize Gmail through browser login. |
| "Find a Gmail action for sending email" | Runs npx @useclawlink/cli actions gmail to list current actions. |
| "What inputs does that action need?" | Runs npx @useclawlink/cli describe gmail <action-id> before the write. |
| "Send this draft" | Runs npx @useclawlink/cli run gmail <action-id> --input '<json>' after you confirm. |
| "Research keywords for my page" | Connects Semrush and runs its keyword and backlink actions. |
| "Find the Q3 deck in my Drive" | Connects Google Drive and runs its file search actions. |

## Verification

Confirm a skill file exists on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/clawlink-hq/skills/main/skills/gmail/SKILL.md | head -12
```

After install, confirm the skill is present in the agent's skills directory, then run npx @useclawlink/cli actions gmail to list the current action set.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| instagram | Pass | Warn | Warn |
| mailchimp | Pass | Pass | Warn |
| tavily | Pass | Pass | Warn |
| slack | Pass | Pass | Warn |
| semrush | Pass | Pass | Pass |
| onedrive | Pass | Pass | Warn |
| google-search-console | Pass | Pass | Warn |
| google-drive | Pass | Warn | Pass |
| gmail | Pass | Pass | Warn |
| giphy | Pass | Pass | Warn |
| discord | Pass | Pass | Warn |
| affinity | Pass | Pass | Warn |
| zyte-api | Pass | Pass | Warn |
| zoom | Pass | Pass | Warn |
| zoho | Pass | Pass | Warn |
| zoho-mail | Pass | Pass | Warn |
| zoho-invoice | Pass | Pass | Warn |
| zoho-inventory | Pass | Pass | Warn |
| zoho-desk | Pass | Pass | Warn |
| zoho-books | Pass | Pass | Warn |

The sample covers 20 of 96 indexed listings: 40 Pass, 20 Warn and 0 Fail across the three scanners. The Warn cells sit in Socket (instagram, google-drive) and Snyk (18 of the 20 sampled skills); semrush is the only sampled skill with three clean passes. The other 76 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-26: 607 combined installs across 96 indexed listings; 1 GitHub star; no LICENSE file; last pushed 2026-09-13. Counts drift over time.
- The README counts 169 in-tree skills plus the app-integrations gateway, while skills.sh indexes 96 listings, so the catalog size differs by source.
- The repo ships no LICENSE file even though the README footer labels it MIT; treat licensing as unresolved before redistributing.
- Only 20 of 96 listings carry a sampled security verdict; the other 76 are unreviewed here.
- Adoption is concentrated: 84 of 96 listings have 5 installs each.
- Each app still needs a one-time browser authorization through the ClawLink login flow.

## Related

- [Composio Skills - Tool Router and Trigger Patterns](/hermes/skills/catalog/composio-community-skills-setup)
- [Zapier Agent Skills - Automation and App Actions](/hermes/skills/catalog/zapier-skills-setup)
- [Application Skills - SaaS Integration Suite Setup](/hermes/skills/catalog/application-skills-setup)
- [Apideck API Skills - 146 Connector Unified API Setup](/hermes/skills/catalog/api-skills-setup)
[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one app at a time with --skill <app>; the app-integrations gateway is the one-skill way to reach everything.
- Run npx @useclawlink/cli describe <app> <action-id> before any write so inputs are visible first.
- Read first, then confirm with the user before any write action.
- Re-run npx @useclawlink/cli connect <app> when access has expired.
- Keep the credential file at ~/.clawlink/credentials.json out of version control.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
