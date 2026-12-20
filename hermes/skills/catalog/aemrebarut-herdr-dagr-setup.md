---
title: "herdr-dagr - Agent Swarm DAG Orchestration Setup"
description: "aemrebarut/herdr-dagr: 0.5K combined installs across 1 listing; render your agent swarm as a live DAG in a herdr split pane."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aemrebarut-herdr-dagr-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "orchestration", "dag", "herdr", "multi-agent"]
---

# herdr-dagr - Setup Guide

**Source:** [aemrebarut/herdr-dagr](https://www.skills.sh/aemrebarut/herdr-dagr) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 162 stars, Apache-2.0 license, `main` branch, last pushed 2026-08-23, one skill at `skills/dagr-producer/SKILL.md` plus a Rust `dagr` binary and example run files (58 files).
**Category:** Agent orchestration / workflow visualization
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

herdr-dagr renders your agent swarm as a live DAG in a herdr pane. The `dagr` binary watches a contract-valid `run.json` file that your orchestrator (or any agent onboarded with the shipped skill) maintains, and draws every task, attempt, gate, loop and evidence tier like `git log --graph`.

The shipped skill, dagr-producer, teaches an agent to write and maintain that run file against CONTRACT.md, looping on `dagr check` for feedback. The contract is the load-bearing part: it expresses the task/attempt split, recursive project scopes, typed loop policies, evidence tiers and operator-message correlation.

## Installation

```bash
herdr plugin install aemrebarut/herdr-dagr
npx skills add aemrebarut/herdr-dagr --skill dagr-producer -g
```

Then open the pane from inside herdr:

```bash
herdr plugin action invoke open-dagr --plugin herdr-dagr
```

The plugin gives you the pane; the skill is what gives you something to draw, and it is a separate opt-in command. Standalone (without herdr) you can build the Rust binary and run `dagr view`, `dagr check` and `dagr stats` against a run file.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| dagr-producer | 501 | Emit and maintain a dagr run file (projects, tasks, attempts, gates, evidence, policies) that `dagr view` renders as a DAG. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Multi-agent runs fail in a predictable way: state lives in a JSON file or a status block, so you ask the orchestrator "where are we?" and trust the answer. dagr separates "the agent said done" from "verified" by attaching an evidence tier (verified, reported, heuristic, asserted) to every completion, and draws the whole run as a DAG you watch live.

The skill's own job is narrow and repeatable: maintain a contract-valid run file, looping on `dagr check`. That is a clean example of a skill designed around a schema and a linter rather than a pile of instructions.

The rendering is terminal-native (256-color ANSI, a single Rust binary), so it fits a herdr workflow without a web stack, and the operator can steer mid-run through one editable message to the orchestrator with explicit authority.

## Usage

| You say | What happens |
|---|---|
| "Set up a run file for my review-loop workflow" | Onboards the agent with dagr-producer to write run.json against the contract. |
| "Show me the swarm as a DAG" | Runs `dagr view` and renders tasks, attempts, gates and loops live. |
| "Lint this run file" | Runs `dagr check samples/run.json --strict` and reports contract warnings as errors. |
| "Which attempts are still unverified?" | Folds the graph and reads the unverified count, which folding never buries. |
| "Send the orchestrator a steer" | Opens the message composer with Use judgment / Get guidance / Snooze and explicit authority. |
| "Generate a snapshot for CI" | Runs `dagr view --snapshot` and pipes it to scripts/snapshot-svg.py. |

## Verification

Confirm the producer skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/aemrebarut/herdr-dagr/main/skills/dagr-producer/SKILL.md | head -12
```

After install, check a sample run file against the contract:

```bash
dagr check samples/run.json --strict
dagr --skill
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| dagr-producer | Pass | Pass | Pass |

The single sampled listing passes all three scanners (Gen Agent Trust Hub, Socket and Snyk). The Rust binary is checksum-verified on released tags, and nothing writes into your agent unless you run the install command yourself.

## Limitations

- Snapshot data, verified 2026-12-20: 501 combined installs across 1 indexed listing; 162 GitHub stars; Apache-2.0 license; last pushed 2026-08-23. Counts drift over time.
- The repo is dual-licensed (Apache-2.0 or MIT at your option); the GitHub metadata reports Apache-2.0.
- The pane lives inside herdr; without herdr you get the standalone `dagr` binary but not the live split pane.
- On Windows, the pane-liveness overlay and Enter-to-focus use Unix sockets and are unavailable until herdr exposes a named-pipe link.
- The project sits at v0.3.x and has not been pushed since August 2026; treat it as a working preview rather than a settled tool.

## Related

- [rar-skills (robsonrung) - Agent Engineering Skills Setup](/hermes/skills/catalog/rar-skills-setup)
- [Hyperskills - Review, Research and Orchestration Skills](/hermes/skills/catalog/hyperskills-setup)
- [Loom Agent Orchestrator - Rust Swarm of Claude Code Agents](/hermes/skills/catalog/loom-agent-orchestrator-setup)
- [Oh My ClaudeCode - Agent Workflow Suite Setup](/hermes/skills/catalog/oh-my-claudecode-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the producer skill into the orchestrator, not just the workers; it is what feeds the pane.
- Loop on `dagr check` while the agent writes the run file; the skill treats it as the feedback loop.
- Keep the contract in mind: a gate is a project milestone, never a child of whichever input ran last.
- Bind `open-dagr` to a key in ~/.config/herdr/config.toml so the pane always opens where you want it.
- If a terminal font renders the working glyph unevenly, set DAGR_WORKING_GLYPH=* for a single-cell ASCII mark.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
