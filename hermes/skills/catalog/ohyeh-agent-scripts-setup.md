---
title: "Agent Scripts - Policy Skills and Workflow Recipes Setup"
description: "ohyeh/agent-scripts: 2.3K combined installs across 31 listings; generic agent policy skills, routers and workflow recipes for a multi-agent fleet."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ohyeh-agent-scripts-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "agent policy", "workflows", "multi-agent"]
---

# Agent Scripts - Setup Guide

**Source:** [ohyeh/agent-scripts](https://www.skills.sh/ohyeh/agent-scripts) via skills.sh - 2.3K combined installs across 31 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-12-23, skills under `skills/<name>/SKILL.md` with shared rules under `.agents/rules/` and hooks under `.agents/hooks/`, 272 files.
**Category:** Agent policy skills / routers and workflow recipes
**Quality Tier:** 🟠 Orange. 20 of 31 sampled skills, 3 scanners each: 46 Pass, 10 Warn, 4 Fail.

ohyeh/agent-scripts is the canonical home for a multi-agent fleet's generic policy skills, routers and workflow recipes, spun out of ohyeh/tmux-agent-tools. It ships the decision-tree router (using-decision-tree), the workflow meta-router (using-workflows), delegation templates, session handoff, shared memory intake, and unknowns discovery, plus a `skills-lock.json` that pins the fleet's canonical skill set.

A notable theme is that the repo is a deployment source, not a full checkout of every indexed skill: machines are deployed copies, and several indexed listings are fleet skills that live on the reference machine rather than as standalone directories here. The README also documents a pre-push secret scrub (`scripts/scrub.sh`) that must pass before any push.

## Installation

The README carries no `npx skills add` command. Its canonical deploy is a single raw-GitHub bootstrap that downloads the `main` tarball and deploys four runtime layers with hash/diff evidence:

```bash
curl -fsSL https://raw.githubusercontent.com/ohyeh/agent-scripts/main/scripts/deploy.sh | bash
```

For a skills-only restore on a new machine, the README uses the skills lock file (the CLI restores relative to the cwd, so run it from `$HOME`):

```bash
cd ~
curl -fsSL https://raw.githubusercontent.com/ohyeh/agent-scripts/main/skills-lock.json -o skills-lock.json
npx -y skills@1.7.2 experimental_install
rm skills-lock.json
```

The skills.sh listing command is `npx skills add ohyeh/agent-scripts`. Note the `$HOME`-cwd global-install path is inferred from CLI behaviour and is unconfirmed on a fresh machine until first used.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| delegation-templates | 272 | Fill-in-the-blank prompt templates for delegating work to subagents or CLI workers. |
| using-workflows | 243 | The workflow meta-router and its canonical recipes, deployed to ~/.claude/workflows/. |
| using-design-skills | 242 | Indexed listing with no matching SKILL.md in the current repo tree. |
| using-skills | 232 | Indexed listing with no matching SKILL.md in the current repo tree. |
| unknowns-discovery | 227 | Find the map/territory gap before it gets expensive. |
| shared-memory-intake | 210 | Submit reusable knowledge to the shared-memory inbox for consolidation. |
| ask-nova | 198 | Indexed listing with no matching SKILL.md in the current repo tree. |
| writing-artifacts | 186 | Explain an incident, decision, problem or idea in a document or page. |
| session-handoff | 130 | Create and resume handoff documents that let another agent session continue the work. |
| using-grok-bot-app | 129 | Read and drive the Grok Bot macOS desktop app over CDP. |
| defect-first-review | 129 | Perform a read-only, defect-first review of a code change and return every finding. |
| codex-cu | 34 | Drive macOS apps and Chrome through the local Codex cua_repl MCP. |
| using-decision-tree | 11 | Choose a method and verification for the task. |
| second-model-consensus | 11 | Indexed listing with no matching SKILL.md in the current repo tree. |
| using-bot-agents | 10 | Read, watch and send messages to Grok bots, ChatGPT dots, Muse and Claude Duet. |
| writing-shape | 5 | Indexed listing with no matching SKILL.md in the current repo tree. |
| writing-fragments | 5 | Indexed listing with no matching SKILL.md in the current repo tree. |
| writing-beats | 5 | Indexed listing with no matching SKILL.md in the current repo tree. |
| wizard | 5 | Indexed listing with no matching SKILL.md in the current repo tree. |
| request-refactor-plan | 5 | Indexed listing with no matching SKILL.md in the current repo tree. |
| qa | 5 | Indexed listing with no matching SKILL.md in the current repo tree. |
| obsidian-vault | 5 | Indexed listing with no matching SKILL.md in the current repo tree. |
| migrate-to-shoehorn | 5 | Indexed listing with no matching SKILL.md in the current repo tree. |
| edit-article | 5 | Indexed listing with no matching SKILL.md in the current repo tree. |
| design-an-interface | 5 | Indexed listing with no matching SKILL.md in the current repo tree. |
| batch-grill-me | 5 | Indexed listing with no matching SKILL.md in the current repo tree. |

The remaining 5 indexed listings range from 1 to 2 installs.

## Why This Matters for Hermes Agents

The decision-tree router is the interesting piece here: instead of hand-picking a skill per task, one trunk walks a branch file per domain and binds an owner per role, so the agent picks a method and a verification path before doing the work. using-workflows does the same for repeatable multi-step recipes, which a Hermes agent can deploy once and invoke by name.

The policy skills around it (delegation-templates, session-handoff, shared-memory-intake, unknowns-discovery) are the connective tissue of a fleet: they standardise how work is handed to subagents, how sessions hand off state, and how reusable knowledge gets consolidated. defect-first-review is a read-before-you-run review gate, which is a direct improvement over default bundled reviewers that jump straight to execution.

## Usage

| You say | What happens |
|---|---|
| "Which skill should I use for this?" | using-decision-tree walks the routing table and picks a method and verification. |
| "Hand this off to another session" | session-handoff writes a handoff document the next agent can resume from. |
| "Review this diff before running anything" | defect-first-review reads the whole diff and returns every actionable finding. |
| "Delegation brief for a subagent" | delegation-templates fills a brief with GOAL, MODEL, ACCEPTANCE and REPORT. |
| "Find what we don't know yet" | unknowns-discovery surfaces the map/territory gap before it gets expensive. |
| "Record this for the shared memory" | shared-memory-intake submits the knowledge to the shared-memory inbox. |
| "Run the workflow recipe" | using-workflows invokes a canonical recipe from ~/.claude/workflows/. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ohyeh/agent-scripts/main/skills/session-handoff/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/ohyeh/agent-scripts/main/skills/defect-first-review/SKILL.md | head -12
```

After installing, confirm the deploy script's four layers printed PASS, and check that the skill directories you expect exist under `skills/`. Several indexed listings have no matching SKILL.md in this repo (see Limitations).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| delegation-templates | Pass | Pass | Warn |
| using-workflows | Pass | Warn | Warn |
| using-design-skills | Pass | Pass | Warn |
| using-skills | Pass | Pass | Warn |
| unknowns-discovery | Pass | Pass | Warn |
| shared-memory-intake | Pass | Pass | Warn |
| ask-nova | Pass | Pass | Pass |
| writing-artifacts | Pass | Pass | Pass |
| session-handoff | Pass | Pass | Warn |
| using-grok-bot-app | Pass | Pass | Fail |
| defect-first-review | Pass | Pass | Warn |
| codex-cu | Pass | Pass | Fail |
| using-decision-tree | Pass | Pass | Warn |
| second-model-consensus | Pass | Pass | Pass |
| using-bot-agents | Pass | Pass | Fail |
| writing-shape | Pass | Pass | Fail |
| writing-fragments | Pass | Pass | Pass |
| writing-beats | Pass | Pass | Pass |
| wizard | Pass | Pass | Pass |
| request-refactor-plan | Pass | Pass | Pass |

The sample covers 20 of 31 indexed listings. Four listings carry a Fail (using-grok-bot-app, codex-cu, using-bot-agents, writing-shape) and ten carry a Warn; everything else passes. Several skills shell out to browsers and remote tools (codex-cu, using-grok-bot-app, using-bot-agents), so re-check those security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 2,328 combined installs across 31 indexed listings; 0 GitHub stars; MIT license; last pushed 2026-12-23. Counts drift over time.
- The install index outruns the repo tree: many indexed listings (using-design-skills, using-skills, ask-nova, writing-shape, wizard, qa and others) carry install counts but have no matching SKILL.md directory in this repo, because the repo is a deployment source and the fleet's canonical skill set lives in `skills-lock.json`.
- The `$HOME`-cwd global-install path for the skills-only restore is inferred from CLI behaviour and is unconfirmed on a fresh machine until first used.
- The deploy script installs rules, hooks and workflow recipes system-wide (under `~/.claude`, `~/.codex` and `~/.agents`), not just skill files, so review what it touches before running it.
- `skills-lock.json` excludes two manual-only items (commit-commands and note), and the lock must be re-synced after any `npx skills add -g` or `upgrade -g` before `deploy.sh` will pass.

## Related

- [Canva Skills - Design Workflows for Agents](/hermes/skills/catalog/canva-sdks-skills-setup)
- [Council Skills - Multi-Model Code Review and Build Setup](/hermes/skills/catalog/chaseai-yt-council-setup)
- [Odoo Agent Skills - Version-Aware Odoo Development Setup](/hermes/skills/catalog/unclecatvn-agent-skills-setup)
- [ADLC Team Skills - Agentic SDLC Skills Setup](/hermes/skills/catalog/adlc-team-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read `scripts/deploy.sh` before running it; it writes to your `~/.claude`, `~/.codex` and `~/.agents` trees with hash/diff evidence.
- Prefer the decision-tree router for "which skill" questions instead of guessing a method per task.
- Run `scripts/scrub.sh` before any push if you contribute; it is a pre-push secret/path/hostname scrub that must pass.
- For a web agent that cannot run the deploy script, the single-URL bootstrap is `WEB-AGENTS.md`, which loads the kernel over raw HTTPS.
- Expect index-to-tree drift; if a listing has no SKILL.md here, it is a fleet skill pinned in `skills-lock.json`, not a broken install.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
