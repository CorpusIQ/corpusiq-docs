---
title: "PubNub Skills - Real-Time App Skill Suite Setup"
description: "pubnub/skills: 1.1K combined installs across 22 listings; skills for real-time apps with PubNub messaging, chat, presence and live data."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pubnub-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "realtime", "pubnub", "chat", "messaging"]
---

# PubNub Skills - Setup Guide

**Source:** [pubnub/skills](https://www.skills.sh/pubnub/skills) via skills.sh - 1.1K combined installs across 22 indexed listings; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 7 stars, license NOASSERTION (the repo ships a LICENSE file the README labels PubNub), `master` branch, last pushed 2026-12-17, one skill per top-level `pubnub-<name>/` folder with SKILL.md, tile.json, references and evals, 535 files.
**Category:** Real-time application development (messaging, chat, presence, live data, multiplayer)
**Quality Tier:** 🟡 Yellow. 20 of 22 sampled skills, 3 scanners each: 56 Pass, 4 Warn, 0 Fail.

pubnub/skills is PubNub's skills collection for building real-time applications: multiplayer games, in-app chat, live score updates, live stock quotes, voting, auctions, telemedicine and delivery tracking. Each of the 22 indexed listings ships as a self-contained skill folder with a SKILL.md, a tile.json manifest, reference docs and an evals harness.

The skills are layered into core platform, vertical, platform services and operations tiers, and pubnub-choose-docs-path acts as a router that sends a PubNub question to the right docs source, MCP tool or specialist skill. Each skill targets one capability, from pub/sub messaging and presence through security, scale, reliability and observability.

## Installation

Install all 22 skills in one command, or omit `--all` to pick skills and agents interactively:

```bash
npx skills add pubnub/skills --all
npx skills add pubnub/skills
```

Tessl installs one skill at a time:

```bash
npx tessl search --type skills pubnub
npx tessl install pubnub/<skill-name>
```

Once installed, skills load automatically in Claude Code, Cursor, VS Code (GitHub Copilot) and Codex.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pubnub-app-developer | 66 | Core pub/sub messaging, channels and SDK patterns. |
| pubnub-live-betting-casino | 64 | Real-time betting and casino game platforms. |
| pubnub-chat | 64 | Chat SDK messaging, typing indicators and reactions. |
| pubnub-security | 62 | Access Manager, AES-256 encryption and TLS. |
| pubnub-presence | 62 | Real-time user online/offline status and occupancy. |
| pubnub-functions | 61 | Serverless edge functions, webhooks and KVStore. |
| pubnub-scale | 60 | High-volume optimization, channel groups and wildcard subscriptions. |
| pubnub-telemedicine | 50 | HIPAA-compliant telemedicine applications. |
| pubnub-multiplayer-gaming | 49 | Real-time multiplayer game state synchronization. |
| pubnub-live-sport-updates | 49 | Real-time sports scores, play-by-play and scoreboards. |
| pubnub-live-stock-quote-updates | 48 | Real-time stock quotes and market data. |
| pubnub-order-delivery-driver | 46 | Real-time order tracking and delivery driver systems. |
| pubnub-live-voting | 44 | Real-time voting and polling systems. |
| pubnub-live-auctions | 44 | Real-time auction platforms with bidding and countdowns. |
| pubnub-reliability | 38 | Backoff and jitter, idempotent publish, queue and retry, dedup, schema versioning. |
| pubnub-observability | 38 | Logging correlation, test pyramid, runbooks, payload hygiene and usage metrics. |
| pubnub-events-and-actions | 38 | Webhook, Lambda, Kafka, SQS and EventBridge integrations. |
| pubnub-choose-docs-path | 38 | Router skill for chat-vs-non-chat and MCP tool selection. |
| pubnub-app-context | 38 | Objects API for users, channels, memberships and metadata. |

The remaining 3 indexed listings range from 36 to 37 installs.

## Why This Matters for Hermes Agents

Real-time is one of the hardest domains to get right: presence flapping, missed messages on reconnect, fan-out cost spikes and unbounded history are classic failure modes. This collection distills PubNub's platform knowledge into per-capability skills, so a Hermes agent implements pub/sub, presence, security and scale with the right patterns instead of improvising.

The skills are layered: core platform skills (app-developer, chat, presence, app-context, security) cover the primitives, verticals (gaming, betting, sport, stock quotes, voting, auctions, telemedicine, delivery) package complete use cases, and operations skills (scale, reliability, observability, keyset-management) cover production hardening.

Each skill ships an evals harness with five scenarios, which makes it possible to verify an agent actually learned the capability before trusting it in a build.

## Usage

| You say | What happens |
|---|---|
| "Build a multiplayer game lobby with state sync" | Loads pubnub-multiplayer-gaming with room, lobby and delta state-sync patterns. |
| "Add in-app chat with typing indicators" | Loads pubnub-chat and applies Chat SDK messaging, reactions and threading. |
| "Show online/offline status for my users" | Loads pubnub-presence with join/leave events, occupancy and heartbeat tuning. |
| "Stream live stock quotes to my app" | Loads pubnub-live-stock-quote-updates with quote broadcasting and watchlists. |
| "Secure my PubNub app with Access Manager" | Loads pubnub-security for tokens, AES-256 encryption and TLS. |
| "Handle reconnects without losing messages" | Loads pubnub-reliability for backoff, idempotent publish and queue-and-retry. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/pubnub/skills/master/pubnub-app-developer/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/pubnub/skills/master/pubnub-chat/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pubnub-app-developer | Pass | Pass | Pass |
| pubnub-live-betting-casino | Pass | Warn | Pass |
| pubnub-chat | Pass | Pass | Warn |
| pubnub-security | Pass | Pass | Pass |
| pubnub-presence | Pass | Pass | Pass |
| pubnub-functions | Pass | Pass | Pass |
| pubnub-scale | Pass | Pass | Pass |
| pubnub-telemedicine | Pass | Pass | Pass |
| pubnub-multiplayer-gaming | Pass | Pass | Pass |
| pubnub-live-sport-updates | Pass | Pass | Warn |
| pubnub-live-stock-quote-updates | Pass | Pass | Pass |
| pubnub-order-delivery-driver | Pass | Pass | Pass |
| pubnub-live-voting | Pass | Pass | Warn |
| pubnub-live-auctions | Pass | Pass | Pass |
| pubnub-reliability | Pass | Pass | Pass |
| pubnub-observability | Pass | Pass | Pass |
| pubnub-events-and-actions | Pass | Pass | Pass |
| pubnub-choose-docs-path | Pass | Pass | Pass |
| pubnub-app-context | Pass | Pass | Pass |
| pubnub-history | Pass | Pass | Pass |

The sample covers 20 of 22 indexed listings, with 56 Pass, 4 Warn and 0 Fail across the three scanners. The Warn cells land in pubnub-live-betting-casino (Socket) and pubnub-chat, pubnub-live-sport-updates and pubnub-live-voting (Snyk). The other 2 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-25: 1,068 combined installs across 22 indexed listings; 7 GitHub stars; license NOASSERTION; last pushed 2026-12-17. Counts drift over time.
- GitHub reports NOASSERTION for the license while the repo ships a LICENSE file the README labels PubNub; treat the terms as PubNub rather than a standard OSI license.
- Only 20 of the 22 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The default branch is `master`, not `main`; keep `master` in any raw file URLs.
- Skills live at the repo root as `pubnub-<name>/` folders, not under a `skills/` directory.

## Related

- [Elastic Integration Skills - Agent Workflows Setup](/hermes/skills/catalog/elastic-integration-skills-setup)
- [Alchemy Skills - Blockchain API and MCP Setup](/hermes/skills/catalog/alchemy-skills-setup)
- [Cognite Builder Skills - Industrial Flows Apps](/hermes/skills/catalog/cognite-builder-skills-setup)
- [Agile Delivery Skills - Sprint Planning and Delivery Setup](/hermes/skills/catalog/djalmajr-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills a job needs; 22 skills at once make a long skill list that some agents shorten.
- Start with pubnub-choose-docs-path so the agent routes to the right specialist skill and MCP tool.
- Keep tile.json version and SKILL.md metadata.version in sync when publishing updates.
- Run the evals/ scenarios to verify a skill's behavior before relying on it in production.
- Use demo keys for evaluation and rotate secrets per pubnub-keyset-management.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
