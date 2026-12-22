---
title: "Zernio API Skill - Social Media Scheduling for Agents"
description: "zernio-dev/zernio-api: 0.2K combined installs across 2 listings; a Claude Code skill for the Zernio social media scheduling API."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/zernio-dev-zernio-api-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "social media", "scheduling", "api"]
---

# Zernio API Skill - Setup Guide

**Source:** [zernio-dev/zernio-api](https://www.skills.sh/zernio-dev/zernio-api) via skills.sh - 0.2K combined installs across 2 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 17 stars, MIT license, `main` branch, last pushed 2026-12-07, a single SKILL.md at the repo root plus 25 `rules/` reference files (27 files).
**Category:** Social media scheduling API
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 0 Warn, 2 Fail.

Zernio API Skill is the official Claude Code skill for the Zernio Social Media Scheduling API, targeting API v2 at `https://api.zernio.com/v2`. Zernio handles posting across 15 platforms (Instagram, TikTok, X, LinkedIn, Facebook, YouTube, Threads, Pinterest, Bluesky, Google Business, Snapchat, WhatsApp, Telegram, Discord and Slack), messaging for iMessage, LINE and WeChat, and ads across 9 platforms.

The skill covers the whole surface: API key setup, a four-step quick start, every endpoint (posts, accounts, profiles, webhooks, media, inbox, ads, conversions, automations), platform-specific rules, webhook signature verification, error handling and code examples in curl, TypeScript and Python.

The repo ships one SKILL.md at the root with 25 rule files under `rules/`, each covering a domain such as authentication, inbox, ads, analytics, sequences, webhooks and platform-specific actions. The `late-api` listing carries installs but has no counterpart directory in the current tree.

## Installation

The README's installer is ClawHub; the skills.sh listing command is:

```bash
npx skills add zernio-dev/zernio-api
```

The README's own install command is:

```bash
npx clawhub@latest install mikipalet/zernio-api
```

Once installed, invoke the skill in Claude Code with:

```text
/zernio-api
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| zernio-api | 109 | Schedule posts and manage inbox, ads, analytics and conversions across 15 social platforms via the Zernio API v2. |
| late-api | 88 | Indexed listing with no counterpart directory in the current repo tree. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Social scheduling APIs are fiddly to wire up correctly: idempotency keys, per-platform media requirements, webhook signatures and error handling all have to line up. This skill packages that knowledge as rules an agent can consult, with a quick-start path that gets a post out in four steps.

The rule-file layout is agent-friendly: each domain (inbox, ads, sequences, webhooks, platforms) is a separate markdown file, so an agent can load only the slice it needs instead of the whole surface. For a Hermes agent that already has HTTP tooling, the same rules are directly reusable.

The skill is API-focused rather than a general social tool, so it assumes you have a Zernio account and an API key; its value is turning the v2 API surface into step-by-step guidance.

## Usage

| You say | What happens |
|---|---|
| "Post to X and LinkedIn from the API" | Loads the posts and platforms rules and walks through a publish call. |
| "Set up webhooks for new messages" | Uses the webhooks rules for endpoint setup and signature verification. |
| "Upload media for an Instagram post" | Uses the media rules for upload flow and platform requirements. |
| "Connect a Twitter account" | Uses the connect and platforms rules for account linking. |
| "Read my inbox messages" | Uses the inbox rules to list and respond to conversations. |
| "What does this conversion-tracking error mean?" | Uses the fix-conversion-tracking rule to diagnose the failure. |

## Verification

Confirm the SKILL.md exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/zernio-dev/zernio-api/main/SKILL.md | head -12
```

The rule files under `rules/` are the per-domain source of truth; confirm the ones you need are present after install.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| zernio-api | Pass | Pass | Fail |
| late-api | Pass | Pass | Fail |

Both indexed listings were sampled and both pass the Gen Agent Trust Hub and Socket, but both carry a Snyk Fail. Review the skill and its rules before storing a Zernio API key alongside it.

## Limitations

- Snapshot data, verified 2026-12-22: 197 combined installs across 2 indexed listings; 17 GitHub stars; MIT license; last pushed 2026-12-07. Counts drift over time.
- The `late-api` listing has no counterpart directory in the current repo tree; the repo documents only the zernio-api skill.
- Both listings carry a Snyk Fail verdict.
- The skill assumes API v2; API v1 is deprecated and supported only until March 7, 2027.
- An API key is required for any real action, and the skill is Claude Code-oriented; other agents read the SKILL.md and rules directly.

## Related

- [Debug Skill - Interactive Debugger for Coding Agents](/hermes/skills/catalog/almogbaku-debug-skill-setup)
- [Claude Code Marketing Skills - SEO and Ads Suite Setup](/hermes/skills/catalog/claude-code-marketing-skills-setup)
- [Claude Code Skills - Agentic Coding & Skill](/hermes/skills/catalog/claude-code-skills-setup)
- [EvoSkills - Scientific Research Skill Packs Setup](/hermes/skills/catalog/evoskills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Get your API key at zernio.com/dashboard/api-keys and keep it in an environment variable, never in a prompt.
- Read the platform-specific rule before posting to a given network; media and formatting requirements differ per platform.
- Use an Idempotency-Key header on create calls so retries do not double-post.
- Check the rules for v1-only routes when an operation seems missing from v2.
- For a Hermes agent, lift the `rules/` files into your own skills directory and reuse them as reference material.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
