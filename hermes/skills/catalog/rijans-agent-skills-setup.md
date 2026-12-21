---
title: "Rijans Agent Skills - Portable Dev Workflow Skills Setup"
description: "rijans/agent-skills: 0.5K combined installs across 8 indexed listings; skills for Telegram bots, email workers, auth, prose and in-browser SQL."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rijans-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "telegram", "serverless", "cli"]
---

# Rijans Agent Skills - Setup Guide

**Source:** [rijans/agent-skills](https://www.skills.sh/rijans/agent-skills) via skills.sh - 0.5K combined installs across 8 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 2 stars, MIT license, `main` branch, last pushed 2026-12-14, 10 skill directories under `skills/` plus examples and plugin manifests for Claude Code and Cursor (190 files).
**Category:** Portable developer workflow skills
**Quality Tier:** 🟡 Yellow. 8 of 8 sampled skills, 3 scanners each: 20 Pass, 4 Warn, 0 Fail.

Rijans ships a collection of portable Agent Skills for coding agents, editors and assistants, each independently installable and maintainable. The repo's README documents 10 skills; the skills.sh index lists 8 of them, centered on Telegram Serverless, humanized prose, Cloudflare Email Workers, OpenAuth and in-browser DuckDB.

The two Telegram skills show the most depth: use-telegram-serverless covers full-stack bots and Mini Apps on Telegram Serverless (V8 JS isolates, built-in SQLite, Stars payments), while telegram-serverless-bot focuses on handlers, keyboards and Stars checkout. humanize-text is explicit about not inventing facts or sources and not claiming AI-detection, which makes it a safer prose skill than most.

## Installation

Install the full collection:

```bash
npx skills add rijans/agent-skills
```

Or install a single skill by name:

```bash
npx skills add rijans/agent-skills --skill duckdb-wasm
```

A Claude Code plugin marketplace route is also available:

```text
/plugin marketplace add rijans/agent-skills
/plugin install openai-realtime-webrtc@rijans-agent-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| use-telegram-serverless | 135 | Build and scale Telegram bots and Mini Apps on Telegram Serverless. |
| humanize-text | 134 | Write and rewrite natural human prose while preserving voice and nuance. |
| telegram-serverless-bot | 82 | Build and test Telegram bots: handlers, keyboards, Stars payments. |
| cloudflare-email-workers | 79 | Build Cloudflare Email Routing Workers with MIME parsing and AI replies. |
| openauth | 76 | Deploy self-hosted OAuth2 and OIDC servers with OpenAuth. |
| human-writing | 2 | Indexed listing with no matching directory in the current tree. |
| mtcute | 1 | Build Telegram userbots and MTProto apps with @mtcute/node. |
| duckdb-wasm | 1 | Query Parquet and run in-browser SQL with @duckdb/duckdb-wasm. |

No indexed listings fall below the threshold; all 8 appear above.

## Why This Matters for Hermes Agents

Most agent skill collections are single-topic; Rijans is a grab bag of small, self-contained workflows for the long tail of developer chores: standing up a Telegram bot, wiring an email auto-responder, running analytical SQL in a browser, self-hosting OAuth. Each skill is independently installable, so you take only the one you need.

The Telegram Serverless skills are the most instructive for builders. They encode the platform's real constraints (64-byte callback routers, V8 isolates, SQLite migrations, zero-trust Mini App ownership) as references, and they separate offline checks from live deployment so an agent cannot confuse a dry run with a push. That guardrail pattern transfers to any deployment workflow.

The humanize-text skill is a notable exception to the "AI writer" trend: it states plainly that it does not detect AI authorship and does not invent facts, sources, quotations or technical behavior. For a publisher, that is exactly the boundary you want an agent to respect.

## Usage

| You say | What happens |
|---|---|
| "Scaffold a Telegram bot" | use-telegram-serverless builds the handlers, schema and Stars payment flow. |
| "Add a multi-step conversation wizard" | telegram-serverless-bot wires a stateful FSM with keyboards and callbacks. |
| "Rewrite this post to sound human" | humanize-text edits the prose while preserving voice and meaning. |
| "Set up an email auto-responder" | cloudflare-email-workers builds the MIME parsing and reply handler. |
| "Self-host OAuth for my app" | openauth scaffolds the issuer, subjects and prebuilt UI. |
| "Query this Parquet in the browser" | duckdb-wasm loads the file and runs analytical SQL locally. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/rijans/agent-skills/main/skills/humanize-text/SKILL.md | head -12
```

Each skill lives under `skills/<name>/SKILL.md` with its own references, eval and agents directory; the installer discovers them from the repository root.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| use-telegram-serverless | Pass | Pass | Warn |
| humanize-text | Pass | Pass | Pass |
| telegram-serverless-bot | Pass | Pass | Warn |
| cloudflare-email-workers | Pass | Pass | Warn |
| openauth | Pass | Pass | Pass |
| human-writing | Pass | Pass | Pass |
| mtcute | Pass | Pass | Pass |
| duckdb-wasm | Pass | Pass | Warn |

The sample covers 8 of 8 indexed listings: 20 Pass, 4 Warn (Snyk on the Telegram Serverless skills, Cloudflare Email Workers and DuckDB-Wasm) and 0 Fail. The skills are documentation-heavy and mostly client-side, but review the package dependencies flagged by Snyk before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 510 combined installs across 8 indexed listings; 2 GitHub stars; MIT license; last pushed 2026-12-14. Counts drift over time.
- The indexed listing human-writing (2 installs) has no matching directory in the current tree; it may be an earlier name for the humanize-text skill, but that is not confirmed.
- The repo's README documents 10 skills; discord-activities, openai-realtime-webrtc and restate-sdk are in the tree but not yet in the skills.sh index.
- Several skills target specific platforms (Telegram Serverless, Cloudflare Workers); their workflows assume those backends are available.
- The repo is young (2 stars); treat the skills as community code and review them before production use.

## Related

- [Factory Plugins - Official Plugin Marketplace Setup](/hermes/skills/catalog/factory-plugins-setup)
- [Agent Slack Skills - Slack Automation CLI for AI Agents](/hermes/skills/catalog/agent-slack-skills-setup)
- [Cloudflare Skills - Workers Platform Agent Skills Setup](/hermes/skills/catalog/null-shot-cloudflare-skills-setup)
- [Paseo Skills - A Fleet of Coding Agents](/hermes/skills/catalog/paseo-orchestration-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time; the collection is a menu, not a dependency graph.
- Separate offline checks from live deployment when using the Telegram Serverless skills, exactly as the references do.
- Use humanize-text for tone and voice, and set the boundary explicitly: it will not invent facts or sources.
- Follow the security-and-spam reference in cloudflare-email-workers to keep auto-replies from looping.
- Mirror your own reference set from a skill's sources.md so attribution survives outside the repo.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
