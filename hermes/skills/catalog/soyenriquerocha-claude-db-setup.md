---
title: "Claude DB - Multi-Paradigm Database Expert Setup"
description: "soyenriquerocha/claude-db: 2.7K combined installs across 35 listings; multi-paradigm database design, audit and safe migration skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/soyenriquerocha-claude-db-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "database", "sql", "postgres", "schema design"]
---

# Claude DB - Setup Guide

**Source:** [soyenriquerocha/claude-db](https://www.skills.sh/soyenriquerocha/claude-db) via skills.sh - 2.7K combined installs across 35 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 26 stars, MIT license, `main` branch, last pushed 2026-12-10, skills at `skills/<name>/SKILL.md` with 122 files.
**Category:** Database design, audit and migration skills
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 53 Pass, 4 Warn, 3 Fail.

Claude DB is a multi-paradigm database expert for Claude Code that designs schemas, audits them on two never-blended scores (Design & Integrity and Performance & Scale), and plans safe migrations. It covers relational, document, key-value, wide-column, vector, time-series and graph stores, and works fully offline against schema, migration or ORM files.

The suite is a skill-first, three-layer design: command skills (start, design, audit, explain, migrate, fix, next, score, seed, checklist), a `db-orchestrator` that detects the stack and dispatches read-only auditor modules in parallel, and 23 `db-*` modules (M0 through M22) that each emit evidence-backed findings with a runnable verification command. The `fix` skill is the single writer, gated behind explicit per-change confirmation.

## Installation

As a Claude Code plugin (recommended):

```text
/plugin marketplace add soyenriquerocha/claude-db
/plugin install claude-db@claude-db
/reload-plugins
```

Cross-agent (Cursor, Codex, Gemini CLI and others) via Vercel Skills:

```text
npx skills add soyenriquerocha/claude-db
```

The plugin works fully offline (Tier 0, no keys) against your schema, migration or ORM files, or a plain-language description. Live introspection is opt-in: Tier 1 adds a read-only `$DATABASE_URL` or database MCP, and Tier 2 adds runtime stats.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| db-connection-pooling | 86 | Audit connection management: serverless direct connections, transaction-mode pooler misuse, pool sizing. |
| db-normalization | 84 | Audit 1NF through 3NF, repeating groups, partial and transitive dependencies, premature denormalization. |
| db-multitenancy | 81 | Audit tenant data isolation: model fit, tenant_id-leading index, cross-tenant leak risk. |
| audit | 80 | Produce two independent 0-100 scores (Design & Integrity, Performance & Scale) plus a prioritized report. |
| db-security-access | 79 | Audit access control: RLS state, PII handling, encryption at-rest and in-transit, injection exposure. |
| db-indexing | 79 | Audit index coverage: composite column order, covering and partial indexes, foreign keys with no index. |
| checklist | 78 | Render a production-readiness GO/NO-GO grid mapped from audit findings onto a fixed launch checklist. |
| db-types-precision | 77 | Audit column types: money-as-float, timestamptz/UTC, jsonb-as-schema-evasion, charset and collation. |
| db-query-patterns | 77 | Audit query shape: SELECT *, structural N+1, OFFSET vs keyset, non-SARGable predicates. |
| db-migration-safety | 77 | Static migration lint: reversibility, lock level, table rewrites, destructive ops, schema drift. |
| db-index-hygiene | 77 | Audit index bloat: duplicate, redundant and unused indexes that cost write amplification. |
| fix | 77 | Opt-in writer: applies safe, reversible expand-contract migrations after per-change confirmation. |
| db-storage-bloat | 76 | Audit storage operability: VACUUM and autovacuum health, bloat, TXID wraparound, tombstones. |
| db-specialized-fit | 76 | Check vector, time-series/OLAP, graph and search store configuration for the job. |
| db-referential-integrity | 76 | Audit foreign keys: missing FKs, ON DELETE actions, reference cycles, composite-FK mismatches. |
| db-orchestrator | 76 | Orchestrates a full audit: detects the stack, dispatches auditors in parallel, merges findings and scores. |
| db-naming | 76 | Audit naming conventions: casing, pluralization, reserved words, ambiguous identifiers. |
| db-keys | 76 | Audit primary-key strategy: missing PK, surrogate vs natural keys, UUIDv4 vs UUIDv7 and ULID. |
| db-engine-selection | 76 | Recommend a database paradigm and engine for a workload at design time, with the runner-up trade-off. |
| db-defaults-generated | 76 | Audit column defaults and generated columns: wrong defaults, drift-prone duplicated derived values. |
| db-constraints | 76 | Audit NOT NULL, CHECK and UNIQUE constraints, including the over-nullable trap. |
| db-concurrency | 76 | Audit isolation levels, lost updates, SKIP LOCKED and idempotency. |
| stack-detect | 76 | Detect the database stack and paradigm from a schema, ORM model or migrations. |
| score | 76 | Recompute the two never-blended scores from a findings file. |
| migrate | 76 | Lint a migration, or diff two schemas into a migration. |
| introspect | 76 | Read the live catalog or schema snapshot into the audit pipeline. |
| design | 76 | Recommend an engine and draft a schema plus diagram for a new database. |

The remaining 8 indexed listings range from 74 to 75 installs.

## Why This Matters for Hermes Agents

Database reviews are exactly the kind of task where a generalist agent over-claims: it will invent a latency number or skip a check it cannot run. Claude DB is honest by construction, so every finding ships observed evidence and a runnable verification command, magnitudes are banded high/medium/low, and a check that needs a live database says `needs_api` instead of silently passing.

The two-axis scoring is the design idea worth stealing. A schema can be impeccably modeled yet collapse under load, or fast yet corrupt data; by scoring Design & Integrity and Performance & Scale separately, the skill never averages a correctness problem and a performance problem into one misleading number. Severity gating caps an axis at F when a severity-5 failure lands there.

For a builder wiring an agent into database work, the read-only-by-default posture matters as much as the scores: auditors are tool-allowlisted to reads, and the single writer only acts through `/claude-db:fix` after per-change confirmation. That is a clean separation between "tell me what is wrong" and "change it".

## Usage

| You say | What happens |
|---|---|
| "Audit my schema" | Runs audit: detects the stack, dispatches module auditors in parallel, returns two scores plus prioritized findings. |
| "Is this database ready to launch?" | Runs checklist: maps audit findings onto a fixed GO/NO-GO launch grid. |
| "Recommend an engine for my workload" | Runs design or db-engine-selection: recommends a paradigm and engine with the runner-up trade-off. |
| "Why is this query slow?" | Runs explain: a plain-language explainer for a query, table or finding id. |
| "Fix the missing indexes" | Runs fix with a dry-run preview, then applies reversible expand-contract migrations after confirmation. |
| "Is this migration safe?" | Runs migrate or db-migration-safety: lints reversibility, lock level and destructive operations before it runs. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/soyenriquerocha/claude-db/main/skills/audit/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/soyenriquerocha/claude-db/main/skills/design/SKILL.md | head -12
```

The repo's own self-test (`node tests/run.mjs`) runs the zero-dependency helpers over fixture schemas; the skills themselves work as pure Markdown with no install step.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| db-connection-pooling | Pass | Pass | Pass |
| db-normalization | Pass | Pass | Fail |
| db-multitenancy | Pass | Pass | Pass |
| audit | Pass | Pass | Warn |
| db-security-access | Pass | Pass | Fail |
| db-indexing | Pass | Pass | Warn |
| checklist | Pass | Pass | Pass |
| db-types-precision | Pass | Pass | Pass |
| db-query-patterns | Pass | Pass | Pass |
| db-migration-safety | Pass | Pass | Pass |
| db-index-hygiene | Pass | Pass | Pass |
| fix | Pass | Pass | Pass |
| db-storage-bloat | Pass | Pass | Warn |
| db-specialized-fit | Pass | Pass | Pass |
| db-referential-integrity | Pass | Pass | Pass |
| db-orchestrator | Pass | Pass | Fail |
| db-naming | Pass | Pass | Pass |
| db-keys | Pass | Pass | Pass |
| db-engine-selection | Pass | Pass | Warn |
| db-defaults-generated | Pass | Pass | Pass |

The sample covers 20 of 35 indexed listings. The Gen Agent Trust Hub and Socket carry Pass on all 20; Snyk carries 3 Fail (db-normalization, db-security-access, db-orchestrator) and 4 Warn (audit, db-indexing, db-storage-bloat, db-engine-selection). The plugin is read-only by default and ships a PreToolUse hook guarding writes; review the scripts before trusting the scores.

## Limitations

- Snapshot data, verified 2026-12-18: 2,691 combined installs across 35 indexed listings; 26 GitHub stars; MIT license; last pushed 2026-12-10. Counts drift over time.
- Works offline by default (Tier 0); live catalog introspection (Tier 1) and runtime stats (Tier 2) are opt-in and need a read-only `$DATABASE_URL` or database MCP.
- The install index lists 35 listings, while the README documents 23 modules (M0 through M22) plus command and orchestration skills; the remaining indexed names sit below the table threshold.
- Snyk carries 3 Fails and 4 Warns across the sample; the repo ships Node and Python helper scripts, so review them before trusting the scores.
- Read-only by contract: only the `fix` skill writes, only via `/claude-db:fix`, and only after per-change confirmation.

## Related

- [MariaDB Skills - Database Engineering for Agents](/hermes/skills/catalog/mariadb-skills-setup)
- [Microsoft SQL Skills - Azure Database Agent Setup](/hermes/skills/catalog/microsoft-microsoft-sql-setup)
- [Neon AI Development Toolkit - Rules Setup](/hermes/skills/catalog/neondatabase-ai-rules-setup)
- [Convex Skills - Backend and Agent Skills Setup](/hermes/skills/catalog/convex-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `/claude-db:start` first; it asks seven plain questions and recommends what to build, no files needed.
- Prefer `audit`, `explain`, `score`, `next` and `checklist` for read-only work; they never touch files or the database.
- Use `--dry-run` on `fix`; it previews diffs and writes only after you confirm each change.
- Tier 1 introspection is read-only by contract (`default_transaction_read_only=on`, `statement_timeout`, SELECT and catalog reads only).
- Node 18+ and Python 3.10+ run the optional zero-dependency helpers under `scripts/`, such as `node scripts/score.mjs --findings findings.json`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
