---
title: "LangChain Agent Skills - LangGraph and LangSmith Setup"
description: "soba-labs/langchain-agent-skills: 0.4K combined installs across 10 listings; langgraph, langsmith and deepagents skills for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/soba-labs-langchain-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "langchain", "langgraph", "langsmith"]
---

# LangChain Agent Skills - Setup Guide

**Source:** [soba-labs/langchain-agent-skills](https://www.skills.sh/soba-labs/langchain-agent-skills) via skills.sh - 0.4K combined installs across 10 indexed listings; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 108 stars, MIT license, `main` branch, last pushed 2026-11-11, ten skill packages at skills/<name>/SKILL.md (nine production skills plus skill-creator).
**Category:** LangChain / LangGraph / LangSmith development skills
**Quality Tier:** 🟡 Yellow. 10 of 10 sampled skills, 3 scanners each: 22 Pass, 8 Warn, 0 Fail.

soba-labs/langchain-agent-skills is a collection of agent-optimized skills for coding assistants working across the LangChain ecosystem, built and maintained by Soba Labs (a LangChain Ambassador agency). The ten skills span the full development lifecycle: project setup, multi-agent coordination, state management, error handling, testing and evaluation, trace analysis, production deployment, Deep Agents setup, and Deep Agents planning.

Each skill is a self-contained package with a SKILL.md entry point plus optional scripts, references, and templates, so an agent loads only the guidance it needs. The skills are harness-agnostic: Claude Code, Codex, and OpenCode all read the same format, and the repo ships marketplace or plugin manifests for each.

## Installation

Install every skill with the open skills CLI:

```bash
npx skills add soba-labs/langchain-agent-skills
```

Or install a single skill:

```bash
npx skills add soba-labs/langchain-agent-skills --skill langgraph-agent-patterns
```

As a Claude Code plugin, add the marketplace and install a bundle:

```
/plugin marketplace add soba-labs/langchain-agent-skills
/plugin install langgraph-skills@soba-labs-langchain-agent-skills
```

Three bundles ship: `langgraph-skills` (project setup, agent patterns, state management, error handling), `langsmith-skills` (trace analyzer, deployment), and `deepagents-skills` (setup and configuration, planning and todos). Each bundle also includes skill-creator. For other assistants, copy a skill folder into the supported skills directory (`.claude/skills/`, `.agents/skills/`, or `.opencode/skills/`) or point the assistant at a SKILL.md path directly.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| langgraph-agent-patterns | 60 | Multi-agent coordination patterns: supervisor-subagent, router, orchestrator-worker, and handoffs. |
| langgraph-state-management | 50 | Design state schemas, reducers, persistence, and checkpointing for LangGraph graphs. |
| langgraph-testing-evaluation | 49 | Test and evaluate LangGraph/LangChain agents with unit tests, trajectory evals, and LangSmith dataset evals. |
| langgraph-error-handling | 46 | Handle LangGraph failures with RetryPolicy, LLM recovery loops, and human-in-the-loop escalation. |
| langgraph-project-setup | 41 | Initialize LangGraph projects with structure, langgraph.json config, env vars, and dependencies. |
| deepagents-setup-configuration | 36 | Initialize, configure, and validate Deep Agents projects in Python or JavaScript. |
| langsmith-trace-analyzer | 32 | Fetch, organize, and analyze LangSmith traces for debugging and evaluation. |
| deepagents-planning-todos | 31 | Use the write_todos tool for task planning and decomposition in Deep Agents. |
| langsmith-deployment | 30 | Deploy and operate production agent servers with LangSmith Deployment (Cloud, Hybrid, Standalone). |
| skill-creator | 27 | Guidance for creating effective skills that extend an agent's capabilities. |

No indexed listings fall below the threshold; all 10 appear above.

## Why This Matters for Hermes Agents

LangGraph applications fail in predictable places: multi-agent coordination, state design, error recovery, and evaluation all have documented patterns that a general coding model gets wrong without reference material. These skills package those patterns as focused guidance with concrete examples and scripts, so an agent implements the current v1 approach instead of an outdated or improvised one.

The collection is deliberately layered: project setup bootstraps a repo correctly, agent patterns shape the graph topology, state management handles persistence, error handling makes runs recoverable, and testing plus trace analysis close the loop on quality. Deployment guidance then carries the same application to LangGraph Cloud, Hybrid, or Standalone with monitoring.

For Hermes specifically, the skills are drop-in markdown guidance, not a runtime dependency. An agent reads the relevant SKILL.md plus its references when the task matches, which keeps context small and the guidance current with the LangChain/LangGraph/LangSmith docs.

## Usage

| You say | What happens |
|---|---|
| `Add supervisor and handoff patterns to this LangGraph app` | Loads langgraph-agent-patterns to implement multi-agent coordination with matching examples. |
| `Set up state persistence with a Postgres checkpointer` | Applies langgraph-state-management patterns for schemas, reducers, and persistence. |
| `Write unit tests and trajectory evals for this agent` | Loads langgraph-testing-evaluation to scaffold tests and LangSmith dataset evaluations. |
| `Retry transient failures with an LLM recovery loop` | Applies langgraph-error-handling retry and recovery patterns with Command routing. |
| `Deploy this graph to LangGraph Cloud` | Walks langsmith-deployment for Cloud, Hybrid, or Standalone deployment and rollback. |
| `Analyze these LangSmith traces for failures` | Uses langsmith-trace-analyzer to fetch traces and bucket outcomes for debugging. |

## Verification

Probe a skill before installing. The SKILL.md at skills/langgraph-agent-patterns/SKILL.md returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/soba-labs/langchain-agent-skills/main/skills/langgraph-agent-patterns/SKILL.md | head -20
```

Each of the ten packages under skills/ carries its own SKILL.md entry point with frontmatter, and most add scripts/, references/, and assets/ directories with examples and templates.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| langgraph-agent-patterns | Pass | Warn | Warn |
| langgraph-state-management | Pass | Warn | Pass |
| langgraph-testing-evaluation | Pass | Warn | Warn |
| langgraph-error-handling | Warn | Pass | Pass |
| langgraph-project-setup | Pass | Pass | Pass |
| deepagents-setup-configuration | Warn | Pass | Pass |
| langsmith-trace-analyzer | Pass | Pass | Warn |
| deepagents-planning-todos | Pass | Pass | Pass |
| langsmith-deployment | Pass | Pass | Pass |
| skill-creator | Pass | Pass | Pass |

The sample covers 10 of 10 indexed listings. There are no Fail cells in the sample; the Warn cells land on Socket and Snyk for several LangGraph skills and on the Gen Agent Trust Hub for langgraph-error-handling and deepagents-setup-configuration.

## Limitations

- Snapshot data, verified 2026-12-16: 402 combined installs across 10 indexed listings; 108 GitHub stars; MIT license; last pushed 2026-11-11. Counts drift over time.
- These are guidance skills, not runtimes: you still need the LangChain, LangGraph, and LangSmith packages installed in the target project.
- skill-creator is a meta-skill for extending the collection itself, not a LangGraph development capability.
- The contributor workflow expects a Python 3.12 venv via uv; the repo root carries `.claude/skills` and `.agents/skills` symlinks, and Windows contributors may need `git config core.symlinks true`.
- All ten indexed listings have a matching directory in the current skills/ tree.

## Related

- [LangChain Agent Skills](/hermes/skills/catalog/langchain-skills-setup)
- [AgentSeek Skills - LangChain and LangSmith Dev Setup](/hermes/skills/catalog/agentseek-setup)
- [Deep Agents Memory - LangChain Persistent Memory](/hermes/skills/catalog/deep-agents-memory-setup)
- [LangSmith Skills - LLM Evaluation & Tracing Setup](/hermes/skills/catalog/langsmith-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with --skill to keep the agent's context focused on the pattern in play.
- Use the Claude Code plugin bundles (langgraph-skills, langsmith-skills, deepagents-skills) to install related skills in a single step.
- For an assistant without skill support, point it at a path, for example `Read skills/langsmith-deployment/SKILL.md for production deployment guidance`.
- Validate a skill before contributing with `uv run skills/skill-creator/scripts/quick_validate.py skills/<skill-name>/`.
- Generate a supervisor graph or visualize one with the scripts in skills/langgraph-agent-patterns/scripts/.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
