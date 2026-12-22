---
title: "Evo - Autoresearch Orchestrator Skills Setup"
description: "evo-hq/evo: 1.0K combined installs across 7 listings; turns your codebase into an autoresearch loop with parallel subagents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/evo-hq-evo-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "autoresearch", "optimization", "benchmarks", "subagents"]
---

# Evo - Setup Guide

**Source:** [evo-hq/evo](https://www.skills.sh/evo-hq/evo) via skills.sh - 1.0K combined installs across 7 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 1,539 stars, Apache-2.0 license, `main` branch, last pushed 2026-11-17, 7 skills in `plugins/evo/skills/` with an npm mirror in `plugins/evo/npm/skills/` (293 files).
**Category:** Autoresearch / codebase optimization agent skills
**Quality Tier:** 🟡 Yellow. 7 of 7 sampled skills, 3 scanners each: 19 Pass, 2 Warn, 0 Fail.

evo turns a codebase into an autoresearch loop. You hand it a repository, and it discovers what to measure, instruments a benchmark, then runs tree search with parallel subagents that try changes, keep what improves the score and discard what does not. It is inspired by Karpathy's autoresearch idea but adds structure: tree search over greedy hill climb, parallel semi-autonomous agents, shared failure state, and pass/fail gates.

The seven skills map to the loop. discover initializes a repository and builds the benchmark; optimize drives the rounds and spawns subagents; subagent is the protocol those workers follow; report reads the results read-only; ship lands the winning experiment as a mergeable change; finetuning covers training-move decisions; and infra-setup documents backend switching. evo runs on Claude Code, Codex, Cursor, Kimi, OpenClaw, Hermes, Opencode and Pi.

## Installation

Install the CLI, the host CLI, then the plugin and hooks:

```bash
uv tool install evo-hq-cli
evo install <host>
```

`<host>` is one of claude-code, codex, cursor, hermes, kimi, opencode, openclaw or pi. For remote backends, install with the matching provider extra, for example `uv tool install 'evo-hq-cli[modal]'`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| discover | 164 | Initializes evo for a repository: explores the codebase, proposes optimization dimensions, builds the benchmark and runs the first experiment. |
| subagent | 162 | The protocol optimization subagents follow when dispatched; auto-loaded by spawned subagents via the host skill loader. |
| optimize | 160 | Drives the autoresearch loop after discover: plans rounds and spawns parallel subagents to run experiments. |
| infra-setup | 154 | Provider and setup reference for backend switching, prerequisite checks and auth/install guidance. |
| report | 120 | Read-only reporting on an evo run: best and frontier candidates, score charts and scatter plots. |
| finetuning | 107 | Picks or diagnoses a training move (SFT, LoRA, DPO, GRPO and others) with a decision tree and failure diagnostics. |
| ship | 85 | Lands the winning experiment as a clean, mergeable change, opening a PR or merging into the working branch. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

Autoresearch is the pattern most agent frameworks gesture at but never finish. evo already solved the hard parts: how to size a round to the benchmark's resource profile, how to keep a failed experiment from becoming the next baseline, and how to select the next branch to extend with frontier strategies like argmax, top-k and epsilon-greedy.

The gate concept is the piece worth stealing regardless of the tool. An experiment that fails a gate is discarded even when its score beats the current best, which is what stops an optimizer from returning a constant or trading correctness for speed. Gates inherit down the experiment tree.

Hermes is a first-class host here: invocation is natural language, and the discover and optimize skills handle the choreography, so an agent can run a real optimization loop without reimplementing the search.

## Usage

| You say | What happens |
|---|---|
| "Make the JSON parser at src/parser.py faster" | discover explores the repo, builds a benchmark with a held-out score-floor gate, and runs the first experiment. |
| "Try some ideas on this codebase" | optimize plans rounds and spawns parallel subagents, each in its own git worktree. |
| "What improved overnight?" | report prints the best and frontier candidates and a score chart without running anything. |
| "Ship the best experiment as a PR" | ship distills the best-scoring experiment to a minimal diff and opens a pull request. |
| "Run experiments on Modal" | infra-setup switches the backend and documents the provider prerequisites. |
| "Should I use LoRA or DPO here?" | finetuning walks the reward-shape decision tree and smoke-run gate. |
| "Pause after each round" | optimize holds to one experiment at a time when you say so in plain language. |

## Verification

Confirm the two highest-install skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/evo-hq/evo/main/plugins/evo/skills/discover/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/evo-hq/evo/main/plugins/evo/skills/optimize/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| discover | Pass | Pass | Pass |
| subagent | Pass | Pass | Pass |
| optimize | Pass | Pass | Warn |
| infra-setup | Pass | Pass | Pass |
| report | Pass | Pass | Pass |
| finetuning | Pass | Pass | Warn |
| ship | Pass | Pass | Pass |

The sample covers 7 of 7 listings: every row passes the Gen Agent Trust Hub and Socket, and optimize and finetuning carry a Snyk Warn. The loop runs arbitrary benchmark commands and spawns subagents that edit code, so review what the benchmark executes before letting it run unattended.

## Limitations

- Snapshot data, verified 2026-12-22: 952 combined installs across 7 indexed listings; 1,539 GitHub stars; Apache-2.0 license; last pushed 2026-11-17. Counts drift over time.
- The discover and optimize skills ship in both `plugins/evo/skills/` and `plugins/evo/npm/skills/`; the finetuning skill only ships in the source tree.
- Running the loop costs compute: subagents, benchmarks and remote backends (Modal, E2B, Daytona, AWS, Azure) all spend resources.
- evo sends anonymous telemetry by default; disable it with `evo telemetry off` or `EVO_TELEMETRY=0`.
- Without gates, the search will find ways to return a constant or skip work; wire a regression check before trusting any result.

## Related

- [GitNexus - Code Intelligence Engine Skills Setup](/hermes/skills/catalog/abhigyanpatwari-gitnexus-setup)
- [AI Infra Auto-Driven Skills - LLM Serving Setup](/hermes/skills/catalog/bbuf-ai-infra-auto-driven-skills-setup)
- [claude-mem - Persistent Memory for Coding Agents Setup](/hermes/skills/catalog/claude-mem-setup)
- [Claude Software Skills - Coding Skills Collection Setup](/hermes/skills/catalog/claude-software-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Register a gate before the first optimize round; it is what keeps the search honest.
- Seed the benchmark answer in discover (the optimization target, the benchmark command, the metric direction) to skip the questions.
- Let the loop size its own rounds; pass `subagents=1` only for serial, single-resource workloads.
- Read the dashboard's Frontier tab before intervening; it lists each strategy's parameters.
- Keep the CLI, skill files and hook protocol on the same version; `evo update` pins them in lockstep.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
