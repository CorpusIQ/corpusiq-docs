---
title: "pstack Skills - CLI-Agnostic Community Port Setup"
description: "mdsmithaustin/pstack: 15.6K installs across 68 listings; a community port of poteto's agent workflows for Claude Code, Codex, Hermes and Grok."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mdsmithaustin-pstack-setup/"
robots: "index,follow"
last_updated: "2026-12-06"
tags: ["hermes skill", "agent skill", "skill setup", "agent workflows", "code review", "verification"]
---

# pstack Skills - Setup Guide

**Source:** [mdsmithaustin/pstack](https://www.skills.sh/mdsmithaustin/pstack) via skills.sh - 15.6K combined installs across 68 indexed listings; first seen 2026-12-06 (evening sweep).

**GitHub:** [mdsmithaustin/pstack](https://github.com/mdsmithaustin/pstack), 9 stars, MIT license, branch main, last pushed 2026-12-06, not archived. Sixty-eight skills, each a SKILL.md under skills/, inside a tree of 1,662 files that also ships evals, tests, tools, a guide and two named subagents.

**Category:** Agentic Coding Workflows - a community port of poteto's pstack for Claude Code, Codex, Hermes and Grok Build, installed with npx skills.

**Quality Tier:** 🟠 Orange - the Snyk scanner returns Fail on poteto-mode and interrogate; the other sampled rows pass or warn.

pstack is poteto's working skill set, and this repository is a CLI-agnostic community port of cursor/plugins/pstack, reworked to install with `npx skills` and run in Claude Code, Codex, Hermes and Grok Build. It is not affiliated with, maintained by, or endorsed by poteto. The catalog already lists a separate pstack publisher, backnotprop/pstack, under PStack Skills - Engineering Discipline Suite Setup; this page covers the mdsmithaustin port only.

The suite turns a coding agent into a small engineering team. poteto-mode routes a task to one of twenty-four playbooks, spawns deliberate subagents, and drives them with a shared set of principles and verification gates. The port keeps poteto's workflows and adds a harness skill that maps each primitive to whichever CLI is running, plus six port-only skills: deslop, pr-recap, documentation-impact, verify-commands, spec-probes and runtime-probes.

## Installation

```bash
# Install the suite, then choose your targets at the prompt
npx skills add mdsmithaustin/pstack
```

Pick the targets you use, including `hermes-agent`. Pass `-g` to install user-level instead of per-project. A full `/setup-pstack` run checks these commands on your PATH; only python3 (3.9 or newer) is required to continue. The PR watcher and merge gate also want bun, and gh for GitHub pull requests. On Hermes, project skills require project trust; for global use, install into the native skills directory or add the shared `~/.agents/skills` directory to `skills.external_dirs`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| poteto-mode | 349 | poteto's agent style: concise, detailed responses, deliberate subagents, unslopped prose, simple code and verified work. |
| pstack-harness | 318 | Maps spawning, per-subagent models, parallelism and transcript access to Claude Code, Codex, Hermes and Grok Build. |
| setup-pstack | 299 | Configure pstack models and reasoning budgets per role, register native agents, and set up a PR template. |
| arena | 278 | Spawn N parallel candidates at one task, pick a base, and graft the strongest parts of the losers. |
| show-me-your-work | 270 | Keep a reviewable decision trail as a TSV log for explicit or unattended work. |
| swarm | 266 | Fan out N parallel workers, drain them, and return one report. |
| no-comments | 266 | Spawn Comment Sicko, fix accepted findings, and offer encodings for claimed constraints. |
| figure-it-out | 266 | Design an auditable playbook for work no narrower playbook fits. |

The remaining 60 indexed listings range from 1 to 265 installs.

## Why This Matters for Hermes Agents

Most coding agents fail on process, not syntax: they write code without proving it works, leave slop in, and stop at a plausible answer. This suite gives an agent the discipline layer that fixes those failure modes, as a set of skills it can load on demand rather than a prompt you retype. The mode skill is the entry point, and it routes work to a playbook and holds each step to a verification gate, so rigor is applied where the task needs it instead of everywhere at once. The harness skill matters for Hermes specifically: it maps spawning, per-subagent models and transcript access onto the CLI you are actually running, which is where cross-CLI portability usually breaks. The principle skills are small and loadable, so another skill can cite a principle by name instead of restating it. The cost is a platform adoption: this is poteto's working style, reworked for four CLIs, so you are buying a workflow, not a single prompt.

## Usage

| You say | What happens |
|---|---|
| "/poteto-mode fix this bug" | poteto-mode matches a bug-fix playbook, records risk facts, and routes the work through a delegate. |
| "/setup-pstack" | Checks runtimes, offers to register native agents, and asks for a reasoning budget and models. |
| "/arena take my prompt" | Spawns parallel candidates, keeps the best, and grafts strong parts of the rest. |
| "/interrogate review this PR" | Different models try to break the change; only findings proven by a run survive. |
| "/show-me-your-work" | Starts a TSV decision trail you can review when you return. |
| "/how does X work" | Walks through a subsystem's architecture and runtime flow before you change it. |

## Verification

```bash
# Install the suite (choose hermes-agent at the target prompt)
npx skills add mdsmithaustin/pstack
# Confirm the shared skills directory contains the mode and harness skills
ls ~/.agents/skills/ | grep -E 'poteto-mode|pstack-harness|setup-pstack'
# Review the poteto-mode contract from the repository before use
curl -s https://raw.githubusercontent.com/mdsmithaustin/pstack/main/skills/poteto-mode/SKILL.md | head -n 12
```

## Security

skills.sh verdicts for sampled skills (verified Dec 6, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| poteto-mode | Pass | Pass | Fail |
| pstack-harness | Pass | Pass | Warn |
| setup-pstack | Pass | Pass | Warn |
| arena | Pass | Pass | Pass |
| show-me-your-work | Pass | Pass | Warn |
| swarm | Pass | Pass | Warn |
| no-comments | Pass | Pass | Warn |
| figure-it-out | Pass | Pass | Warn |
| interrogate | Pass | Pass | Fail |
| architect | Pass | Pass | Pass |
| why | Warn | Pass | Warn |
| reflect | Pass | Pass | Warn |
| how | Pass | Pass | Pass |
| principle-prove-it-works | Pass | Pass | Pass |
| principle-guard-the-context-window | Pass | Pass | Pass |
| typescript-best-practices | Pass | Pass | Pass |
| unslop | Pass | Pass | Pass |
| principle-fix-root-causes | Pass | Pass | Pass |
| blast-radius | Pass | Pass | Warn |
| maintain-verification-skill | Pass | Pass | Warn |

The 20 sampled rows carry 2 Fail cells (Snyk on poteto-mode and interrogate); the other 48 of 68 listings were not sampled.

## Limitations

- Snapshot data, verified 2026-12-06: 15,597 combined installs across 68 indexed listings; 9 GitHub stars; MIT license; last pushed 2026-12-06. Counts drift over time.
- This is a community port, not affiliated with, maintained by, or endorsed by poteto; PORTING.md records the port changes.
- The catalog already lists a separate pstack publisher, backnotprop/pstack (300.3K installs), under PStack Skills - Engineering Discipline Suite Setup; do not confuse the two.
- Full setup needs python3 3.9 or newer; the PR watcher and merge gate also want bun, and gh for GitHub pull requests.
- The security scanners sampled only 20 of the 68 listings; the other 48 are unrated.
- The port adds CLI-specific behavior (pstack-harness and six port-only skills), so behavior differs from the upstream Cursor plugin.

## Related

- [PStack Skills - Engineering Discipline Suite Setup](/hermes/skills/catalog/pstack-setup) - the separate backnotprop mirror of the same upstream workflows
- [Blueprint - Senior Engineering Habits Setup](/hermes/skills/catalog/blueprint-setup)
- [Code Review Graph - Local Code Intelligence Setup](/hermes/skills/catalog/code-review-graph-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with /poteto-mode; it routes to the right playbook and drives the other skills as the steps need them.
- Run /setup-pstack once after install, and again after npx skills update, so the runtime check and model config stay current.
- Read pstack-harness before assuming your CLI lacks a primitive; every primitive is named differently per CLI.
- Use /show-me-your-work for unattended or loop runs so a reviewer can trust the result.
- Re-check the security pages on skills.sh for any skill you plan to use, since two sampled rows carry a Snyk Fail.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
