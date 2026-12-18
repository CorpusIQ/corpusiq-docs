---
title: "PocketBase Skills - Backend Best Practices Setup"
description: "greendesertsnow/pocketbase-skills: 1.0K combined installs across 1 listing; 64 PocketBase best-practice rules across 9 categories."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/greendesertsnow-pocketbase-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "pocketbase", "backend", "database"]
---

# PocketBase Skills - Setup Guide

**Source:** [greendesertsnow/pocketbase-skills](https://www.skills.sh/greendesertsnow/pocketbase-skills) via skills.sh - 1.0K combined installs across 1 indexed listing; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 14 stars, MIT license, `main` branch, last pushed 2026-08-23, one skill at skills/pocketbase-best-practices/ with 64 rules across references/ and rules/ (94 files).
**Category:** Backend-as-a-service / database best practices
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

PocketBase Skills packages 64 best-practice rules across 9 categories for PocketBase development, current as of PocketBase v0.40 and the JavaScript SDK v0.28. The single listing, pocketbase-best-practices, covers collection design, API rules, authentication, SDK usage, query performance, realtime subscriptions, file handling, deployment and server-side extending in Go and the JSVM.

Rules are prioritized by impact, with Collection Design, API Rules and Security, and Authentication marked Critical. The skill works with Claude Code, Cursor, GitHub Copilot, Gemini CLI and other Agent Skills-compatible tools.

## Installation

```bash
npx skills add greendesertsnow/pocketbase-skills
```

Update later with:

```bash
npx skills update
```

Manual install: clone the repo and add the skill to your project's `.claude/settings.json` under `includedFiles` pointing at `skills/pocketbase-best-practices/AGENTS.md`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pocketbase-best-practices | 1,028 | PocketBase schema design, API rules, auth, SDK usage, queries, realtime, files and deployment. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

PocketBase is fast to start and easy to misconfigure: open API rules, insecure auth flows and N+1 query patterns are the classic failures. This skill gives an agent 64 prioritized rules so it can design collections and access control the way a seasoned PocketBase engineer would.

Because the rules are split into individual files plus a compiled AGENTS.md, an agent can load the right rule for the task instead of a wall of text, and the build step regenerates the compiled document from source. The deployment rules cover reverse proxies, rate limiting, backups and SQLite considerations, which are exactly the items that bite in production.

## Usage

| You say | What happens |
|---|---|
| "Design a PocketBase schema for a multi-tenant SaaS app" | Applies collection design rules for organizations, members and projects. |
| "Set up relations between users and posts" | Applies collection relation rules with proper cascade options. |
| "Write API rules for a private notes app" | Applies rules so users can only see and edit their own notes. |
| "Add Google OAuth2 login" | Applies authentication rules for the OAuth2 flow. |
| "I am getting N+1 queries loading posts with authors" | Applies query performance rules to fix the N+1 pattern. |
| "Configure Nginx as a reverse proxy for PocketBase" | Applies deployment rules for HTTPS, rate limiting and reverse proxy. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/greendesertsnow/pocketbase-skills/main/skills/pocketbase-best-practices/SKILL.md | head -12
```

The repo ships a build and validate step for the compiled rules document (`npm run build`), which regenerates AGENTS.md from the individual rule files.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pocketbase-best-practices | Pass | Warn | Pass |

The sample covers 1 of 1 indexed listings. The skill carries Pass on the Gen Agent Trust Hub and Snyk, with a single Warn on Socket; review the Socket page before production use.

## Limitations

- Snapshot data, verified 2026-12-17: 1,028 combined installs across 1 indexed listing; 14 GitHub stars; MIT license; last pushed 2026-08-23. Counts drift over time.
- The rules target PocketBase v0.40 and JS SDK v0.28; older versions are supported from v0.36+, but newer releases may drift.
- The skill is guidance, not a substitute for testing auth and access control against your own data model.
- The compiled AGENTS.md is generated; edit the individual rule files and run npm run build rather than editing the compiled output.

## Related

- [Supabase Server Skill - Edge Function Auth Setup](/hermes/skills/catalog/supabase-server-skills-setup)
- [Hermes Supabase Skills - CorpusIQ Docs](/hermes/skills/catalog/supabase)
- [InsForge Skills - AI App Backend-as-a-Service Suite Setup](/hermes/skills/catalog/insforge-skills-setup)
- [Turso Skills - SQLite-Compatible Database Engineering](/hermes/skills/catalog/turso-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prioritize the Critical categories first: collection design, API rules and authentication.
- Edit individual rule files and run npm run build to regenerate AGENTS.md.
- Keep the compiled AGENTS.md referenced from .claude/settings.json for Claude Code projects.
- Re-check API rule behavior against your data model before shipping, since rules are context-specific.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
