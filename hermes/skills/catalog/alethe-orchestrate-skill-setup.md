---
title: "Alethe Orchestrate - Multi-Agent Orchestration Skill Setup"
description: "kc1t/alethe-orchestrate-skill: 1,413 combined installs across 2 indexed listings; one orchestration skill that runs worker CLIs from playbooks."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/alethe-orchestrate-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "orchestration", "multi-agent", "cli workers"]
---

# Alethe Orchestrate - Setup Guide

**Source:** [kc1t/alethe-orchestrate-skill](https://www.skills.sh/kc1t/alethe-orchestrate-skill) via skills.sh - 1,413 combined installs across 2 indexed listings; first seen 2026-12-04 (Dec 4, 2026 morning sweep)

**GitHub:** [kc1t/alethe-orchestrate-skill](https://github.com/Kc1t/alethe-orchestrate-skill), 192 stars, MIT license, branch main, last pushed 2026-11-29, not archived. The single skill lives at `skills/alethe/SKILL.md` with a full support tree of references, scripts, playbooks and schemas.

**Category:** Orchestration - runs bounded worker CLIs from playbooks to save lead context and quota.

**Quality Tier:** 🟡 Yellow. 2 of 2 skills sampled: 4 Pass, 1 Warn, 0 Fail and one unscored cell across the three scanners. Snyk returned the single Warn, and Gen Agent Trust Hub scored only the alethe skill.

Alethe orchestrates several coding-agent CLIs, Codex, Claude Code, Antigravity (Agy), Kimi, OpenCode, Copilot, or any custom CLI with a non-interactive mode, to finish work with the least lead context and provider usage. The lead agent picks a playbook such as plan big, execute small, previews the plan, then runs waves of workers that leave `result.md`, `diff.patch` and `outcome.json` files while full transcripts stay on disk. The lead reads only the short results, integrates them, and finishes with a report of what each worker did and what it cost.

The credible mechanism is local and auditable: the runner is Python standard library only, no shell, no network and no install scripts, and the report lists tokens and cost as each CLI reported them, split between used and discarded results. Workers are denied destructive commands and confined to their own worktrees, so a read-only worker that writes something is caught by git status rather than trusted on its word. Default passive mode watches the lead session's own spend and local provider quota, hands cheaper bounded scouting and mechanical edits to workers, and refuses to start workers past a stop line without asking first.

## Installation

```bash
npx skills add Kc1t/alethe-orchestrate-skill
```

The same pack installs through the Claude Code and Codex plugin marketplaces, or by copying `skills/alethe` into `~/.claude/skills/`, `~/.codex/skills/` or `~/.agents/skills/`. After install, run `/alethe setup` to detect your CLIs and their login state, then approve the profiles it proposes.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| alethe | 1,412 | Orchestrate bounded worker CLIs to save lead context and quota, and report what ran and cost |
| alethe-orchestrate | 1 | The plugin marketplace listing for the same skill, installed as alethe-orchestrate@alethe |

The table lists both indexed listings; `alethe-orchestrate` is the plugin name for the same `alethe` skill, so the pack ships one skill, not two.

## Why This Matters for Hermes Agents

A Hermes agent that hands a large task to subagents still pays for the context it reads back, and Alethe is built to make that hand-off cheap and auditable. A Hermes agent gains a playbook engine that splits a multi-file refactor, migration or audit into bounded independent units, runs the cheap tier for reads and reserves the strong tier for planning and synthesis, and then reports tokens and cost per worker so the run can be judged after the fact. It fits the orchestration lane of the Hermes router, alongside any subagent or wave-dispatch workflow, and it removes the repeated read of full worker transcripts: the lead reads short summaries and diffs while transcripts stay on disk. The verifiable property that keeps answers grounded is the report itself, a per-worker record of what ran, what it returned and what it cost, produced locally by `scripts/orchestrate.py` with no network calls, so a Hermes agent can cite it instead of estimating. Because budgets are enforced per wave and per orchestration, a Hermes agent also gets a hard cost cap rather than an open-ended spend.

## Usage

| You say | What happens |
|---|---|
| Orchestrate moving the billing endpoints to v2 | The lead picks a playbook, previews the plan and runs the worker waves |
| /alethe setup | Detects installed CLIs and proposes base, savings and aggressive profiles |
| /alethe status | Shows where the orchestration stands while it runs |
| /alethe report | Lists what each worker did, why, and what it cost |
| /alethe spend | Shows lead and delegated tokens with a list-price estimate |
| /alethe mark <worker> used | Records what you kept from a worker |
| /alethe clean | Previews old completed folders; add --yes to delete |
| /alethe stop | Stops the running workers |

## Verification

```bash
npx skills add Kc1t/alethe-orchestrate-skill
curl -s https://raw.githubusercontent.com/Kc1t/alethe-orchestrate-skill/main/skills/alethe/SKILL.md | head -n 20
```

Then in the assistant, run `/alethe setup` and confirm it lists your installed CLIs, or `/alethe status` to see it respond.

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| alethe | Pass | Pass | Warn |
| alethe-orchestrate | None | Pass | Pass |

Across the 6 sampled cells there are 4 Pass, 1 Warn, 0 Fail and one unscored cell; the Warn is on Snyk for alethe, and Gen Agent Trust Hub returned no verdict for the alethe-orchestrate listing.

## Limitations

- Snapshot data, verified 2026-12-04: 1,413 combined installs across 2 indexed listings; 192 GitHub stars; MIT license; last pushed 2026-11-29. Counts drift over time.
- The skills.sh index is thin: two listings, and one of them is the plugin name for the same skill, so the index under-reports what the tree actually ships.
- The tree ships one skill at `skills/alethe/SKILL.md` plus nine reference docs, `playbooks.yaml`, `prices.json`, a plan schema, and three Python scripts (`orchestrate.py`, `hook.py`, `diagram.py`), along with plugin marketplaces for Claude Code, Codex and `.agents`.
- Python 3.9+ is marked optional, but the passive-mode hook and the orchestrate runner are Python scripts, while the playbook editor is built to work without Python.
- The passive-mode hook runs a Python script on every prompt while the Claude Code plugin is installed; it reads local transcripts and sends nothing over the network, but uninstall the plugin to stop it running.

## Related

- [Multi-Agent Orchestration - PM-style parallel worker](/hermes/skills/catalog/multi-agent-orchestration-setup) - another multi-worker orchestration skill for the same lane
- [Agent Orchestrator - Multi-Agent Coordination Setup](/hermes/skills/catalog/agent-orchestrator-setup) - coordinates several agents across a workflow
- [Delegate Skills - Background Agent Delegation Setup Guide](/hermes/skills/catalog/delegate-skills-setup) - hands bounded work to background agents, like Alethe's passive mode
- [Skills Catalog](/hermes/skills/catalog)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install once with `npx skills add Kc1t/alethe-orchestrate-skill`, then run `/alethe setup` before any orchestration so it knows which CLIs are logged in.
- Cheapest verification is `/alethe status` after install, or `curl` the raw SKILL.md to confirm the pack landed at the main branch.
- Expect the passive hook to run a Python script each prompt; disable it per project with `/alethe off` if you do not want the overhead.
- Keep `ALETHE_PASSIVE=0` or the playbook `passive` block to stop the implicit default without uninstalling.
- Watch the stop line: it refuses to start workers past it, so approve the spend before a large wave, not after.
- Use `scout-then-build` for unfamiliar code: scouts return summaries under 1.5K tokens instead of raw files, keeping lead context small.
- Keep worker results on disk and read only `result.md` and `diff.patch`; the full transcripts stay out of your context.
- For a hard, high-stakes fix, reach for `best-of-n`; it buys reliability at a higher token spend rather than saving money.
- Review the report before marking work used; `outcome.json` records status, failure kind and metrics per worker.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
