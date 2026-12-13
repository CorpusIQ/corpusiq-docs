---
title: "Biome Skills - Toolchain Contributor Setup"
description: "Setup guide for biomejs/biome: 1.4K combined installs across 16 listings; contributor skills for the Biome formatter and linter toolchain."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/biomejs-biome/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "biome", "formatter", "linter", "rust"]
---

# Biome Skills - Setup Guide

**Source:** [biomejs/biome](https://www.skills.sh/biomejs/biome) via skills.sh - 1.4K combined installs across 16 indexed listings; first seen December 2026 (Dec 12, 2026 evening sweep)

**GitHub:** 26,434 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-13. Skills ship in `.agents/skills/` (12 SKILL.md files in the current tree).

**Category:** Contributor skills for the Biome formatter and linter toolchain (parser, formatter, lint rules, type inference, diagnostics, testing).

**Quality Tier:** 🟡 Yellow. 16 sampled skills, 3 scanners each: 46 Pass, 2 Warn, 0 Fail.

biomejs/biome is the repository for Biome, a formatter and linter toolchain for web projects. The 16 skills indexed on skills.sh are not end-user skills for formatting your own code; they are procedural knowledge for AI coding assistants contributing to Biome itself, maintained at `.agents/skills/` and loaded by the agent while working on a Biome checkout.

Each skill is a `SKILL.md` under its own directory. Only the skill's name and description are always in context; the full file loads when the description matches the task, and referenced files load only when needed. Project-wide standards live once in AGENTS.md, and the skills avoid repeating them.

## Installation

```sh
npx skills add biomejs/biome
```

Browse before installing with `npx skills add biomejs/biome --list`, or pull a single skill with `npx skills add biomejs/biome --skill <name>`.

Inside a Biome checkout no install step is needed: the skills are already present at `.agents/skills/`, and AGENTS.md directs the agent to load only the skills relevant to the current task. Those skills apply to contributors working on Biome itself, not to formatting or linting your own projects with the Biome CLI.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| biome-developer | 308 | No SKILL.md in the current .agents/skills/ tree; carries installs but has no repo counterpart. |
| parser-development | 133 | Grammars (.ungram), lexers, parse rules and error recovery. |
| lint-rule-development | 128 | Creating and implementing lint rules and assists, code actions and rule options. |
| formatter-development | 127 | Implementing formatters, IR primitives, comment handling and Prettier comparison. |
| testing-codegen | 124 | Tests, insta snapshots and code generation commands. |
| type-inference | 114 | JavaScript/TypeScript inference and module-graph type queries. |
| diagnostics-development | 114 | Diagnostic messages, advice and code frames. |
| prettier-compare | 73 | CLI tool (packages/prettier-compare) comparing Prettier and Biome formatting output and IR side-by-side. |
| eslint-migrate-options | 61 | ESLint-to-Biome rule option migrators. |

The remaining 7 indexed listings range from 5 to 55 installs.

## Why This Matters for Hermes Agents

Biome's skills encode contributor knowledge that is otherwise spread across a large Rust monorepo: which grammar file to edit, how to register a lint rule and its code actions, how to keep formatter output idempotent, and which snapshot and codegen commands to run. For a Hermes agent asked to change Biome, they replace "read every contributing guide" with "load the one skill whose description matches the task", which is exactly the boundary design the repository documents: keep descriptions specific and avoid overlap so the right skill fires.

The skills also gate correctness. The repository's AGENTS.md requires exact evidence for every claim, a test for every change, and a final review by biome-code-review before a PR opens. The skills make that loop mechanical for an agent, from implementing a rule (lint-rule-development) through snapshots (testing-codegen) to review (biome-code-review).

## Usage

| You say | What happens |
|---|---|
| "Implement a new lint rule" | lint-rule-development covers analyzer queries, semantic bindings, code actions and rule registration. |
| "Change the parser" | parser-development covers .ungram grammars, lexers, parse rules and error recovery. |
| "Fix formatter output" | formatter-development covers IR primitives, layout and Prettier comparison. |
| "Run the right tests" | testing-codegen selects fixtures, quick tests and insta snapshot workflows. |
| "Review my change before the PR" | biome-code-review reviews the diff against business logic and requirements. |
| "Write a changeset" | changeset chooses the release level and edits the .changeset release-note text. |

## Verification

Confirm the skills are present under `.agents/skills/` in a Biome checkout, then probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/biomejs/biome/main/.agents/skills/lint-rule-development/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 12, 2026) - re-check the security pages on skills.sh before production use:

All 16 listings were sampled (16 of 16). Every Gen Agent Trust Hub and Snyk verdict is Pass; two skills (biome-code-review, promote-lint-rules) carry a Socket Warn.

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| biome-developer | Pass | Pass | Pass |
| parser-development | Pass | Pass | Pass |
| lint-rule-development | Pass | Pass | Pass |
| formatter-development | Pass | Pass | Pass |
| testing-codegen | Pass | Pass | Pass |
| type-inference | Pass | Pass | Pass |
| diagnostics-development | Pass | Pass | Pass |
| prettier-compare | Pass | Pass | Pass |
| eslint-migrate-options | Pass | Pass | Pass |
| changeset | Pass | Pass | Pass |
| rule-options | Pass | Pass | Pass |
| biome-code-review | Pass | Pass | Warn |
| pull-request | Pass | Pass | Pass |
| doc-comments | Pass | Pass | Pass |
| syntax-text-handling | Pass | Pass | Pass |
| promote-lint-rules | Pass | Pass | Warn |

## Limitations

- Snapshot data, verified December 12, 2026: 1,358 combined installs across 16 indexed listings; 26,434 GitHub stars; Apache-2.0; last pushed 2026-12-13. Counts drift over time.
- The install index outruns the tree: 4 of 16 listings (biome-developer, prettier-compare, rule-options, pull-request) have no SKILL.md in the current `.agents/skills/` tree. biome-developer and prettier-compare are listed with no repo SKILL.md.
- prettier-compare is a package (`packages/prettier-compare/`) in the monorepo, not a SKILL.md under `.agents/skills/`.
- These are contributor skills for working on Biome itself, not end-user skills for formatting or linting your own projects with the Biome CLI.
- The `.agents/skills/README.md` catalog lists 11 skills; promote-lint-rules has a SKILL.md but is not in that catalog table.

## Related

- [Next.js Agent Skills - Official Vercel Skill Suite Setup](/hermes/skills/catalog/nextjs-agent-skills-setup)
- [Vercel Agent Skills - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/vercel-agent-skills-setup)
- [Wispbit Skills - Code Review Standards Setup](/hermes/skills/catalog/wispbit-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let descriptions decide: keep the skill name and description as the trigger, and let the full SKILL.md plus its references load only on match.
- Pair lint-rule-development with diagnostics-development for message and advice design, and with testing-codegen for fixtures and snapshots.
- For a lint rule rename, run `just gen-rules` and `just gen-configuration`; for an .ungram change, run `just gen-grammar <lang>`.
- Run `just f` and `just l` before committing, then review the complete change with biome-code-review.
- Use `npx skills add biomejs/biome --skill <name>` to pull a single skill instead of the whole set.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
