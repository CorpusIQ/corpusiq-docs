---
title: "Superpowers ZH - Chinese AI Coding Skills Setup"
description: "Setup guide for jnmetacode/superpowers-zh: 21.7K combined installs across 21 listings; Superpowers methodology in Chinese plus China-specific skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jnmetacode-superpowers-zh-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "coding methodology", "tdd", "code review"]
---

# Superpowers ZH - Setup Guide

**Source:** [jnmetacode/superpowers-zh](https://www.skills.sh/jnmetacode/superpowers-zh) via skills.sh - 21.7K combined installs across 21 indexed listings; first seen Dec 11, 2026 (Dec 11, 2026 evening sweep)

**GitHub:** 8,705 stars, MIT license, `main` branch, last pushed 2026-12-08. Twenty-one skills under `skills/<name>/SKILL.md`, a `bin/superpowers-zh.js` installer, per-tool plugin manifests (`.claude-plugin`, `.cursor-plugin`, `.codex-plugin`, `.hermes-plugin`), and per-tool guides under `docs/README.<tool>.md`.

**Category:** Chinese localization of the Superpowers AI coding methodology

**Quality Tier:** 🟠 Community - 2 Fail cells and 0 Warn cells across 10 sampled verdicts (brainstorming and receiving-code-review fail Snyk).

jnmetacode/superpowers-zh is the Chinese community edition of the Superpowers AI coding methodology, translating the upstream obra/superpowers skills into Chinese and adding China-specific skills. The collection spans the full delivery loop: brainstorming, planning, test-driven development, systematic debugging, code review, verification before completion, and finishing a branch, plus Chinese review, commit, documentation, and Git workflow conventions and two retained upstream skills for MCP building and workflow running.

The defining design is a one-command installer (`npx superpowers-zh`) that detects the project's AI coding tool and places the 21 skills in the right directory across 26 supported tools, including Hermes Agent. Fifteen skills are translations of the upstream, four are China-original (invoked manually via the /chinese-* commands), and two (mcp-builder and workflow-runner) are upstream skills the fork retains after upstream removed them.

## Installation

```bash
# project-level (default; do not run in the home directory)
npx superpowers-zh

# global, all projects
npx superpowers-zh --global

# global, Hermes Agent specifically
npx superpowers-zh --global --tool hermes
```

Claude Code plugin marketplace (Claude Code only):

```bash
claude plugin marketplace add jnMetaCode/superpowers-zh
claude plugin install superpowers-zh@superpowers-zh
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| using-superpowers | 1,269 | Meta-skill that establishes how to find and invoke the other skills at the start of any session. |
| chinese-documentation | 1,265 | Manual Chinese documentation typesetting: CJK and Latin spacing, punctuation, term retention, and link format. |
| brainstorming | 1,256 | Clarify requirements before any creative work: features, components, additions, or behavior changes. |
| systematic-debugging | 1,180 | Four-stage debugging (locate, analyze, hypothesize, fix) before proposing a fix for any bug or test failure. |
| receiving-code-review | 1,134 | Handle review feedback with technical rigor and verification before implementing suggestions. |
| verification-before-completion | 1,131 | Run verification commands and confirm output before claiming work is complete, fixed, or passing. |
| writing-plans | 1,094 | Turn a specification into an executable implementation plan before writing code. |
| test-driven-development | 1,077 | Write tests before implementation code for any feature or bug fix. |
| chinese-code-review | 1,076 | Manual Chinese review phrasing, severity labels, and responses to common team anti-patterns. |
| chinese-commit-conventions | 1,068 | Manual Chinese commit and changelog conventions: commitlint, husky, commitizen, and changelog config. |
| subagent-driven-development | 1,061 | One subagent per task with two review passes for isolated, reviewed implementation. |
| executing-plans | 1,058 | Execute a plan step by step, verifying each step as it lands. |
| requesting-code-review | 1,039 | Dispatch a review agent to check code quality before merge. |
| finishing-a-development-branch | 1,017 | Close a finished branch with one of merge, PR, keep, or discard. |
| using-git-worktrees | 1,010 | Isolated feature development in separate Git worktrees. |
| chinese-git-workflow | 1,001 | Manual Git workflow for Gitee, Coding, JiHu GitLab, and CNB repositories. |
| dispatching-parallel-agents | 992 | Run multiple tasks concurrently across parallel agents. |
| writing-skills | 989 | Methodology for authoring new skills, with templates and best practices. |
| mcp-builder | 985 | Build production-grade MCP tools to extend the agent's capabilities. |
| workflow-runner | 974 | Run multi-role YAML workflows inside an AI coding tool. |

The remaining 1 indexed listing is diagnosing-superpowers (52 installs), a transcript-reading diagnostic for when a session goes off the rails.

## Why This Matters for Hermes Agents

Most agent coding sessions go off the rails because the agent starts implementing before it understands the task. This collection front-loads the fix: using-superpowers makes the agent look up and invoke skills first, brainstorming forces requirements clarification before any code, and writing-plans plus executing-plans split a spec into verified steps. A Hermes agent following them produces a plan and evidence instead of a wall of unverified edits.

The TDD and debugging skills close the quality loop. test-driven-development writes tests before implementation, systematic-debugging runs a four-stage locate, analyze, hypothesize, fix cycle before proposing a fix, and verification-before-completion refuses to claim success until verification commands have actually run and returned output. Those three turn an agent that sounds confident into one that can prove it.

The China-specific skills matter for the same reason in a different context: chinese-commit-conventions, chinese-documentation, and chinese-git-workflow adapt the workflow to Chinese teams and Git hosts (Gitee, Coding, JiHu GitLab, CNB), which upstream Superpowers does not cover. The Hermes install path (`npx superpowers-zh --global --tool hermes`) puts all 21 skills into the Hermes skills directory in one command.

## Usage

| You say | What happens |
|---|---|
| "Plan a feature before I write any code" | brainstorming clarifies requirements and produces a design spec before implementation. |
| "Write tests first for this bug fix" | test-driven-development writes failing tests before the implementation code. |
| "Why is this test failing?" | systematic-debugging runs the locate, analyze, hypothesize, fix cycle before proposing a fix. |
| "Review my branch before I merge" | requesting-code-review dispatches a review agent, and receiving-code-review handles the feedback with rigor. |
| "Am I actually done?" | verification-before-completion runs the verification commands and confirms output before claiming completion. |
| "Set up Superpowers for Hermes globally" | `npx superpowers-zh --global --tool hermes` installs all 21 skills into the Hermes skills directory. |

## Verification

Confirm the skills landed in the agent skills directory after install (`.claude/skills/` for Claude Code, the Hermes skills directory for a global Hermes install), and probe one SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/jnmetacode/superpowers-zh/main/skills/using-superpowers/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 11, 2026) - re-check the security pages on skills.sh before production use:

Two of the 10 sampled skills carry a Fail cell on Snyk (brainstorming and receiving-code-review); the other eight are all Pass.

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| using-superpowers | Pass | Pass | Pass |
| chinese-documentation | Pass | Pass | Pass |
| brainstorming | Pass | Pass | Fail |
| systematic-debugging | Pass | Pass | Pass |
| receiving-code-review | Pass | Pass | Fail |
| verification-before-completion | Pass | Pass | Pass |
| writing-plans | Pass | Pass | Pass |
| test-driven-development | Pass | Pass | Pass |
| chinese-code-review | Pass | Pass | Pass |
| chinese-commit-conventions | Pass | Pass | Pass |

The sample covers 10 of the 21 indexed listings.

## Limitations

- Snapshot data, verified Dec 11, 2026: 21,728 combined installs across 21 indexed listings; 8,705 GitHub stars; MIT; last pushed 2026-12-08. Counts drift over time.
- Two of 10 sampled verdicts carry a Fail cell (brainstorming and receiving-code-review on Snyk), so review those skills on skills.sh before production use.
- Fifteen of the 21 skills are translations of upstream obra/superpowers; the four chinese-* skills and two retained upstream skills are specific to this fork.
- Old installs may still be marked 1.0.0; `npx superpowers-zh --version` reports the installer version, not the installed skill versions.

## Related

- [Superpowers - Agentic Skills Framework & Development](/hermes/skills/catalog/superpowers-setup)
- [Superpowers Laravel - Laravel Skills for Claude Code Setup](/hermes/skills/catalog/superpowers-laravel-setup)
- [Skills-101 Superpowers - AI Media & Automation Pack](/hermes/skills/catalog/skills-101-superpowers-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with `npx superpowers-zh --global --tool hermes` for a Hermes-wide install; the project-level default refuses to run in the home directory.
- The four chinese-* skills are manual: they load only when you type /chinese-code-review and similar, so they do not pollute automatic skill routing.
- Start with using-superpowers and brainstorming; the other skills are reached through them.
- Re-check the two Snyk Fail skills (brainstorming, receiving-code-review) on skills.sh before production use.
- Prefer the `npx superpowers-zh` installer over manually copying `skills/`; the installer also sets up hooks and bootstrap files.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
