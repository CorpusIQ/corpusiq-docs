---
title: "rcmerci Skills - Clojure and Logseq Agent Skills Setup"
description: "rcmerci/skills: 0.2K combined installs across 14 listings; Clojure development and Logseq note-taking skills for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rcmerci-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "clojure", "logseq", "codex"]
---

# rcmerci Skills - Setup Guide

**Source:** [rcmerci/skills](https://www.skills.sh/rcmerci/skills) via skills.sh - 0.2K combined installs across 14 indexed listings; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 4 stars, no LICENSE file, `main` branch, last pushed 2026-04-10, one skill per folder under `skills/<skill>/SKILL.md` plus `src/`, `commands/` and `docs/` Clojure tooling, 45 files.
**Category:** Clojure development and Logseq note-taking skills
**Quality Tier:** 🟡 Yellow. 14 of 14 sampled skills, 3 scanners each: 29 Pass, 1 Warn, 0 Fail.

rcmerci/skills is a small repo of reusable Codex skills for Clojure development and Logseq note-taking, built by the author of a ClojureDocs-to-Logseq import tool. The skills cover Clojure editing and debugging, Malli and babashka CLI work, and the Logseq side: Datascript schema, Electron debugging and querying an imported graph.

Several listings use human-readable names (for example Test-Driven Development (TDD) and Writing Plans) that map to kebab-case folders in the tree, and one listing (logseq-cli) has no SKILL.md in the current tree.

## Installation

The skills.sh listing command is:

```bash
npx skills add rcmerci/skills
```

The README carries no skills CLI command; it manages skills with Babashka instead. After installing Babashka, `bb run link-skills` symlinks repo skills into destination roots (default `~/.agents/skills`), and `bb run unlink-skills` removes them. Set `SKILLS_DEST_ROOTS` and `SKILLS_SOURCE_ROOT` to override.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| logseq-schema | 56 | Logseq Datascript schema, built-in properties/classes and :db/ident discovery for composing or reviewing queries. |
| logseq-cli | 29 | Logseq command-line operations (graph import and query); no SKILL.md counterpart in the current tree. |
| clojure-paren-repair | 26 | Repair unbalanced parentheses, brackets and braces in Clojure, ClojureScript and EDN files. |
| logseq-electron-debug | 11 | Run a Logseq Electron dev build with a remote debugging port and attach Chrome DevTools reliably. |
| Test-Driven Development (TDD) | 7 | Write the test first, watch it fail, then write minimal code to pass before implementing. |
| clojure-debug | 7 | Debug Clojure/ClojureScript at the first sign of unexpected behavior or test failure. |
| Writing Clojure Docstrings | 6 | Write and review Clojure docstrings with markdown, wikilinks, code examples and tables. |
| clojure-malli | 6 | Data validation and coercion with Malli schemas in Clojure. |
| clojure-babashka-cli | 6 | Turn Clojure functions into command-line tools with babashka.cli parsing and subcommands. |
| Writing Plans | 5 | Write detailed implementation plans with exact file paths, code examples and verification steps. |
| Planning Documents | 5 | Name and organize planning documents in docs/agent-guide/. |
| improve-skill | 5 | Analyze coding agent session transcripts to improve existing skills or extract new ones. |
| executing-plans | 5 | Execute a provided implementation plan in controlled batches with review checkpoints. |
| code-simplify | 5 | Simplify, clean up and refactor code for clarity and maintainability. |

No indexed listings fall below the threshold; all 14 appear above.

## Why This Matters for Hermes Agents

The Clojure cluster is small but pointed: clojure-paren-repair fixes the delimiter mismatch errors every Clojure editor hits, clojure-debug routes debugging at the first failing test, and clojure-malli plus clojure-babashka-cli cover the validation and CLI layers most Clojure tools need. For a Hermes agent writing Clojure, that is a coherent starter kit.

The planning cluster is where the repo gets interesting beyond Clojure. Writing Plans produces implementation plans with exact file paths and verification steps for an engineer with no codebase context, executing-plans runs those plans in batches with review checkpoints, and improve-skill turns a session transcript into a better skill. Together they are a loop an agent can use to plan, execute and then sharpen its own skills.

The Logseq cluster is narrower, aimed at maintaining a Datascript-backed graph: logseq-schema grounds queries, and logseq-electron-debug makes the Electron dev build debuggable. The repo is small and unlicensed, so treat it as a reference implementation rather than a supported library.

## Usage

| You say | What happens |
|---|---|
| "Fix the unbalanced parens in this Clojure file" | Loads clojure-paren-repair and repairs the delimiter mismatch. |
| "Validate this data with Malli" | Loads clojure-malli to define and check schemas. |
| "Debug this failing Clojure test" | Loads clojure-debug and starts at the first sign of failure. |
| "Write a plan for this feature" | Loads Writing Plans and produces implementation tasks with exact paths and verification. |
| "Improve a skill from this session" | Loads improve-skill and extracts or updates a skill from the transcript. |
| "Query my Logseq graph" | Loads logseq-schema to ground the Datascript query. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/rcmerci/skills/main/skills/logseq-schema/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/rcmerci/skills/main/skills/clojure-malli/SKILL.md | head -8
```

After installing, confirm the skill folders are present under `skills/` and read each SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| logseq-schema | Pass | Pass | Pass |
| logseq-cli | Pass | Pass | Pass |
| clojure-paren-repair | Pass | Pass | Pass |
| logseq-electron-debug | Pass | Pass | Pass |
| Test-Driven Development (TDD) | not parsed | not parsed | not parsed |
| clojure-debug | Pass | Pass | Pass |
| Writing Clojure Docstrings | not parsed | not parsed | not parsed |
| clojure-malli | Pass | Pass | Pass |
| clojure-babashka-cli | Pass | Pass | Pass |
| Writing Plans | not parsed | not parsed | not parsed |
| Planning Documents | not parsed | not parsed | not parsed |
| improve-skill | Warn | Pass | Pass |
| executing-plans | Pass | Pass | Pass |
| code-simplify | Pass | Pass | Pass |

All 14 indexed listings were sampled, with 29 Pass, 1 Warn and 0 Fail across the three scanners. Four listings (Test-Driven Development (TDD), Writing Clojure Docstrings, Writing Plans and Planning Documents) returned not parsed on all three scanners, so they carry no verdict here. The single Warn lands in improve-skill (Gen Agent Trust Hub).

## Limitations

- Snapshot data, verified 2026-12-25: 179 combined installs across 14 indexed listings; 4 GitHub stars; no LICENSE file; last pushed 2026-04-10. Counts drift over time.
- No LICENSE file in the repo, so treat the code as unlicensed until you confirm terms with the author.
- The install index and the repo tree drift: logseq-cli carries install counts but has no SKILL.md in the current tree, and four listings use human-readable names that map to kebab-case folders.
- Four of the 14 listings returned not parsed on all three security scanners, so they have no verdict here.
- Managing the skills requires Babashka (`bb`); the README has no plain copy-paste install for other agents.

## Related

- [Simplify Code - Skill Setup Guide](/hermes/skills/catalog/simplify-code-setup)
- [Walden - Spec-Driven Development with Executable Proofs](/hermes/skills/catalog/walden-setup)
- [Debug Skill - Interactive Debugger for Coding Agents](/hermes/skills/catalog/almogbaku-debug-skill-setup)
- [GSD Multi Skills - Multi-CLI Workflow Setup](/hermes/skills/catalog/shooootyou-get-shit-done-multi-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `bb run link-skills` once after cloning so the skills appear in your agent roots as symlinks.
- Pair Writing Plans with executing-plans for a plan-then-execute loop with review checkpoints between batches.
- Use improve-skill after a hard session to fold what worked back into the skill itself.
- Note that human-readable listing names map to kebab-case folders; check the tree before referencing a skill by name.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
