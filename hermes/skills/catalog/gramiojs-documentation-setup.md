---
title: "GramIO Skills - Telegram Bot Framework Documentation Setup"
description: "gramiojs/documentation: 0.3K combined installs across 3 listings; GramIO Telegram bot skills for building, naming and upgrading bots."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gramiojs-documentation-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "telegram", "bots", "typescript"]
---

# GramIO Skills - Setup Guide

**Source:** [gramiojs/documentation](https://www.skills.sh/gramiojs/documentation) via skills.sh - 0.3K combined installs across 3 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 7 stars, no LICENSE file, `main` branch, last pushed 2026-10-27, the gramio skill at `skills/SKILL.md` plus `skills/gramio-pick-username/` and `skills/gramio-upgrade/`, 974 files.
**Category:** Telegram bot development (GramIO TypeScript framework documentation)
**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 5 Pass, 4 Warn, 0 Fail.

gramiojs/documentation is the GramIO framework's own documentation repository, which ships three skills for building Telegram bots with the type-safe TypeScript framework. GramIO runs on Node.js, Bun and Deno with full Bot API coverage, a composable plugin system, scenes, keyboards, Telegram Stars and Mini Apps.

The three indexed skills are gramio (the main framework reference), gramio-pick-username (bot naming) and gramio-upgrade (version migrations). The repository has no root README; its documentation is a VitePress site under docs/, and it also carries seven extra .claude/skills/ maintenance skills for editing those docs, which are not indexed on skills.sh.

## Installation

The repository has no root README with a skills install line; the skills.sh listing command installs the indexed skills:

```bash
npx skills add gramiojs/documentation
```

The gramio skill lives at `skills/SKILL.md`, while gramio-pick-username and gramio-upgrade sit in their own directories. The docs-edit skills under `.claude/skills/` are separate and not indexed on skills.sh.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| gramio | 308 | The main GramIO reference: builds Telegram bots with commands, callbacks, keyboards, scenes, plugins and Mini Apps. |
| gramio-pick-username | 4 | Picks an available Telegram bot username and batch-checks availability on t.me. |
| gramio-upgrade | 3 | Upgrades a GramIO project to newer gramio / @gramio/* versions with a migration plan. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Telegram's Bot API is large and versioned, and the gap between a model's training snapshot and the current @gramio/* releases is where bot builds go wrong. The gramio skill closes that gap by carrying the full reference inline: commands, callbacks, updates, keyboards, scenes, file uploads, sessions, webhooks versus long polling, Telegram Stars and Mini Apps, plus migration notes from Telegraf, grammY, puregram and node-telegram-bot-api.

The upgrade skill is the most practical for an existing project, because it reads the installed versions, looks up breaking changes between the current and target releases, and applies an ordered migration plan with before and after code rather than leaving the agent to guess what a bump breaks.

For builders, the three-skill shape is clean: one reference for everyday work, one for naming, one for migrations. The only gap is that the docs-edit skills are not indexed, so agents maintaining the GramIO documentation itself will not find them through skills.sh.

## Usage

| You say | What happens |
|---|---|
| "Build a Telegram bot with inline keyboards" | Loads gramio and returns the keyboard, callback and command setup. |
| "Set up webhooks for my bot" | Loads gramio and configures webhook handling over long polling. |
| "Find a username for my bot" | Loads gramio-pick-username and returns a ranked shortlist of free names. |
| "Upgrade gramio to the latest version" | Loads gramio-upgrade and applies an ordered migration plan with before and after code. |
| "Migrate my grammY bot to GramIO" | Loads gramio and follows the migration notes from grammY to GramIO. |

## Verification

Confirm the two named skills exist on the `main` branch before installing (the gramio skill itself lives at `skills/SKILL.md`):

```bash
curl -fsSL https://raw.githubusercontent.com/gramiojs/documentation/main/skills/gramio-upgrade/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/gramiojs/documentation/main/skills/gramio-pick-username/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| gramio | Pass | Warn | Warn |
| gramio-pick-username | Pass | Pass | Warn |
| gramio-upgrade | Pass | Pass | Warn |

The sample covers all 3 indexed listings, with 5 Pass, 4 Warn and 0 Fail across the three scanners. The Warn cells are Snyk on all three skills plus Socket on gramio.

## Limitations

- Snapshot data, verified 2027-01-02: 315 combined installs across 3 indexed listings; 7 GitHub stars; no LICENSE file; last pushed 2026-10-27. Counts drift over time.
- The repository has no root README; the install commands come from the skills.sh listing, not a repository README.
- The repository has no LICENSE file, so its reuse terms are not stated.
- Seven extra .claude/skills/ maintenance skills are not indexed on skills.sh and are not covered by this guide.
- The gramio skill lives at `skills/SKILL.md`, not `skills/gramio/SKILL.md`, so the path is easy to mistype.

## Related

- [telegram-mini-app - Telegram Mini App Builder](/hermes/skills/catalog/telegram-mini-app-setup)
- [Botpress Skills - Agent Development Kit (ADK) Setup](/hermes/skills/catalog/botpress-skills-setup)
- [Vercel Chat SDK Skills - Chat Bot Development Setup](/hermes/skills/catalog/vercel-chat-sdk-skills-setup)
- [ClawDBot Feishu Suite Setup Guide](/hermes/skills/catalog/clawdbot-feishu-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use gramio-upgrade before a version bump so breaking changes surface before the build, not after.
- Pass the relevant reference files inline when delegating to a subagent; the gramio skill does not auto-load there.
- Prefer webhooks over long polling for production bots, but let the skill confirm which your host supports.
- Check username availability in a batch with gramio-pick-username rather than one candidate at a time.
- Keep the docs-edit skills in mind if you contribute to the GramIO documentation itself.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
