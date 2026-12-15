---
title: "Nelson - Royal Navy Operating Procedures Setup"
description: "aspegio/nelson: 1.3K installs; a Claude Code organization framework with risk tiers, damage control procedures and mission templates."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aspegio-nelson-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "orchestration", "multi-agent", "claude code"]
---

# Nelson - Setup Guide

**Source:** [aspegio/nelson](https://www.skills.sh/aspegio/nelson) via skills.sh - 1.3K combined installs across 1 indexed listing; first seen Dec 15, 2026 (morning sweep)
**GitHub:** 426 stars, MIT license, `main` branch, last pushed 2026-07-03, a `.claude-plugin/` marketplace plus `hooks/`, `agents/`, and a single `skills/nelson/` skill
**Category:** Multi-agent orchestration / Claude Code framework
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

`aspegio/nelson` is a Claude Code organization framework built on Royal Navy operating procedures. It ships as a single skill, nelson, with 1,270 installs, and wraps multi-agent task execution in a squadron metaphor: sailing orders, a battle plan, a squadron of captains, quarterdeck checkpoints, and a captain's log at stand-down.

The framework specifies 4 risk tiers, 11 damage control procedures, 11 mission templates, 7 crew roles, and 16 standing orders. The README badges and install commands point at harrymunro/nelson (the upstream project) while the skills.sh source is aspegio/nelson, and the repo ships both a Claude Code plugin marketplace and a Cursor plugin manifest.

## Installation

The README's recommended install is the Claude Code plugin:

```text
/plugin marketplace add harrymunro/nelson
/plugin install nelson@nelson-marketplace
```

Manual install (skill only; the enforcement hooks and bundled settings.json are not picked up by a skill-only copy):

```bash
git clone https://github.com/harrymunro/nelson.git /tmp/nelson
mkdir -p .claude/skills
cp -r /tmp/nelson/skills/nelson .claude/skills/nelson
rm -rf /tmp/nelson
```

The README documents the upstream harrymunro/nelson paths; the skills.sh index and this repo use aspegio/nelson.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| nelson | 1,270 | Orchestrate multi-agent tasks with risk tiers, quality gates, and a documented decision log. |

No indexed listings fall below the threshold; all 1 appear above.

## Why This Matters for Hermes Agents

Nelson is a coordination layer for parallel agent work. Where most orchestration tools focus on starting missions, Nelson focuses on completing them safely: every task is classified into a risk tier before it runs, higher tiers require more controls (independent review, red-cell checks, human confirmation), and a decision log is written as the mission runs.

The damage-control procedures are the standout for long-running agent work: stuck agents, context exhaustion, budget overruns, and faulty output all have named recovery paths, including relief-on-station handover that moves a depleted ship's work to a fresh session. That maps directly onto the failure modes Hermes agents actually hit.

The framework also ships enforcement hooks that gate task creation, validate turnover briefs, and enforce file ownership at the tool level, plus a conflict scanner that flags two captains owning files that import each other.

## Usage

| You say | What happens |
|---|---|
| "Use Nelson to migrate the payment module from Stripe v2 to v3" | Nelson drafts sailing orders, a battle plan, and forms a squadron to execute in parallel. |
| "Use an agent team with Nelson to refactor auth" | Nelson runs the agent-team execution mode with teammate coordination. |
| "Give me full sailing orders" | You provide outcome, constraints and scope; Nelson plans around them. |
| "Run quarterdeck checkpoints" | The admiral tracks progress, blockers, hull integrity and budget at each checkpoint. |
| "Stand down the mission" | Nelson produces a captain's log with decisions, artifacts and follow-ups. |

## Verification

Probe the skill before installing. The nelson SKILL.md and the README both return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/aspegio/nelson/main/skills/nelson/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/aspegio/nelson/main/README.md | head -20
```

The single skill lives at `skills/nelson/SKILL.md` with references, templates and scripts under it. Hooks ship under `hooks/` and are wired up by the plugin install, not by a manual skill copy.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| nelson | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings. Nelson passes all three scanners.

## Limitations

- Snapshot data, verified 2026-12-15: 1,270 combined installs across 1 indexed listing; 426 GitHub stars; MIT; last pushed 2026-07-03. Counts drift over time.
- The README badges and install commands point at harrymunro/nelson, the upstream project, while the skills.sh index and this repo use aspegio/nelson.
- Built around Claude Code orchestration primitives; Cursor support is experimental and Codex, OpenCode and Gemini CLI are not yet supported.
- Agent teams are experimental and disabled by default; without them, Nelson falls back to single-session or subagent modes.
- A manual skill copy does not install the enforcement hooks or the settings.json that enables agent teams; use the plugin install for those.
- Per the README, the framework is overkill for a quick single-file edit.

## Related

- [Blueprint Orchestration Setup Guide](/hermes/skills/catalog/blueprint-orchestration-setup)
- [OpenRig - Multi-Agent Rig Orchestration Setup](/hermes/skills/catalog/mvschwarz-openrig-setup)
- [Kanban Orchestrator - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/kanban-orchestrator-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the plugin install; the manual skill-only copy drops the enforcement hooks and agent-team settings.
- Enable agent teams with the CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS env var for the full squadron experience.
- Run inside tmux if you want a split pane per agent.
- Add your own sailing orders (outcome, success metric, constraints, scope) for maximum control.
- Check the .nelson/memory/ patterns after missions to carry forward adopted and avoided patterns.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
