---
title: "CodeGraph - Semantic Code Knowledge Graph Setup"
description: "colbymchenry/codegraph: 3.2K combined installs across 2 listings; a pre-indexed, fully local code graph that auto-syncs to cut tokens and tool calls."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/colbymchenry-codegraph-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "code graph", "semantic code intelligence", "rust"]
---

# CodeGraph - Setup Guide

**Source:** [colbymchenry/codegraph](https://www.skills.sh/colbymchenry/codegraph) via skills.sh - 3.2K combined installs across 2 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 80,905 stars, MIT, `main` branch, last pushed 2026-12-13, 2 skill dirs under `.claude/skills/<name>/SKILL.md` alongside a Rust kernel and MCP server, 2506 files.
**Category:** Code knowledge graph / semantic code intelligence
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 2 Warn, 0 Fail.

CodeGraph is a Rust-powered code knowledge graph that pre-indexes a codebase and auto-syncs on every file change, giving coding agents surgical context with fewer tokens and fewer tool calls, fully local. It supports Claude Code, Cursor, Codex, OpenCode, Hermes Agent, Gemini, Antigravity, Kiro and GitHub Copilot through a CLI plus an MCP server.

The two indexed listings are workflow skills that ride on the CodeGraph install: agent-eval benchmarks retrieval quality on a real codebase, and add-lang wires new tree-sitter language support end to end.

## Installation

The README carries no `npx skills add` command; CodeGraph installs as a self-contained CLI that then wires up your agents. The skills.sh listing command is:

```bash
npx skills add colbymchenry/codegraph
```

The README's own install flow:

```bash
# macOS / Linux
curl -fsSL https://raw.githubusercontent.com/colbymchenry/codegraph/main/install.sh | sh

# or, if you already have Node
npm i -g @colbymchenry/codegraph
```

Then wire your agents and index each project:

```bash
codegraph install
cd your-project
codegraph init
```

`codegraph install` detects and configures your agents (wiring the MCP server into each), and `codegraph init` builds the per-project `.codegraph/` index, which then auto-syncs on every file change.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| agent-eval | 1,884 | Benchmark CodeGraph retrieval quality on a real codebase by comparing agent behavior with vs without CodeGraph. |
| add-lang | 1,321 | Add tree-sitter language support end to end: wire the grammar and extractor, write tests, benchmark extraction quality. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

CodeGraph replaces the grep-and-read loop with a pre-built index, so an agent answering structural questions (how a flow works, what a change could break) spends one tool call instead of dozens. Because the index is local and auto-syncing, there is no network dependency and no stale-index step to remember.

The two skills close the loop: agent-eval lets you measure whether the graph actually improves agent behavior on your codebase, and add-lang lets you extend coverage to a language tree-sitter does not yet index well. For a Hermes agent that spends most of its time navigating a large repository, that combination is a measurable context win rather than a generic suggestion.

## Usage

| You say | What happens |
|---|---|
| "Run /agent-eval to validate this codegraph build" | Benchmarks retrieval quality with vs without CodeGraph on a language's repo. |
| "Add Lua support to codegraph" | Wires the tree-sitter grammar and extractor, writes tests, and benchmarks extraction and retrieval value. |
| "Index my project" | Runs codegraph init to build the local .codegraph index, which auto-syncs on file changes. |
| "How does X reach Y in this codebase?" | codegraph explore returns symbols, call paths and a blast-radius summary in one call. |
| "What would this change break?" | Surveys the call graph for dependents and affected flows from the pre-built index. |

## Verification

Confirm the two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/colbymchenry/codegraph/main/.claude/skills/agent-eval/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/colbymchenry/codegraph/main/.claude/skills/add-lang/SKILL.md | head -12
```

After installing, confirm `codegraph` is on your PATH, then run `codegraph status` and check that a `.codegraph/` directory appears in an initialized project.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| agent-eval | Warn | Pass | Pass |
| add-lang | Pass | Pass | Warn |

The sample covers 2 of 2 indexed listings, with one Warn on agent-eval (Gen Agent Trust Hub) and one Warn on add-lang (Snyk), and no Fails. The install downloads a prebuilt Rust binary and writes MCP server config into your agent, so review the installer before running it on a machine you do not control.

## Limitations

- Snapshot data, verified 2026-12-22: 3,205 combined installs across 2 indexed listings; 80,905 GitHub stars; MIT; last pushed 2026-12-13. Counts drift over time.
- Only 2 listings are indexed even though the repository is a large Rust codebase; the value here is the CodeGraph CLI and MCP server, not a broad skill catalog.
- The skills are authored for Claude Code's `.claude/skills/` layout and slash commands (/agent-eval, /add-lang); other agents get the same workflows through the marker-fenced instructions the installer writes.
- The installer writes MCP server config and edits agent instruction files; uninstall with `codegraph uninstall` rather than deleting files by hand.

## Related

- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [GodotPrompter - Godot 4.x Agent Skills Framework](/hermes/skills/catalog/jame581-godotprompter-setup)
- [LLM Code Skills - Cross-Tool Documentation Pack](/hermes/skills/catalog/llm-code-setup)
- [Stellarlink MyClaude - Multi-Agent Orchestration Setup](/hermes/skills/catalog/stellarlinkco-myclaude-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `codegraph init` once per project; a single global `codegraph install` covers every project you open.
- Use `codegraph explore` for structural questions and trust the returned source rather than re-verifying with grep.
- Check the staleness banner after edits; the index auto-syncs, but a freshly edited file may lag a moment.
- Use agent-eval to measure retrieval quality before rolling CodeGraph out across a team.
- Upgrade with `codegraph upgrade`; it detects how you installed (bundle, npm or npx) and updates in place.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
