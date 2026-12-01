---
title: "Runable Memory - Agent Memory Store Setup"
description: "runablehq/memory: 2.4K combined installs. The mem agent memory skill: remember, recall and forget with full-text search over a local SQLite database."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/runablehq-memory-setup/"
robots: "index,follow"
last_updated: "2026-11-30"
tags: ["hermes skill", "agent skill", "skill setup", "agent memory", "sqlite", "full-text search"]
---

# Runable Memory - Setup Guide

**Source:** [runablehq/memory](https://www.skills.sh/runablehq/memory) via skills.sh - 2.4K combined installs across 1 indexed listing; first seen 2026-11-30 (Nov 30 evening sweep)

**GitHub:** [runablehq/memory](https://github.com/runablehq/memory), 6 stars, no LICENSE file, branch main, last pushed 2026-03-21, not archived. The mem skill lives in skill/SKILL.md at the repo root.

**Category:** Agent Memory - persistent note, fact, decision and snippet storage with full-text search

**Quality Tier:** 🔵 single skill, 6 GitHub stars and no LICENSE file; all three scanners pass but the repo is lightly adopted.

runablehq/memory publishes one skill, mem, described on skills.sh as a memory skill for your agents. It is a small TypeScript CLI with three operators (remember, recall, forget) backed by a local SQLite database with FTS5 full-text search, stored at ~/.mem/mem.db. Memories can carry tags, titles and attached images, and the CLI can emit JSON for downstream tooling.

The recommended install is a single npx skills command that installs the mem skill globally for all your agents; a manual path builds the CLI with bun. The repo is a compact 16-file TypeScript project with a test suite (src/store.test.ts), but it carries no LICENSE file and has only 6 GitHub stars.

## Installation

```bash
npx skills add runablehq/memory --all --global
```

This installs the mem skill for all your agents via skills.sh; your agent then knows how to store and recall information across sessions.

Manual install, which requires bun:

```bash
bun build --compile src/cli.ts --outfile dist/mem
cp dist/mem ~/.local/bin/mem
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| mem | 2,397 | Storing and retrieving memories (notes, facts, decisions, snippets, images) with full-text search over a local SQLite database |

No indexed listings fall below the threshold.

## Why This Matters for Hermes Agents

mem is a minimal, single-purpose answer to how an agent remembers things between sessions. Instead of a plugin or an external service, it is a three-operator CLI (remember, recall, forget) over a local SQLite file with FTS5 full-text search, so recall stays fast and the data stays on your machine. The skill's own guidance encodes good memory hygiene: tag consistently, search before asking the user, store decisions with their reasoning, and keep each memory atomic. For a Hermes agent builder, it is a clean reference for wrapping a small CLI as a skill, with a focused frontmatter description, a short command set and best practices rather than a sprawling instruction surface. The JSON output flag also makes it composable with shell tooling, so memories can be piped into jq or another step in an agent loop. It does one thing and does not try to become a knowledge graph or a hosted platform.

## Usage

| You say | What happens |
|---|---|
| "mem + 'user prefers dark mode' --tag prefs" | Stores the memory under the prefs tag |
| "mem 'deploy'" | Full-text search recalls memories matching deploy |
| "mem 7sjtNVyZrNIa" | Returns the full content of the memory with that ID |
| "mem --tag prefs" | Lists memories filtered to the prefs tag |
| "mem 'api' --limit 5 --json" | Returns up to five JSON results for parsing |
| "mem - 7sjtNVyZrNIa" | Forgets the memory with that ID |

## Verification

After install, confirm the CLI is on your PATH and round-trips a memory:

```bash
which mem
mem + "installation check" --tag test
mem "installation check"
```

Review the SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/runablehq/memory/main/skill/SKILL.md
```

Memories are stored locally in ~/.mem/mem.db (SQLite with FTS5 full-text search).

## Security

skills.sh verdicts for sampled skills (verified 2026-11-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| mem | Pass | Pass | Pass |

The single sampled skill returned Pass from all three scanners. The repo carries no LICENSE file, so confirm licensing before production use or redistribution.

## Limitations

- Snapshot data, verified 2026-11-30: 2,397 combined installs across 1 indexed listing; 6 GitHub stars; no license; last pushed 2026-03-21. Counts drift over time.
- The manual install path requires bun; the npx skills install avoids that dependency.
- Memory lives only in a local SQLite file (~/.mem/mem.db) with no sync, backup or encryption documented.
- No LICENSE file: treat as source-available and confirm before production embedding or redistribution.
- A single lightly-adopted skill (6 stars) despite clean scanner results; install counts are skills.sh metrics.

## Related

- [AgentMemory Setup - Persistent Memory for Hermes Agents](/hermes/skills/catalog/agentmemory-setup)
- [Basic Memory Skills - Agent Knowledge Graph Suite Setup](/hermes/skills/catalog/basic-memory-skills-setup)
- [Mnemosyne Hermes Memory Providers - Local-First Agent Memory Setup](/hermes/skills/catalog/mnemosyne-hermes-memory-providers-setup)
- [Hermes Memory Stack Setup](/hermes/skills/catalog/hermes-memory-stack-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Tag consistently with lowercase descriptive tags (prefs, deploy, db) so full-text search and tag filters stay useful.
- Search before asking: have the agent check mem for stored context before asking the user again.
- Store decisions with their reasoning, not just the outcome, so later recalls explain why.
- Keep one concept per memory for better searchability.
- Prefer the npx skills install over the manual bun build unless you need to pin a specific binary.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
