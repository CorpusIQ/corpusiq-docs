---
title: "ax - Agent Experience Layer Skills Setup"
description: "necmttn/ax: 1.1K combined installs across 11 listings; local retro, recall and workflow-reconstruction skills for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/necmttn-ax-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "observability", "memory", "retro", "agent ops"]
---

# ax - Setup Guide

**Source:** [necmttn/ax](https://www.skills.sh/necmttn/ax) via skills.sh - 1.1K combined installs across 11 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 125 stars, AGPL-3.0 license, `main` branch, last pushed 2026-11-28, 11 skills under `skills/` with per-skill references and scripts (2,444 files).
**Category:** Agent experience, observability and memory for AI coding agents
**Quality Tier:** 🟠 Orange. 11 of 11 sampled skills, 3 scanners each: 31 Pass, 1 Warn, 1 Fail.

ax is the "agent experience layer": it watches every session a harness runs, ingests transcripts, git history, tool calls and skills into a local typed graph (embedded DuckDB, no daemon), and turns repeated friction into small repo-specific fixes the user reviews one at a time. It works across Claude Code, Codex, Pi, Omp, OpenCode and Cursor, and is local-first and AGPL-3.0.

The skills are the agent-facing surface over that graph: setup installs and verifies ax, retro walks the experiment loop, retro-meta does a deeper retro of retros, extract-workflow reconstructs the workflow behind a shipped artifact, narrate writes the session's story, ship-checklist gates new graph writes, and tune files environment changes as proposals. A separate MCP server exposes read-only graph queries as tools.

## Installation

The README installs the ax CLI, then the skills:

```bash
curl -fsSL ax.necmttn.com/install | bash
PATH="$HOME/.local/bin:$PATH" ax setup   # agent skills + first ingest + doctor
```

The agent skills install through the skills CLI:

```bash
npx skills add Necmttn/ax
```

The MCP server (read-only graph queries as tools) registers as a local command; the README's syntax is `claude mcp add ax` pointing at `ax mcp` as the command to run, and for Codex you add `ax mcp` to ~/.codex/config.toml.

Requires Bun 1.3+. There is no database server: the graph is an embedded DuckDB file plus a small SQLite sidecar.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| retro | 138 | Guided experiment-loop retrospective over the ax graph; triage proposals, verdicts and hook effectiveness. |
| setup | 132 | Installing and verifying ax (the agent experience layer), then running ax doctor. |
| ax-extract-workflow | 131 | Reconstructing the workflow behind a past artifact (what made X work) from ax sessions. |
| retro-meta | 129 | Deep retro of retros; surface improvements across older retros and the current ax setup. |
| release-announcement | 125 | Drafting or revising ax release announcements and website changelog pages. |
| ax-repo | 122 | Starring the ax repo, filing an issue or opening a PR against github.com/Necmttn/ax via the gh CLI. |
| efficient-dispatch | 122 | Model-routing orchestration for expensive frontier models with measured routing. |
| ax-narrate | 115 | Writing the agent-generated narration of the current session as a structured .ax/narrations artifact. |
| ship-checklist | 106 | Definition-of-done checklist before shipping a new write, signal, table, edge or query to the ax graph. |
| dojo | 19 | Surplus-quota training loop over the ax graph; burn remaining plan quota on self-improvement. |
| tune | 7 | Retrospective on one session that files environment changes (hooks, checks, tool access) as ax proposals. |

No indexed listings fall below the threshold; all 11 appear above.

## Why This Matters for Hermes Agents

Every sub-agent finishes its work and disappears, and the next one rediscovers what it already learned. ax is a direct attack on that failure: a typed graph of evidence built from the agent's own logs, turned into three concrete outcomes - skill triage, pre-flight grounding, and retro signal.

For a Hermes builder the shape matters more than the features. ax keeps judgment and verification local, files every intervention as a reviewable proposal with an evidence trail, and lands verdicts on session-count windows so a skill that stopped firing gets caught instead of forgotten. The cost-routing side (efficient-dispatch plus the route-dispatch hook) turns the "frontier model doing mechanical work" leak into a measured, provable number.

The privacy posture is explicit and worth copying: ingest is local, and the only commands that leave the machine (profile publish, share, contribute) are opt-in and consent-gated. That is the right default for an observability layer that reads everything.

## Usage

| You say | What happens |
|---|---|
| "Set up ax for me end to end" | Runs the setup skill: installs the CLI, ingests history, runs ax doctor, labels skills and builds the profile. |
| "Let's do an ax retro" | retro walks open proposals, pending verdicts and harness-hook effectiveness signal. |
| "How did we ship that feature?" | ax-extract-workflow finds the sessions and narrates the ordered skill arcs behind the artifact. |
| "What did that refactor cost?" | ax costs for --branch answers with a dollar figure resolved through model pricing. |
| "Which skills earned their keep?" | ax skills taste returns a composite score over the last 30 days across installed skills. |
| "Narrate this session" | ax-narrate writes the reviewable session story to .ax/narrations/<session-id>.json. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Necmttn/ax/main/skills/setup/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/Necmttn/ax/main/skills/narrate/SKILL.md | head -12
```

Note the ax-narrate listing resolves to skills/narrate/SKILL.md (the directory is named narrate, the listing name is ax-narrate). After install, run ax doctor to confirm the graph is healthy.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| retro | Pass | Pass | Pass |
| setup | Fail | Pass | Warn |
| ax-extract-workflow | Pass | Pass | Pass |
| retro-meta | Pass | Pass | Pass |
| release-announcement | Pass | Pass | Pass |
| ax-repo | Pass | Pass | Pass |
| efficient-dispatch | Pass | Pass | Pass |
| ax-narrate | Pass | Pass | Pass |
| ship-checklist | Pass | Pass | Pass |
| dojo | Pass | Pass | Pass |
| tune | Pass | Pass | Pass |

The sample covers all 11 indexed listings. Ten of eleven skills pass every scanner; the setup skill carries a Gen Agent Trust Hub Fail and a Snyk Warn. The setup skill runs an install script and ingests local history, so review the install.sh and ingest behavior before running it.

## Limitations

- Snapshot data, verified 2026-12-22: 1,146 combined installs across 11 indexed listings; 125 GitHub stars; AGPL-3.0 license; last pushed 2026-11-28. Counts drift over time.
- AGPL-3.0-only; a commercial license is available for use the AGPL does not permit.
- macOS-first; Linux works for ingest and the CLI, but the one optional launchd agent is the telemetry receiver.
- The setup skill writes an API key and runs install and ingest steps, which is why it carries the lone Gen Agent Trust Hub Fail.
- Requires Bun 1.3+ and runs no database server, but ingest reads local transcripts, git history and tool calls into a local DuckDB cache.

## Related

- [Claude Code Harness - Plan Work Review Setup](/hermes/skills/catalog/chachamaru127-claude-code-harness-setup)
- [Jess Agent Skills - GitHub Workflow Suite Setup](/hermes/skills/catalog/jssblck-agents-setup)
- [Khasky Agent Skills - Code Review and Debug Suite Setup](/hermes/skills/catalog/khasky-awesome-agent-skills-setup)
- [OpenRig - Multi-Agent Rig Orchestration Setup](/hermes/skills/catalog/mvschwarz-openrig-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run ax project context --json before work and ax project verify --json before reporting done; it grounds the next session in stack and friction facts.
- Add ax mcp to ~/.codex/config.toml for Codex; the MCP exposes read-only graph queries as tools.
- Backtest a new guard with ax hooks backtest before installing it, so you replay weeks of real tool calls first.
- Never run ax profile publish or ax profile widget as part of setup; those are opt-in and consent-gated.
- Route mechanical subagent work explicitly; ax measures the leak and proves whether the routing worked.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
