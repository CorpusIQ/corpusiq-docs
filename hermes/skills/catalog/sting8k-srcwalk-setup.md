---
title: "Srcwalk - Code Navigation for AI Agents Setup"
description: "sting8k/srcwalk: 0.2K combined installs across 1 listing; a tree-sitter code navigator for exact reads, symbol search, callers, callees and deps."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sting8k-srcwalk-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "code navigation", "tree-sitter"]
---

# Srcwalk - Setup Guide

**Source:** [sting8k/srcwalk](https://www.skills.sh/sting8k/srcwalk) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 70 stars, MIT license, `main` branch, last pushed 2026-09-06, one skill at `skills/srcwalk/` beside the Rust binary crate, 223 files.
**Category:** Code navigation for AI agents (exact reads, symbol search, callers/callees, deps, impact)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

srcwalk is a single-binary code navigation CLI for AI agents, built in Rust on tree-sitter. It reads files and line ranges exactly, discovers symbols, traces callers and callees, inspects dependencies, and builds evidence packets for context, review and impact assessment. The one indexed listing is the installable skill at `skills/srcwalk/SKILL.md`, which bootstraps an agent to the version-matched guide embedded in the installed binary.

The tool installs via npm, crates.io or a prebuilt binary, and needs zero configuration. Structural support spans Rust, TypeScript/TSX, JavaScript, Python, Go, Java/Scala/Kotlin, C/C++, Ruby, PHP, C#, Swift, Elixir, CSS, SCSS and Less, with HTML, Markdown and reStructuredText document navigation.

## Installation

```bash
npm install -g srcwalk
# or from source
cargo install --git https://github.com/sting8k/srcwalk --locked
```

The README's preferred agent integration adds a system-prompt line to prefer srcwalk over grep and cat; the installable skill is the fallback:

```bash
npx skills add sting8k/srcwalk
```

After installing the CLI, `srcwalk guide` prints the full embedded, version-matched agent guide.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| srcwalk | 245 | The agent's code navigator: repo maps, token-aware large-file reads, symbol search, callers/callees, deps, impact checks and drill-ins. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A Hermes agent doing code work spends most of its context on reads, and the default tools (cat, grep, find) are line- and text-oriented rather than structure-aware. srcwalk gives token-aware reads and tree-sitter outlines, so an agent asks for a symbol or a bounded section instead of paging a whole file into context.

The evidence-packet design maps to how agents should reason: a context packet bundles a Flow Map, scoped name occurrences and a call neighborhood, and a review packet summarizes changed files and symbols. Bounded, token-capped output keeps navigation cheap enough to run before every edit, and the discover and trace commands replace ad-hoc grep chains for callers, callees and dependencies.

## Usage

| You say | What happens |
|---|---|
| "Read src/auth.ts around handleAuth" | Runs srcwalk src/auth.ts --section handleAuth for a bounded read. |
| "Who calls this function?" | Runs srcwalk trace callers <symbol> --scope src/. |
| "What does this function call?" | Runs srcwalk trace callees <symbol> --detailed --scope src/. |
| "Summarize my staged changes" | Runs srcwalk review --staged for a changed-evidence packet. |
| "Give me the project skeleton" | Runs srcwalk overview --scope src/ for a token-aware map. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/sting8k/srcwalk/main/skills/srcwalk/SKILL.md | head -8
```

After installing the CLI, `srcwalk guide` prints the embedded, version-matched agent guide, which confirms the binary is working.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| srcwalk | Pass | Pass | Pass |

The single sampled skill passes all three scanners with no Warn or Fail cells.

## Limitations

- Snapshot data, verified 2026-12-30: 245 combined installs across 1 indexed listing; 70 GitHub stars; MIT; last pushed 2026-09-06. Counts drift over time.
- There is a single indexed listing, so the security sample is one skill.
- Static call graphs miss indirect dispatch, reflection, macros and very large files, as the README notes.
- The tool is a compiled Rust binary; agents install it once per machine, not per project.

## Related

- [Floorplan Skill - Codebase Map Setup](/hermes/skills/catalog/haydenschmitty-floorplan-setup)
- [Octocode Skills - Code Research Platform Setup](/hermes/skills/catalog/bgauryy-octocode-setup)
- [Nia Skill - Code and Docs Indexing Setup](/hermes/skills/catalog/nozomio-nia-skill-setup)
- [Graphify - Codebase Knowledge Graph Setup](/hermes/skills/catalog/graphify-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Add the README's system-prompt line so the agent prefers srcwalk over grep and cat; use the skill only as a fallback.
- Run `srcwalk guide` once after install; it is the version-matched source of truth for routing.
- Use token budgets (--budget) on context and review packets to keep navigation cheap.
- Prefer `--section` and line ranges over full-file reads for large files.
- Treat scoped occurrences as structural candidates, not binding resolution; verify exact edges with trace commands.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
