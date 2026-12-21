---
title: "Surreal Skills - SurrealDB 3 Agent Skill Setup"
description: "24601/surreal-skills: 0.2K combined installs across 1 listing; expert SurrealDB 3 skill for SurrealQL, modeling, graph and vector search."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/24601-surreal-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "surrealdb", "database", "graph", "vector search"]
---

# Surreal Skills - Setup Guide

**Source:** [24601/surreal-skills](https://www.skills.sh/24601/surreal-skills) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 35 stars, MIT license, `main` branch, last pushed 2026-06-17, root `SKILL.md` plus `.github/skills/surrealdb/SKILL.md`, a `rules/` reference tree and `scripts/` helpers (51 files).
**Category:** Database / SurrealDB
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

surreal-skills is an expert SurrealDB 3 skill for AI coding agents, tracking SurrealDB v3.1.4+. It covers SurrealQL, multi-model data modeling, graph traversal, vector search (HNSW and DiskANN), security and permissions, deployment, performance tuning, SDK integration, WASM extensions and the wider ecosystem.

The single indexed listing (surrealdb) is backed by a `rules/` tree of 20 reference files and Python scripts (onboard, doctor, schema, check_upstream) that run prerequisite checks, health checks, schema introspection and upstream drift detection. It publishes to skills.sh, ClawHub and GitHub, and ships a Copilot-native skill at `.github/skills/surrealdb/SKILL.md`.

## Installation

For Claude Code, install globally with auto-confirm:

```bash
npx skills add 24601/surreal-skills -a claude-code -g -y
```

The universal form works with all supported agents:

```bash
npx skills add 24601/surreal-skills
```

Alternatively clone and verify manually: `git clone https://github.com/24601/surreal-skills.git ~/.claude/skills/surrealdb` then run `uv run scripts/doctor.py --check`. The scripts require Python 3.10+, `uv` and the `surreal` CLI.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| surrealdb | 242 | Expert SurrealDB 3 skill for SurrealQL, modeling, graph queries, vector search and deployment. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

SurrealDB compresses several databases into one: document, graph, vector and time-series models in a single SurrealQL statement. That power is the reason the reference exists: the rules tree separates the language (surrealql), the modeling patterns (data-modeling), graph traversal, vector search, security and deployment into files an agent can load on demand rather than one giant prompt.

The scripts are the transferable engineering pattern: a health-check and schema-introspection pair that outputs machine-readable JSON to stdout and Rich-formatted output to stderr, with a `--check` pass/fail mode and PEP 723 inline dependencies. The skill also declares its security properties in frontmatter (no_network, no_credentials, scripts_auditable and the like), which is a lightweight convention worth copying for any agent skill that ships scripts.

## Usage

| You say | What happens |
|---|---|
| "Model a social graph in SurrealDB" | The graph-queries rule drives RELATE edges and traversal without JOINs. |
| "Set up vector search for RAG" | The vector-search rule configures HNSW or DiskANN indexes and similarity queries. |
| "Check my SurrealDB instance" | `uv run scripts/doctor.py --check` returns a pass/fail health result. |
| "Introspect the schema" | `uv run scripts/schema.py introspect` dumps tables, fields, indexes and accesses. |
| "Migrate Postgres into SurrealDB" | The surreal-sync rule covers CDC, schema translation and conflict resolution. |
| "Extend the database with custom functions" | The surrealism rule walks the Rust-to-WASM extension workflow. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/24601/surreal-skills/main/SKILL.md | head -12
```

Confirm both skill manifests exist on the `main` branch (root `SKILL.md` and `.github/skills/surrealdb/SKILL.md` for Copilot), then run `uv run scripts/doctor.py --check` after install to verify the `surreal` CLI and server connectivity.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| surrealdb | Pass | Pass | Fail |

The sample covers the single indexed listing. It passes the Gen Agent Trust Hub and Socket but carries a Snyk Fail. The scripts connect to a user-specified SurrealDB endpoint and accept SURREAL_USER and SURREAL_PASS for auth, and the skill declares no_network false and no_credentials false, so review the scripts and use non-default credentials in production.

## Limitations

- Snapshot data, verified 2026-12-20: 242 combined installs across 1 indexed listing; 35 GitHub stars; MIT license; last pushed 2026-06-17. Counts drift over time.
- It is a single skill with a single listing; the sub-skill directories (surrealism, surreal-sync, surrealfs, surrealkit, surrealmcp) are references, not separate indexed skills.
- The Snyk verdict is Fail; the README's own examples use root/root credentials and are labeled for local development only.
- The skill tracks SurrealDB v3.1.4+ and can lag newer upstream releases; check_upstream.py reports drift against its snapshot sources.
- SurrealML is documented as preview or unstable, with a GitHub-versus-PyPI version boundary and a native-library download warning.

## Related

- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [Debug Skill - Interactive Debugger for Coding Agents](/hermes/skills/catalog/almogbaku-debug-skill-setup)
- [Council Skills - Multi-Model Code Review and Build Setup](/hermes/skills/catalog/chaseai-yt-council-setup)
- [earshot - Sound Effects for Coding Agents](/hermes/skills/catalog/earshot-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load only the rule file you need (for example rules/vector-search.md) rather than the whole reference tree for one task.
- Use `uv run scripts/doctor.py --check` as a CI-style gate before trusting an instance.
- Prefer `schema.py export --format surql` to reproduce a schema as DEFINE statements.
- Never use the README's root/root examples against production or shared instances.
- Run `check_upstream.py --stale` before a big task to see which upstream docs moved since the snapshot.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
