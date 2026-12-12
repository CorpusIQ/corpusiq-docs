---
title: "testbud Skills - Agent Harness Testing Setup"
description: "Setup guide for zernie/testbud: 18.4K combined installs across 38 listings; a CLI that grades and tests your agent harness, then ships six skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/zernie-testbud-setup/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "testing", "claude code", "agent harness", "hooks"]
---

# testbud Skills - Setup Guide

**Source:** [zernie/testbud](https://www.skills.sh/zernie/testbud) via skills.sh - 18.4K combined installs across 38 indexed listings; first seen Dec 12, 2026 (Dec 12, 2026 morning sweep)

**GitHub:** 18 stars, MIT license, `main` branch, last pushed 2026-12-12. Six shipped skills at `skills/` (adopt-spec, debug-my-harness, edit-spec, linter-docs, strengthen, test-harness), plus an internal `.claude/skills/` tree of dogfood skills (deep-research, review-docs, add-a-linter, audience-check, code-quality and more) that testbud uses to develop itself.

**Category:** Agent harness testing and validation (CLAUDE.md/AGENTS.md rules, skills, hooks, subagents)

**Quality Tier:** 🟠 Orange - 1 Snyk Fail cell (deep-research) and 8 Snyk Warn cells across 20 sampled verdicts; Gen Agent Trust Hub and Socket Pass on all 20.

testbud is a CLI you run like ESLint or `npm audit` that checks your agent harness - the CLAUDE.md/AGENTS.md rules, skills, subagents and hooks steering your agent - and then tests that they work. `audit` grades the harness from A to F across six categories, `lint` gates the deterministic checks in CI, `test` proves hooks and skills do what they claim, and `eval` measures whether a skill actually helps on a real model. `audit`, `lint`, `test` and `init` use no model and cost nothing; only the optional `eval` and skill-firing checks use one, on the Claude or Codex subscription you already have.

The six skills in `skills/` (edit-spec, strengthen, test-harness, linter-docs, adopt-spec, debug-my-harness) are what `npx testbud init` symlinks into your repo. deep-research and review-docs are indexed on skills.sh too, but live in testbud's internal `.claude/skills/` tree - they are part of how testbud develops itself, not what it installs into your project. The repository carries an MIT license and was last pushed 2026-12-12.

## Installation

```sh
npx testbud init
```

Run it in any repo. It adds `testbud` to devDependencies, links its skills into your repo as one symlink per skill (from `.claude/skills/<name>` to `node_modules/testbud/skills/<name>`, or `.agents/skills/` for Codex), adds hook lines to your harness settings, and adds a CI workflow. If it turned your CLAUDE.md into a spec, `npx testbud eject` hands the file back as you wrote it.

For an agent or CI context, run non-interactively:

```sh
npx testbud init --yes
```

To see the grade first without changing anything:

```sh
npx testbud audit
```

Tests run in a sandbox: macOS has one built in; on Linux install `bubblewrap` and `socat` first, or `npx testbud test` refuses your hook tests and prints the command.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| edit-spec | 2,291 | Edit a testbud .spec.ts to add, modify or remove a rule in a compiled CLAUDE.md or AGENTS.md. |
| strengthen | 2,288 | Upgrade a spec's guidance() rules to enforce() by finding the linter rules that back them. |
| test-harness | 2,277 | Install testbud and test a Claude Code harness by picking the right tier and writing a test that passes. |
| linter-docs | 2,224 | Deep linter reference for authoring or debugging an enforce() rule across ESLint, Ruff, Pylint, RuboCop, Stylelint and Clippy. |
| adopt-spec | 2,053 | Adopt a typed .spec.ts for an existing hand-written CLAUDE.md, non-destructively. |
| debug-my-harness | 1,761 | Read the local flight-recorder ledger (.testbud/runs.jsonl) to diagnose why a skill stopped firing or a hook did not block. |
| deep-research | 765 | Run in-depth, multi-source research that fans out parallel agents and writes full findings to disk so nothing is lost. |
| review-docs | 629 | Review the README or a docs page through several reader personas, each scoring x/5 and naming line-level fixes. |

The remaining 30 indexed listings range from 2 to 439 installs.

## Why This Matters for Hermes Agents

An agent harness breaks silently: a subagent names a tool it does not have, two skills describe themselves too similarly so the agent picks the wrong one, a prose rule is enforced by nothing, and a helper can read your secrets and send them out. testbud turns "trust the CLAUDE.md" into "verify the CLAUDE.md", the way ESLint turns style rules into a CI gate. For a Hermes agent working in a repo, the value is a repeatable, zero-cost check that runs on every push and proves the harness is real before any task depends on it.

The six skills close the loop. edit-spec and adopt-spec manage a typed spec of your instruction file, strengthen turns prose guidance rules into enforceable linter rules, linter-docs is the reference for writing those enforce() rules, test-harness writes and runs a test that a hook actually blocks or a skill actually triggers, and debug-my-harness reads the flight recorder when something stops firing. The audit/lint/test split mirrors agent-loop discipline: audit to see, lint to gate, test to prove.

## Usage

| You say | What happens |
|---|---|
| "Set up testbud in this repo" | `npx testbud init` links the six skills and hooks, then audits stale references and unenforced rules. |
| "Test my skills" | test-harness picks the cheapest kind of test that can answer, writes it and runs it, and saves a real-model result to a file CI can check. |
| "Harden my rules" | strengthen turns prose guidance() rules into real linter-backed enforce() rules. |
| "Add a rule to my CLAUDE.md" | edit-spec edits the .spec.ts and recompiles the instruction file. |
| "Why did my hook stop blocking?" | debug-my-harness reads .testbud/runs.jsonl to show which hook blocked, allowed, or was hijacked. |
| "Audit my repo" | `npx testbud audit` grades the harness from A to F and lists stale references and unenforced rules. |

## Verification

Confirm the skills landed in the agent skills directory after `npx testbud init`, then probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
ls -l .claude/skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/zernie/testbud/main/skills/test-harness/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 12, 2026) - re-check the security pages on skills.sh before production use:

