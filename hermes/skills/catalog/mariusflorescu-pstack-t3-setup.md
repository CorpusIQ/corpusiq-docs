---
title: "pstack for T3 Code - Engineering Skill Library Setup"
description: "mariusflorescu/pstack-t3: 10.3K combined installs across 59 listings; engineering principles and agent workflows ported to T3 Code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mariusflorescu-pstack-t3-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "engineering principles", "cursor", "claude code", "codex"]
---

# pstack for T3 Code - Setup Guide

**Source:** [mariusflorescu/pstack-t3](https://www.skills.sh/mariusflorescu/pstack-t3) via skills.sh - 10.3K combined installs across 59 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 32 stars, MIT license, `main` branch, last pushed 2026-10-28, flat `skills/<skill-name>/SKILL.md` layout with 601 files.
**Category:** Engineering principles and agent workflows for coding agents
**Quality Tier:** 🟢 Green. 20 of 59 sampled skills, 3 scanners each: 60 Pass, 0 Warn, 0 Fail.

pstack is an engineering skill library for coding agents, originally written by Lauren Tan (poteto) for Cursor and ported here to T3 Code as 52 skills that run in Claude Code and Codex threads alike. This port keeps one mode skill (`poteto-mode`) that routes every task to one of 23 playbooks, 24 `principle-*` skills that ground each decision, and verification strict enough to parallelize with confidence. Every delegation runs as a T3 child on the model picked for that role.

The suite spans debugging and design principles, parallel review (interrogate, arena, swarm), statechart modelling with a TLA+ checker, PR workflows, and a set of skills that generate and maintain project-local verification skills. The top listings are the fix-root-causes principle (190 installs) and the writing and TypeScript helpers (189 each), with the 24 principles sitting tightly clustered just below.

## Installation

Install the whole library globally for both Claude Code and Codex:

```bash
npx skills add mariusflorescu/pstack-t3 -g -a claude-code -a codex
```

This puts one copy of each skill in `~/.agents/skills/` (Codex reads it there) and a symlink in `~/.claude/skills/` (Claude Code reads it there). Update with `npx skills update -g`. Drop `-g` to install into a single project instead, but install one way or the other, not both: when a skill name exists in both `~/.agents/skills` and a project's `.agents/skills`, Codex resolves neither on `$<name>`.

You also need `gh` (the only forge pstack uses) and Bun for the `watch-pr` script.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| principle-fix-root-causes | 190 | Trace each bug symptom back to the first place the system went wrong and fix it there. |
| unslop | 189 | Cut AI tells from any piece of writing. |
| typescript-best-practices | 189 | TypeScript best practices for reading or editing any .ts or .tsx file. |
| show-me-your-work | 189 | Keep a reviewable TSV decision trail for long-running or unattended work. |
| principle-type-system-discipline | 189 | Make illegal states unrepresentable and parse external data at boundaries when designing types. |
| principle-model-the-domain | 189 | Guide for stateful logic and code that branches a lot or repeats a shape assumption. |
| principle-explain-the-number | 189 | Vet a measured number before trusting or reporting it, and rule out measuring the wrong thing. |
| principle-make-operations-idempotent | 188 | Design commands and loops that converge to the same end state despite crashes and retries. |
| principle-guard-the-context-window | 188 | Route bulk work to subagents and keep summaries in the main thread as context fills up. |
| principle-attack-the-premise | 188 | Write the shared premise down and test it directly when repeated fixes fail the same gate. |
| interrogate | 188 | Adversarial multi-model review that tries to break a change or design. |
| benchmark-checklist | 188 | Vet a performance measurement before reporting a speedup or regression. |
| principle-migrate-callers-then-delete-legacy-apis | 188 | Migrate callers and delete the old API in the same wave instead of keeping compat layers. |
| principle-separate-before-serializing-shared-state | 188 | Eliminate shared state first when concurrent actors might write the same file or key. |
| principle-test-behavior-not-implementation | 188 | Assert what users can observe so tests fail only when behavior breaks. |
| principle-redesign-from-first-principles | 188 | Integrate a new requirement into an existing design from first principles. |

The remaining 43 indexed listings range from 103 to 187 installs.

## Why This Matters for Hermes Agents

pstack is a complete operating manual for how a coding agent should work, not a bag of unrelated tips. The 24 principles encode the same reasoning an experienced engineer applies before every decision, and the mode skill turns a vague task into a chosen playbook whose steps pull in exactly the skills each one needs.

The verification layer is the part that scales: skills like benchmark-checklist and principle-explain-the-number force an agent to prove a number or a completion against the real artifact before claiming done, which is the difference between a thread that can run unattended and one that needs a human babysitting it.

For a Hermes agent running long or parallel work, the design maps cleanly: delegate bulk to subagents (guard-the-context-window), prove each unit before the next (sequence-verifiable-units), and keep a decision trail a reviewer can trust (show-me-your-work). The port is harness-agnostic enough that the same skill files work for Claude Code and Codex.

## Usage

| You say | What happens |
|---|---|
| "Set up pstack for my project" | Runs setup-pstack to pick providers, models and a reasoning budget, writing the role file. |
| "Break this diff with multiple models" | Runs interrogate to spawn adversarial reviewers and keeps only findings proven by a run. |
| "I keep fixing the same bug and it keeps failing" | Loads principle-attack-the-premise to write the shared assumption down and test it directly. |
| "Prove this speedup before I report it" | Loads benchmark-checklist to vet the measurement against limiter, tuning and repeatability checks. |
| "Give me N parallel attempts at this" | Runs arena or swarm to fan out workers and merge the best parts into one report. |
| "Keep a trail of why I made each decision" | Starts a show-me-your-work TSV log with one row per decision and its evidence. |
| "I need a project-local way to verify app behavior" | Runs create-verification-skill to draft a scripted verification skill for the project. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mariusflorescu/pstack-t3/main/skills/unslop/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/mariusflorescu/pstack-t3/main/skills/principle-fix-root-causes/SKILL.md | head -12
```

After installing, check the chosen skills appear under `~/.claude/skills/` (symlinks) and `~/.agents/skills/` (copies), then read one `SKILL.md` frontmatter to confirm its trigger description.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| principle-fix-root-causes | Pass | Pass | Pass |
| unslop | Pass | Pass | Pass |
| typescript-best-practices | Pass | Pass | Pass |
| show-me-your-work | Pass | Pass | Pass |
| principle-type-system-discipline | Pass | Pass | Pass |
| principle-model-the-domain | Pass | Pass | Pass |
| principle-explain-the-number | Pass | Pass | Pass |
| principle-make-operations-idempotent | Pass | Pass | Pass |
| principle-guard-the-context-window | Pass | Pass | Pass |
| principle-attack-the-premise | Pass | Pass | Pass |
| interrogate | Pass | Pass | Pass |
| benchmark-checklist | Pass | Pass | Pass |
| principle-migrate-callers-then-delete-legacy-apis | Pass | Pass | Pass |
| principle-separate-before-serializing-shared-state | Pass | Pass | Pass |
| principle-test-behavior-not-implementation | Pass | Pass | Pass |
| principle-redesign-from-first-principles | Pass | Pass | Pass |
| principle-subtract-before-you-add | Pass | Pass | Pass |
| principle-sequence-verifiable-units | Pass | Pass | Pass |
| principle-prove-it-works | Pass | Pass | Pass |
| principle-outcome-oriented-execution | Pass | Pass | Pass |

The sample covers 20 of 59 indexed listings and every verdict is Pass across all three scanners, with no Warn or Fail. The remaining 39 indexed listings are unsampled, so treat the ones that run shell scripts or drive `gh` and Bun with normal caution.

## Limitations

- Snapshot data, verified 2026-12-22: 10,290 combined installs across 59 indexed listings; 32 GitHub stars; MIT license; last pushed 2026-10-28. Counts drift over time.
- The port is pinned to an upstream Cursor commit via the `UPSTREAM` file; it tracks cursor/plugins pstack and skips the benny Slack automations, the Cursor guide and the Cursor plugin manifest.
- `gh` and Bun are external dependencies; the `watch-pr` script and PR workflows need them.
- The 24 `principle-*` skills are indexed inside `poteto-mode` and read by name, so most are helper skills rather than standalone entry points.
- Skills that create other skills write to `.agents/skills/` and symlink `.claude/skills/`, which assumes the two-harness install layout is in place.

## Related

- [pstack Skills - CLI-Agnostic Community Port Setup](/hermes/skills/catalog/mdsmithaustin-pstack-setup)
- [Continuous Claude - Context Management for Claude Code Setup](/hermes/skills/catalog/parcadei-continuous-claude-v3-setup)
- [Matt Pocock Skills - Engineering Workflows Setup](/hermes/skills/catalog/timschoch-mattpocock-skills-setup)
- [Allen Eubank Claude Code - Best-Practices Skills Setup](/hermes/skills/catalog/alleneubank-claude-code-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `/setup-pstack` first so each role binds to the provider and model you actually want.
- Use `/poteto-mode` for anything non-trivial; it picks the playbook and pulls the skills each step needs.
- Keep the `UPSTREAM` pin current by diffing cursor/plugins pstack and running `node scripts/check-t3-native.mjs` before shipping.
- For build failures or regressions, point the analyzer at the real artifact rather than pasting logs into the prompt.
- Install either globally or per project, never both; the dual-path name collision makes Codex resolve nothing.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
