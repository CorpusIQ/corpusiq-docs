---
title: "pstack Skills - Portable Coding-Agent Workflows Setup"
description: "painhardcore/pstack: 10.5K combined installs across 53 listings; agent workflows adapted from Cursor pstack for Codex, Claude Code and OpenCode."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/painhardcore-pstack-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "coding workflows", "code review", "claude code", "codex", "opencode"]
---

# pstack - Setup Guide

**Source:** [painhardcore/pstack](https://www.skills.sh/painhardcore/pstack) via skills.sh - 10.5K combined installs across 53 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 38 stars, MIT license, `master` branch, last pushed 2026-11-13, flat `skills/<skill-name>/SKILL.md` layout plus `.claude-plugin/`, `.codex-plugin/` and `.opencode/` dirs with 528 files.
**Category:** Coding-agent workflows, code review and verification
**Quality Tier:** 🟡 Yellow. 20 of 53 sampled skills, 3 scanners each: 57 Pass, 3 Warn, 0 Fail.

pstack is a portable adaptation of Cursor's pstack plugin for Codex, Claude Code and OpenCode, published by painhardcore. The distribution ships 53 skills, 19 playbooks and host-specific agent definitions, with Cursor-only workflows intentionally omitted.

Coverage spans delegation workflows (arena, swarm, interrogate), coding and review (tdd, blast-radius, architect, technical-writing), and a large set of principle-* rules that those workflows load. The top listings are unslop (215 installs), blast-radius (209) and why (207), with a long tail of principle-* rules below them.

## Installation

Install the whole repository with the skills CLI:

```bash
npx skills add painhardcore/pstack --skill '*'
```

Or pin a release tag:

```bash
npx skills add painhardcore/pstack@v1.2.1 --skill '*'
```

Pick your agent at the prompt, or pass `-a claude-code`, `-a codex` and so on; add `-g` to install for all projects. Codex users can instead run `codex plugin marketplace add painhardcore/pstack` then `codex plugin add pstack@pstack`; Claude Code users use the `/plugin marketplace add painhardcore/pstack` and `/plugin install pstack@pstack` slash commands.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| unslop | 215 | Cut AI tells from any writing. |
| blast-radius | 209 | Find what a change could break elsewhere before it ships and prove the one safety fact by running real code. |
| why | 207 | Explain why something works a given way, querying code, docs, chat and observability sources in parallel for a cited read. |
| show-me-your-work | 207 | Keep a reviewable TSV decision trail for long-running or unattended work. |
| how | 206 | Explain how a subsystem works and trace a runtime flow before changing it. |
| tdd | 205 | Write a failing test first when the bug has an obvious cheap local test target. |
| technical-writing | 204 | Apply Diataxis structure, Google style and STE rules when writing or reviewing docs, RFCs and commit messages. |
| arena | 204 | Spawn parallel candidates on one task and graft the strongest parts into a base. |
| typescript-best-practices | 203 | Apply TypeScript best practices when reading or editing .ts and .tsx files. |
| poteto-mode | 203 | Apply poteto's rigorous engineering workflow to coding, review, migration and verification. |
| teach | 202 | Run how and why and weave their findings into one plain explanation. |
| swarm | 202 | Fan out independent workers and return one report for coverage, races or exploration. |
| architect | 202 | Sketch types, signatures and module structure before code, then stay in the loop. |
| bro | 202 | Restate or explain the last message in plain, jargon-free language. |
| principle-migrate-callers-then-delete-legacy-apis | 202 | Migrate callers and delete a legacy API in the same wave instead of keeping compatibility layers. |
| sharpen | 201 | Make a task deeper, not bigger, then rewrite the prompt. |

The remaining 37 indexed listings range from 189 to 200 installs.

## Why This Matters for Hermes Agents

pstack packages the hard part of delegating coding work as loadable instructions: when to fan out, when to prove a claim by running code, and what a reviewer needs to trust the result. A Hermes agent working through a risky change can load only the skills that task needs instead of re-deriving review and verification discipline from scratch.

The blast-radius and show-me-your-work skills are the standout pair. Blast-radius refuses a writeup that sounds right and instead demands the one fact a change is safe because of, proven by a real run. Show-me-your-work logs a decision trail so a human can audit autonomous or unattended work after the fact.

Because the workflows are portable, the same skills behave consistently across Claude Code, Codex and OpenCode, which suits builders who run more than one harness or migrate between them.

## Usage

| You say | What happens |
|---|---|
| "What could this change break?" | Runs blast-radius to find breakage beyond the diff and prove the safety fact by running code. |
| "Why did we pick this approach?" | Queries code, docs, chat and observability in parallel and returns a cited read on the decision. |
| "Walk me through this subsystem" | Traces the runtime flow with how, then explains it plainly with teach. |
| "Refactor this file with tests" | Uses tdd to write the failing test first, then the change. |
| "Review this diff for risk" | Runs blast-radius and interrogate, keeping only findings proven by a run. |
| "Write the README for this repo" | Applies the technical-writing structure and style rules. |
| "Take several shots at this design" | Spawns arena candidates and merges the strongest parts into a base. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/painhardcore/pstack/master/skills/unslop/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/painhardcore/pstack/master/skills/blast-radius/SKILL.md | head -12
```

After installing, check that the chosen skill directories exist under `skills/` and read each `SKILL.md` frontmatter to confirm the trigger scenario.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| unslop | Pass | Pass | Pass |
| blast-radius | Pass | Pass | Pass |
| why | Pass | Pass | Warn |
| show-me-your-work | Pass | Pass | Pass |
| how | Pass | Pass | Pass |
| tdd | Pass | Pass | Pass |
| technical-writing | Pass | Pass | Pass |
| arena | Pass | Pass | Pass |
| typescript-best-practices | Pass | Pass | Pass |
| poteto-mode | Pass | Pass | Warn |
| teach | Pass | Pass | Pass |
| swarm | Pass | Pass | Pass |
| architect | Pass | Pass | Pass |
| bro | Pass | Pass | Pass |
| principle-migrate-callers-then-delete-legacy-apis | Pass | Pass | Pass |
| sharpen | Pass | Pass | Pass |
| interrogate | Pass | Pass | Pass |
| principle-separate-before-serializing-shared-state | Pass | Pass | Pass |
| statechart | Pass | Warn | Pass |
| figure-it-out | Pass | Pass | Pass |

The sample covers 20 of 53 indexed listings with 57 Pass and 3 Warn verdicts and no Fails. The three Warns sit on Snyk (why, poteto-mode) and Socket (statechart); the statechart skill ships a TypeScript toolchain, so review that before giving it write access.

## Limitations

- Snapshot data, verified 2026-12-22: 10,503 combined installs across 53 indexed listings; 38 GitHub stars; MIT license; last pushed 2026-11-13. Counts drift over time.
- The `master` branch is the default; the README documents `master` and pinned `vX.Y.Z` tags, so install commands and raw URLs use `master`.
- Partial installs break the workflows: the README states the workflow skills load the `principle-*` rules and link files in other skills, so install with `--skill '*'`.
- Short names such as `how`, `why`, `tdd` and `teach` can collide with other installed skills under the CLI's plain-name scheme.
- The 24 `principle-*` rules are loaded by workflows rather than invoked directly; most sit below the 201-install table cutoff in the tail.

## Related

- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [pstack Skills - CLI-Agnostic Community Port Setup](/hermes/skills/catalog/mdsmithaustin-pstack-setup)
- [ngrok Agent Skills - Tunnels, Traffic and Webhooks](/hermes/skills/catalog/ngrok-skills-setup)
- [Continuous Claude - Context Management for Claude Code Setup](/hermes/skills/catalog/parcadei-continuous-claude-v3-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with `--skill '*'` so the workflow skills can load the `principle-*` rules they depend on.
- Pin a release tag such as `@v1.2.1` for reproducible installs; an unpinned install follows `master`.
- Run `make check` to verify frontmatter, links, manifests and adapter behavior before relying on the repo.
- Let the create-verification-skill workflow write a project-local skill so each host uses its own skill root.
- Use `show-me-your-work` for autonomous runs so a human reviewer has a decision trail to trust.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