One sampled skill, deep-research, carries a Snyk Fail, and eight carry Snyk Warn cells; the Gen Agent Trust Hub and Socket Pass on all 20 sampled skills.

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| edit-spec | Pass | Pass | Warn |
| strengthen | Pass | Pass | Pass |
| test-harness | Pass | Pass | Warn |
| linter-docs | Pass | Pass | Pass |
| adopt-spec | Pass | Pass | Warn |
| debug-my-harness | Pass | Pass | Warn |
| deep-research | Pass | Pass | Fail |
| review-docs | Pass | Pass | Pass |
| pr-to-lint-rule | Pass | Pass | Warn |
| audit-feedback-loop | Pass | Pass | Pass |
| enforce-rules-format | Pass | Pass | Pass |
| generate-logo | Pass | Pass | Pass |
| code-quality | Pass | Pass | Pass |
| audience-check | Pass | Pass | Pass |
| verify-docs-findable | Pass | Pass | Pass |
| screenshot | Pass | Pass | Warn |
| landing-site | Pass | Pass | Warn |
| migrate-to-spec | Pass | Pass | Pass |
| dogfood-cli | Pass | Pass | Warn |
| add-a-linter | Pass | Pass | Pass |

The sample covers 20 of the 38 indexed listings.

## Limitations

- Snapshot data, verified Dec 12, 2026: 18,360 combined installs across 38 indexed listings; 18 GitHub stars; MIT; last pushed 2026-12-12. Counts drift over time.
- The install index outruns the shipped skill set: 38 listings are indexed on skills.sh, but `init` only ships the six skills in `skills/`. deep-research and review-docs live in testbud's internal `.claude/skills/` tree and are not installed into user repos.
- Codex support is work in progress: checks on AGENTS.md match CLAUDE.md, but testing works differently and a few gaps (the edit-hook nudges) are silent.
- On Linux, hook tests need a sandbox: install bubblewrap and socat first, or `npx testbud test` refuses and prints the command.
- Only 20 of 38 listings were sampled for security verdicts; the other 18 (mostly 2-install listings) have no published verdicts here.

## Related

- [Agents Best Practices - Harness Design Skill Setup](/hermes/skills/catalog/denissergeevitch-agents-best-practices-setup)
- [Opik Skills - LLM Observability and Evaluation Setup](/hermes/skills/catalog/opik-skills-setup)
- [Production Grade Skills - Agent Engineering Setup](/hermes/skills/catalog/production-grade-skills-setup)
- [Blueprint - Senior Engineering Habits Setup](/hermes/skills/catalog/blueprint-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `npx testbud audit` first: it is read-only, so you see the grade before `init` writes anything.
- Use `npx testbud init --yes` in agent or CI contexts; `init` only asks questions in an interactive terminal.
- Ask "test my skills" after setup so test-harness writes and runs a real test instead of leaving hooks unverified.
- On Linux, install bubblewrap and socat before running hook tests, or `test` will refuse and print the fix.
- Edit the typed .spec.ts (via edit-spec), never the compiled CLAUDE.md or AGENTS.md artifact, so `eject` can hand the file back.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
