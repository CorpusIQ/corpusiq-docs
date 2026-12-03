---
title: "PowerSync Agent Skills - Sync Engine Setup"
description: "powersync-ja/agent-skills: 1.4K combined installs across 1 indexed listing, PowerSync offline-first sync, schema, SDK, and debugging guidance."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/powersync-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "powersync", "offline-first", "sync"]
---

# PowerSync Agent Skills - Setup Guide

**Source:** [powersync-ja/agent-skills](https://www.skills.sh/powersync-ja/agent-skills) via skills.sh - 1.4K combined installs across 1 indexed listing

**GitHub:** [powersync-ja/agent-skills](https://github.com/powersync-ja/agent-skills), 23 stars, MIT license, branch main, last pushed 2026-12-01, not archived. The skill lives at skills/powersync/SKILL.md with per-platform reference files under skills/powersync/references/.

**Category:** Databases - PowerSync offline-first sync, schema, SDKs, and debugging

**Quality Tier:** 🟠 Orange. 1 of 1 skills sampled: 2 Pass, 0 Warn, 1 Fail verdicts across the three scanners.

powersync-ja/agent-skills is PowerSync's official agent skill for building and maintaining applications on PowerSync, the offline-first sync engine for local-first apps. It covers cloud and self-hosted setup, sync configuration, client SDKs across JavaScript, React, React Native, Flutter, Kotlin, Swift, .NET, and Rust, backend integration with Supabase, custom Postgres, MongoDB, Azure DocumentDB, MySQL, and MSSQL, schema changes, watch queries, attachments, and debugging.

The skill is written as a guided workflow with a reference library attached: it opens with quick rules and a task-to-reference map, then points to the specific reference file each task needs, so the agent loads only the relevant platform guidance instead of the whole suite.

## Installation

```bash
npx skills add powersync-ja/agent-skills
```

To target a specific agent:

```bash
npx skills add powersync-ja/agent-skills --agent cursor
npx skills add powersync-ja/agent-skills --agent codex
```

Claude Code plugin install:

```
/plugin marketplace add powersync-ja/agent-skills
/plugin install powersync-skills@powersync
```

Gemini CLI install:

```bash
gemini skills install https://github.com/powersync-ja/agent-skills.git --path skills/powersync
```

Update an existing install with `npx skills update`; installed skills do not update themselves.

## What It Provides

skills.sh publishes a single indexed listing for this suite.

| Skill | Installs | Use For |
|---|---|---|
| powersync | 1,430 | PowerSync setup, sync configuration, SDK usage, schema changes, watch queries, and debugging |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

PowerSync is a system where a wrong assumption surfaces late: a table missing a column, an upload queue stalled because a transaction was never completed, or a device stuck on Syncing. This skill turns those failure modes into a checklist the agent applies before and during changes. Its quick rules encode hard-won constraints: never define the id column, use integer columns for booleans, call waitForFirstSync when readiness matters, and always complete a transaction or the upload queue stalls permanently. The task-to-reference map keeps context small: an agent working on a Supabase integration loads the Supabase onboarding reference, while a self-hosted service task loads the service and CLI references. A trim step prunes the per-platform reference files the current repo does not use, so the skill stays lean in long-lived projects.

## Usage

| You say | What happens |
|---|---|
| "Migrate my sync rules to sync streams." | the skill applies the Sync Streams migration guidance and updates sync configuration |
| "Write sync streams that download all user tasks and keep the data on device for one week." | the skill writes the stream filters and retention window |
| "Update my list to use a reactive watch query." | the skill switches the query to a watch or useQuery pattern so the UI updates in real time |
| "Suggest sync streams from my current schema, scoped to the tenant each user belongs to." | the skill reads the schema and proposes tenant-scoped streams |
| "Add an upload endpoint to my backend that accepts client writes." | the skill provides the upload endpoint pattern for write operations |

## Verification

After install, confirm the skill registered:

```bash
npx skills list
```

Review the SKILL.md before relying on it:

```bash
curl -sL https://raw.githubusercontent.com/powersync-ja/agent-skills/main/skills/powersync/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| powersync | Pass | Pass | Fail |

The single sampled skill returned Pass from Gen Agent Trust Hub, Pass from Socket, and Fail from Snyk. The repository README documents this: Snyk's agent-scan flags secret-looking strings and credential-handling wording, and the README lists the false-positive triggers and a scan workflow for contributors.

## Limitations

- Snapshot data, verified 2026-12-02: 1,430 combined installs across 1 indexed listing; 23 GitHub stars; MIT license; last pushed 2026-12-01. Counts drift over time.
- The single Snyk verdict is Fail; Gen Agent Trust Hub and Socket both Pass.
- The skill is single-domain: it only helps with PowerSync and its ecosystem, not general database or sync work.
- It ships reference files for every PowerSync platform, which adds context weight until the trim step prunes unused platforms.
- Some reference files require the @powersync/cli package for CLI commands.

## Related

- [Turso Skills - SQLite-Compatible Database Engineering](/hermes/skills/catalog/turso-setup)
- [DuckDB Skills - Local Analytics for Agents](/hermes/skills/catalog/duckdb-skills-setup)
- [Neon Postgres Skills - Database Design and Performance](/hermes/skills/catalog/neon-postgres-skills-setup)
- [CockroachDB Agent Skills - Operational Database Setup](/hermes/skills/catalog/cockroachdb-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- On first use in a repo, let the skill offer to trim; it detects the platforms the repo uses and prunes unused reference files to keep context small.
- Ask the operator Cloud vs self-hosted and the backend before assuming Supabase.
- Use the PowerSync CLI for config changes rather than hand-writing sync-config.yaml or service.yaml.
- Keep credentials in .env; config uses !env references so secrets never sit in the skill or app code.
- Use Sync Streams for new projects; Sync Rules are legacy.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
