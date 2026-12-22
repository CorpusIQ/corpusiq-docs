---
title: "Courier Skills - Notification Building Setup"
description: "trycourier/courier-skills: 0.2K combined installs across 2 listings; production-ready email, SMS, push and in-app notifications."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/trycourier-courier-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "notifications", "email", "sms", "push"]
---

# Courier Skills - Setup Guide

**Source:** [trycourier/courier-skills](https://www.skills.sh/trycourier/courier-skills) via skills.sh - 0.2K combined installs across 2 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 16 stars, MIT license, `main` branch, last pushed 2026-12-21, one skill at `skills/courier/SKILL.md` with channel and guide references, plus a plugin manifest (61 files).
**Category:** Notifications and messaging (email, SMS, push, in-app, chat)
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 1 Warn, 1 Fail.

Courier Notification Skills is a packaged, verified knowledge base that teaches an AI coding assistant how to integrate Courier and ship notification features across email, SMS, push, in-app inbox, Slack, Microsoft Teams and WhatsApp. It covers the right primitive for each use case, the exact SDK shapes for the installed version, and the rules you cannot get wrong: send one-time codes immediately and never batched, mask personal data in security alerts, confirm the environment before a bulk delete, and never send PHI.

The skill routes a plain-English request to the right Courier primitive and writes working code in TypeScript, Python, Ruby or Java, the CLI, or curl. Every API claim is checked against the installed SDK and the docs so the code the agent writes actually runs. For plan, account and product questions it sends the agent to Courier's docs, which the plugin ships as an MCP server.

## Installation

Install with the skills CLI (any assistant: Claude Code, Cursor, Codex and more):

```bash
npx skills add trycourier/courier-skills
```

The Claude Code plugin installs the skill plus the Courier docs MCP server:

```text
/plugin marketplace add trycourier/courier-skills
/plugin install courier@courier-skills
```

Then turn on auto-update (Claude Code leaves it off for third-party marketplaces) or update by hand with `claude plugin update courier@courier-skills`. A manual clone copies skills/courier into any agent's skills directory. The SDK reads COURIER_API_KEY from the environment.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| courier-notification-skills | 122 | The package-level listing (Courier Notification Skills): the skill plus channel and guide references for building and debugging notifications. |
| courier | 112 | The entry skill; load first for any Courier task and route to the right channel or guide reference. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Notifications are full of rules that look optional until one fires in production: transactional sends must never be batched or delayed, marketing sends must respect the preference topic on every message, and a bulk delete needs an environment check first. This skill encodes those as hard constraints, then backs the API claims with the installed SDK's own type definitions so the agent does not hallucinate a method name.

For a Hermes builder the reference layout is the transferable part. One SKILL.md entry point holds a "Where to Look" table that routes to one or two references (channels, transactional, lifecycle marketing, sdk-reference) rather than a wall of prose, and the plugin ships a docs MCP so lookups cost no extra setup. That is a clean pattern for a vendor skill that has to stay correct as the API changes.

The two listings are one package: courier-notification-skills is the marketplace name (122 installs), and courier is the skill the plugin ships (112 installs).

## Usage

| You say | What happens |
|---|---|
| "Send a welcome email from my Node backend" | Gives a single client.send.message call with a template. |
| "Add an in-app notification center to my React app" | Gives the Courier Inbox with JWT auth and real-time updates. |
| "Batch these into a daily digest" | Gives a topic digest: one send per event, released on each user's schedule. |
| "Fall back from push to email if push fails" | Gives a routing strategy with ordered channels. |
| "Why did this message not deliver?" | Gives the CLI delivery ladder: messages retrieve, then history, then content. |
| "Send a one-time passcode and an order receipt" | Gives transactional sends with idempotency, never batched or delayed. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/trycourier/courier-skills/main/skills/courier/SKILL.md | head -12
```

The plugin manifest confirms the plugin name and the shipped MCP server; after install, /mcp signs you in and the docs MCP is available with no extra setup.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| courier-notification-skills | Pass | Pass | Warn |
| courier | Pass | Pass | Fail |

The sample covers both indexed listings. Both pass the Gen Agent Trust Hub and Socket, but the courier skill carries a Snyk Fail while the package listing carries a Snyk Warn. The skill is markdown plus references with no executable code, but it instructs the agent to send messages and mutate templates, so review its hard rules before wiring a live API key.

## Limitations

- Snapshot data, verified 2026-12-22: 234 combined installs across 2 indexed listings; 16 GitHub stars; MIT license; last pushed 2026-12-21. Counts drift over time.
- The two listings are one package: courier-notification-skills is the marketplace name and courier is the plugin skill name.
- Sending requires a Courier account and COURIER_API_KEY; the skill itself only carries the knowledge and rules.
- The docs MCP ships with the Claude Code plugin only; other agents connect the docs MCP server manually.
- Third-party marketplace auto-update is off by default in Claude Code until you enable it.

## Related

- [AI Agent Skills - Skill Package Manager and Library](/hermes/skills/catalog/ai-agent-skills-setup)
- [AI Business Skills - 147-Skill Marketing Team for Agents](/hermes/skills/catalog/ai-business-skills-setup)
- [ClaudeKit Skills - Full Stack Agent Toolkit](/hermes/skills/catalog/claudekit-skills-setup)
- [Honeycomb Agent Skill - Observability Setup](/hermes/skills/catalog/honeycomb-agent-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load the courier skill first for any Courier task; its rules and traps are what the docs search will not surface.
- Keep transactional and marketing separate: map every marketing send to a preference topic so the opt-out is enforced.
- Debug with the delivery ladder before touching the channel: retrieve, then history, then content, starting from the requestId.
- Read the references/guides/feedback.md file when something in the skill misleads you; it drafts a bug report for Courier's team that sends only on your approval.
- Enable plugin auto-update so new versions arrive on their own, or update by hand before relying on a new channel.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
