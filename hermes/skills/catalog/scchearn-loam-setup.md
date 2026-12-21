---
title: "Loam - Workflow and Memory Skills for Coding Agents Setup"
description: "scchearn/loam: 3.8K combined installs across 23 listings; workflow skills for coding agents to plan, execute and keep a persistent knowledge base."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/scchearn-loam-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "workflow", "agent memory", "knowledge base"]
---

# Loam - Setup Guide

**Source:** [scchearn/loam](https://www.skills.sh/scchearn/loam) via skills.sh - 3.8K combined installs across 23 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-12-11, skills at `skills/loam-<name>/SKILL.md` grouped under `loam-ground`, `loam-memory` and `loam-work`, plus a Rust CLI, Node integration layer and federation broker (510 files).
**Category:** Workflow / agent memory
**Quality Tier:** 🟡 Yellow. No parsed skills.sh verdicts for the sampled skill; treat as community code pending your own review.

Loam is a set of workflow skills that gives AI coding tools a shared way to plan work, research questions, remember project knowledge and pick up where a previous session stopped. The durable parts are plain Markdown, so the knowledge base stays useful when you change tools or machines.

The 23 skills are namespaced `loam::<name>` and grouped by purpose: plan and execute (spec, plan, start, resume, checkpoint), goals and decisions, project memory (add, query, amend, normalize, lint, review, seal, promote), code understanding (ingest and sync a code graph) and setup (wiki scaffold, Obsidian vault). A private native runtime supplies workspace state and hook delivery, with automatic session delivery in Claude Code, Codex CLI and OpenCode.

## Installation

Install from any directory with the npm command:

```bash
npx @scchearn/loam install
```

`install` installs the skills globally, downloads the private native runtime and configures detected coding tools for your user account. It does not add anything to `PATH`. By default it asks which detected tools to configure; use `--yes` for an unattended install or `--dry-run` to preview without downloads or changes:

```bash
npx @scchearn/loam install --yes
npx @scchearn/loam install --dry-run
```

Update an existing install, or check it without changing it:

```bash
npx @scchearn/loam update
npx @scchearn/loam doctor
```

Start a new coding session after setup so the tool can load the new skills and integration.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| loam-using | 190 | Always-on routing protocol for the loam namespace: routes goals and work to the right skill and lists cross-cutting rules. |
| loam-linting-memory | 188 | Health-check existing memory: find orphan pages, broken cross-links and stale claims, with safe local fixes. |
| loam-learning-from-session | 186 | Review the session for durable learnings and route each to a wiki page, guidance file, checkpoint, plan or discard. |
| loam-adding-to-memory | 183 | Integrate a source file or conversation into topic, entity, concept and analysis pages in memory. |
| loam-resuming | 182 | Resume work after a pause: read the latest checkpoint chain, verify state and report the safest next step. |
| loam-starting | 181 | Begin or resume a plan file, including mixed local and hcom-delegated execution, keeping plan state accurate. |
| loam-scaffolding-wiki | 181 | Create or extend an Obsidian-friendly markdown wiki scaffold before adding sources. |
| loam-planning | 181 | Turn an approved spec into an execution-ready plan with ordered, verifiable steps. |
| loam-checkpointing | 181 | Write a compact resumable checkpoint note under wiki/checkpoints/ when pausing or handing off. |
| loam-querying-memory | 180 | Answer questions against existing memory, citing pages, with summaries and reusable analyses. |
| loam-ingesting-codebase | 180 | Ingest a codebase into memory as code pages connected by wiki links, resumable per file. |
| loam-reviewing-memory | 179 | Surface and classify open questions, contradictions, stale claims and knowledge gaps in memory. |
| loam-amending-memory | 179 | Correct or update wiki content when newer evidence shows it is wrong, stale or contradicted. |
| loam-normalizing-memory | 178 | Retrofit an existing memory corpus to Obsidian-friendly note-graph conventions. |
| loam-writing-spec | 177 | Research context, APIs and options, then write a specs/<slug>.md ready for planning. |
| loam-auditing-guidance | 177 | Audit, prune and improve AGENTS.md, CLAUDE.md and related guidance files. |

The remaining 7 indexed listings range from 23 to 176 installs.

## Why This Matters for Hermes Agents

The core problem Loam solves is context loss across sessions: an agent that plans, executes and learns in one conversation forgets all of it the next. Loam turns those ephemeral decisions into a persistent Markdown knowledge base plus checkpoints, so a fresh session can resume instead of rediscovering.

The design is deliberately tool-agnostic. The durable parts are plain Markdown rather than a proprietary store, so the knowledge survives switching from one coding tool to another, and the native runtime is a separate concern from the skills themselves. Builders who want portable agent memory without locking into a vendor will find the model directly reusable.

The namespace routing pattern is also worth copying: one `loam::using` entry point delegates to the right specialised skill rather than forcing the agent to remember 23 distinct triggers. That keeps each skill small enough to load only when it runs, which the repo tracks against the agentskills.io size budgets.

## Usage

| You say | What happens |
|---|---|
| "Save what we learned this session" | `loam::learning-from-session` reviews the session and routes durable learnings to the right destination. |
| "What does the project say about our deployment process?" | `loam::querying-memory` answers from the wiki and cites the pages that support it. |
| "Resume where we left off yesterday" | `loam::resuming` reads the latest checkpoint chain and reports the safest next step. |
| "Write a plan for this approved spec" | `loam::planning` compiles the spec into ordered, verifiable implementation tasks. |
| "Add this design doc to the knowledge base" | `loam::adding-to-memory` integrates the source into topic, entity, concept and analysis pages. |
| "Ingest this codebase" | `loam::ingesting-codebase` walks the tree and writes code pages connected by wiki links. |

## Verification

Confirm the router skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/scchearn/loam/main/skills/loam-using/SKILL.md | head -12
```

After installing, run `npx @scchearn/loam doctor` to check the installation without changing it, and start a new coding session so the tool loads the skills and integration. The README notes that `install`, `update` and `setup` are different operations, so use `update` for an existing install rather than re-running `install`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| loam::using | not parsed | not parsed | not parsed |
| loam::linting-memory | not parsed | not parsed | not parsed |
| loam::learning-from-session | not parsed | not parsed | not parsed |
| loam::adding-to-memory | not parsed | not parsed | not parsed |
| loam::resuming | not parsed | not parsed | not parsed |
| loam::starting | not parsed | not parsed | not parsed |
| loam::scaffolding-wiki | not parsed | not parsed | not parsed |
| loam::planning | not parsed | not parsed | not parsed |
| loam::checkpointing | not parsed | not parsed | not parsed |
| loam::querying-memory | not parsed | not parsed | not parsed |
| loam::ingesting-codebase | not parsed | not parsed | not parsed |
| loam::reviewing-memory | not parsed | not parsed | not parsed |
| loam::amending-memory | not parsed | not parsed | not parsed |
| loam::normalizing-memory | not parsed | not parsed | not parsed |
| loam::writing-spec | not parsed | not parsed | not parsed |
| loam::auditing-guidance | not parsed | not parsed | not parsed |
| loam::initializing-vault | not parsed | not parsed | not parsed |
| loam::configuring-agents | not parsed | not parsed | not parsed |
| loam::amending-plan | not parsed | not parsed | not parsed |
| loam::syncing-code-graph | not parsed | not parsed | not parsed |

The sample covers 20 of 23 indexed listings. skills.sh returned `not parsed` for every scanner on every sampled skill, so there are no Pass, Warn or Fail verdicts to report yet; the repository ships a Rust runtime and Node integration, so review those before production use.

## Limitations

- Snapshot data, verified 2026-12-21: 3,829 combined installs across 23 indexed listings; 1 GitHub star; MIT license; last pushed 2026-12-11. Counts drift over time.
- skills.sh parsed no security verdicts for any sampled skill, so there is no third-party verdict to lean on; treat the runtime and integration code as community code pending your own review.
- Installing the skills also downloads a private native runtime whose binaries are published with a SHA-256 checksum, but the runtime itself is not independently audited here.
- Federation uses a self-hosted MQTT broker with mutual TLS, which is an additional deployment and certificate-management burden if you enable it.
- The repo is early (1 star, small install counts), and the skill index names use `loam::` namespaces while the on-disk directories use `loam-<name>`; the two are the same skills under different spellings.

## Related

- [claude-mem - Persistent Memory for Coding Agents Setup](/hermes/skills/catalog/claude-mem-setup)
- [GSD Core - Spec-Driven Development Workflow Skills](/hermes/skills/catalog/gsd-core-setup)
- [Continuous Claude - Context Management for Claude Code Setup](/hermes/skills/catalog/parcadei-continuous-claude-v3-setup)
- [GitNexus - Code Intelligence Engine Skills Setup](/hermes/skills/catalog/abhigyanpatwari-gitnexus-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for outcomes in plain language; `loam::using` routes the request to the right workflow so you do not need to memorise the 23 triggers.
- Keep memory maintenance on: background session harvest is enabled by default and commits only the memory paths it wrote, never source files and never pushes.
- Use `--dry-run` on `install` first to preview downloads and changes before committing.
- For local Markdown search with no egress, enable the `qmd` integration; for public code search, `grep` sends queries to a remote service, so enable it only if that is acceptable.
- Seal a verified claim with `loam::sealing-memory` before citing it across sessions so the citation stays trustworthy.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
