---
title: "jscpd - Copy-Paste Detector Skills Setup"
description: "kucherenko/jscpd: 9.2K combined installs across 5 indexed listings; copy-paste detector skills for refactoring, migration and codebase comparison."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kucherenko-jscpd-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "duplicate code", "refactoring", "code quality"]
---

# jscpd - Setup Guide

**Source:** [kucherenko/jscpd](https://www.skills.sh/kucherenko/jscpd) via skills.sh - 9.2K combined installs across 5 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 6,734 stars, MIT license, `master` branch, last pushed 2026-12-23, skills under `skills/<name>/SKILL.md` (5 skill directories), 1,184 files.
**Category:** Code quality / duplicate code detection (refactoring, code migration, codebase comparison)
**Quality Tier:** 🟡 Yellow. 5 of 5 sampled skills, 3 scanners each: 14 Pass, 1 Warn, 0 Fail.

jscpd is a duplicate code detector for 220+ languages with a Rust engine, shipped as a self-contained binary plus an MCP server, a token-efficient AI reporter and a GitHub Action. The kucherenko/jscpd skills suite packages that tool for coding agents: five skills that teach an agent how to run jscpd and act on what it finds.

The top listings split into the tool reference (jscpd) and the guided workflows that use it: dry-refactoring removes copy-paste duplication, codebase-refactoring runs a broader health pass, code-migration ports code between languages and compare-codebases checks two implementations for parity.

## Installation

The jscpd engine itself installs several ways; the agent skills install through skills.sh. The skills.sh listing command is:

```bash
npx skills add kucherenko/jscpd
```

To install a specific skill, the README documents the per-skill form:

```bash
npx skills add kucherenko/jscpd --skill jscpd
npx skills add kucherenko/jscpd --skill dry-refactoring
```

The jscpd engine is separate from the skills: install it with `curl -fsSL https://jscpd.dev/install.sh | bash` (macOS or Linux), `npm install -g jscpd`, or run it once without installing via `npx jscpd .`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| dry-refactoring | 4,669 | Guided workflow to eliminate copy-paste duplication jscpd detects, using extract function, parameterize, module, constant and base class strategies. |
| jscpd | 3,054 | Copy-paste detector reference for 220+ languages: exact, renamed and near-miss clones, duplication percentages and refactoring hotspots. |
| codebase-refactoring | 864 | Three-part health pass: fix duplicated code, remove or refactor dead code, then simplify the largest and most complex files. |
| code-migration | 291 | Port a library or app to another language function by function, tests first, with a coverage map binding functions to their tests. |
| compare-codebases | 287 | Compare two folders function by function with jscpd --compare and explain which functions one side has and the other lacks. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Duplicate code is one of the most common sources of drift in a codebase, and jscpd gives an agent a deterministic way to find it across 224 formats instead of eyeballing diffs. The skills wrap the tool so an agent reaches for the right flags and follows a repeatable workflow rather than inventing one. dry-refactoring and codebase-refactoring turn raw clone reports into an ordered refactoring plan, which is exactly the step most generic tooling skips. code-migration and compare-codebases extend the same engine to ports and cross-platform parity, giving an agent a coverage map instead of a guess about what is left to port. Because jscpd also ships an MCP server and an AI reporter, the findings fit into an agent loop without burning context on console output.

## Usage

| You say | What happens |
|---|---|
| "Find and fix code duplication in this repo" | Runs jscpd and drives the dry-refactoring workflow to remove exact, renamed and near-miss clones. |
| "Clean up this codebase" | Runs the codebase-refactoring pass: duplication, then dead code, then the largest and most complex files. |
| "Port this Python library to Rust" | code-migration moves functions one at a time, tests first, tracking progress with jscpd --compare. |
| "Compare our iOS and Android apps" | compare-codebases pairs functions across folders and reports which side is missing what. |
| "Show me the duplicated code in this project" | Runs jscpd and reports clones, duplication percentage and refactoring hotspots. |
| "Check this snippet against the codebase for clones" | Uses the jscpd MCP server to check a snippet for all four clone types. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/kucherenko/jscpd/master/skills/jscpd/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/kucherenko/jscpd/master/skills/dry-refactoring/SKILL.md | head -20
```

After installing, confirm the five skill directories exist under `skills/` and read each SKILL.md frontmatter description to confirm the trigger wording. With the engine installed, run `jscpd /path/to/code` to confirm the binary scans a project.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| dry-refactoring | Pass | Pass | Pass |
| jscpd | Pass | Warn | Pass |
| codebase-refactoring | Pass | Pass | Pass |
| code-migration | Pass | Pass | Pass |
| compare-codebases | Pass | Pass | Pass |

The sample covers all 5 indexed listings. Four skills pass every scanner; the jscpd reference carries one Socket Warn. The skills are prompt-and-workflow instructions, while the riskier surface is the jscpd binary and its MCP server, so re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 9,165 combined installs across 5 indexed listings; 6,734 GitHub stars; MIT; last pushed 2026-12-23. Counts drift over time.
- The skills teach an agent how to use jscpd, but the jscpd engine must be installed separately; adding the skills does not fetch the binary.
- Type-3 and Type-4 clone detection, semantic clones and codebase comparison are opt-in or experimental passes that need extra flags or an embedding model.
- Most workflows assume the jscpd binary is on PATH, so an agent without the engine installed can only read the guidance.

## Related

- [GitNexus - Code Intelligence Engine Skills Setup](/hermes/skills/catalog/abhigyanpatwari-gitnexus-setup)
- [DotNet Claude Kit - .NET 10 Engineering Setup](/hermes/skills/catalog/codewithmukesh-dotnet-claude-kit-setup)
- [earshot - Sound Effects for Coding Agents](/hermes/skills/catalog/earshot-setup)
- [Alchemy Skills - Blockchain API and MCP Setup](/hermes/skills/catalog/alchemy-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the jscpd engine first (`npm install -g jscpd`), then add the skills; the workflows invoke the binary.
- Start with dry-refactoring for a single duplication fix, then run codebase-refactoring when you want the broader health pass.
- Run `jscpd --compare <src> <dst>` before starting a migration so code-migration has a coverage map to work from.
- Ask for the AI reporter (`--reporters ai`) when you want token-efficient clone output in an agent loop.
- Prefer `jscpd . --baseline-from-ref origin/main --fail-on-new-clones 0` in CI so only new duplication fails the build.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
