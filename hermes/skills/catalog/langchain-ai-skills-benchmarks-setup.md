---
title: "LangChain Skills Benchmarks - Agent Skill Design Testing"
description: "langchain-ai/skills-benchmarks: 1.3K combined installs across 22 listings; a benchmark harness measuring how skill docs shape agent code quality."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/langchain-ai-skills-benchmarks-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "langchain", "langgraph", "benchmarking"]
---

# LangChain Skills Benchmarks - Setup Guide

**Source:** [langchain-ai/skills-benchmarks](https://www.skills.sh/langchain-ai/skills-benchmarks) via skills.sh - 1.3K combined installs across 22 indexed listings; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 120 stars, MIT license, `main` branch, last pushed 2026-09-21, skills under `skills/main/` (production), `skills/benchmarks/` (benchmark variations) and `skills/noise/` (distractors), plus a Docker task harness, treatments and scaffolds (2,035 files).
**Category:** Agent skill benchmarking and LangChain, LangGraph, Deep Agents guidance
**Quality Tier:** 🟡 Yellow. 20 of 22 sampled skills, 3 scanners each: 57 Pass, 3 Warn, 0 Fail.

LangChain's skills-benchmarks is a harness for measuring how skill documentation design affects an agent's adherence to recommended patterns, not a conventional skill bundle. It runs Claude Code inside Docker against self-contained tasks, applies a treatment (a skill configuration such as all production skills, a single variation, or none as control), validates the produced artifacts, and reports pass rates. The same pipeline runs under pytest for Python and vitest for TypeScript, with results logged locally and to LangSmith.

The indexed listings span three families: 13 production skills under skills/main/ (LangChain, LangGraph, Deep Agents, LangSmith guidance), benchmark variations under skills/benchmarks/ (split and merged treatments of the same material), and five distractor skills under skills/noise/ that exercise interference. A few indexed names have no direct directory match: react-components, api-docs, database-migrations, testing-patterns and docker-patterns live under skills/noise/ with underscore names, while langchain-agents has no counterpart in the current tree.

## Installation

The repo's README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add langchain-ai/skills-benchmarks
```

The README documents the benchmark harness, not a skill install. To run the harness after cloning, set up Python or TypeScript and run a task:

```bash
uv sync
uv run pytest tests/tasks/test_tasks.py --task=lc-basic --treatment=ALL_MAIN_SKILLS -v
```

Requirements are Python 3.11+ or Node.js 20+, Docker for sandboxed execution, the Claude Code CLI, and OPENAI_API_KEY, LANGSMITH_API_KEY and ANTHROPIC_API_KEY.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| react-components | 89 | Noise/distractor skill for benchmark interference tests: modern React component patterns with hooks and TypeScript. |
| langgraph-fundamentals | 70 | Writing LangGraph code: StateGraph, state schemas, nodes, edges, Command, Send, invoke, streaming and error handling. |
| langsmith-trace | 67 | Adding LangSmith tracing and querying or exporting trace data, via the langsmith CLI. |
| langchain-oss-primer | 65 | Starting point for LangChain, Deep Agents or LangGraph projects: framework selection, archetypes, dependency setup and which skills to load next. |
| deep-agents-core | 65 | Building Deep Agents apps: create_deep_agent(), harness architecture, SKILL.md format and configuration options. |
| langchain-dependencies | 64 | Package versions, installation and dependency management for LangChain, LangGraph, LangSmith and Deep Agents. |
| langchain-fundamentals | 63 | Creating LangChain agents with create_agent, defining tools, and middleware for human-in-the-loop and error handling. |
| langgraph-persistence | 62 | Persisting LangGraph state, remembering conversations, time travel and subgraph checkpointer scoping. |
| api-docs | 62 | Noise/distractor skill for benchmark interference tests: OpenAPI documentation and REST API design patterns. |
| langchain-rag | 61 | Building retrieval-augmented generation: loaders, RecursiveCharacterTextSplitter, embeddings and vector stores (Chroma, FAISS, Pinecone). |
| database-migrations | 61 | Noise/distractor skill for benchmark interference tests: database migration patterns and schema versioning. |
| framework-selection | 61 | Choosing the right framework layer (LangChain, LangGraph, Deep Agents) before writing agent code. |
| testing-patterns | 60 | Noise/distractor skill for benchmark interference tests: unit and integration testing best practices. |
| langgraph-human-in-the-loop | 60 | Human-in-the-loop patterns in LangGraph: interrupt(), Command(resume=...), approval workflows and error handling. |
| langchain-middleware | 59 | Human-in-the-loop approval, custom middleware, and structured output with Pydantic and Zod. |
| deep-agents-orchestration | 59 | Subagents, task planning and human approval in Deep Agents: SubAgentMiddleware, TodoList and HITL interrupts. |

The remaining 6 indexed listings range from 24 to 58 installs.

## Why This Matters for Hermes Agents

The premise of the repo is that skill documentation design changes agent behavior: the same task, run under different skill treatments, produces different pass rates. That is directly useful to anyone publishing a skill, because it supplies an evidence-based answer to the question of whether to split one large skill into many small ones or merge them.

The production skills under skills/main/ are themselves a high-quality reference set. Each is a focused, single-topic SKILL.md that says when to invoke it and what it covers, and several name their dependencies on other skills, which is the pattern the benchmark is validating.

The harness design is also reusable: a Docker-isolated task with an instruction.md prompt, a task.toml metadata file and a validation script that scores the agent's artifacts. A builder can lift that shape to measure their own skills against a task suite rather than guessing at quality.

## Usage

| You say | What happens |
|---|---|
| "Run the lc-basic task with all production skills" | Executes the task in Docker under the ALL_MAIN_SKILLS treatment and scores it. |
| "Run the CONTROL treatment for comparison" | Runs the same task with no skills loaded as the baseline. |
| "Collect every task and treatment combination" | Lists combinations so you can schedule a full sweep. |
| "Trace this benchmark run to LangSmith" | Logs the experiment and, with TRACE_TO_LANGSMITH, nests the Claude Code traces. |
| "Draft a LangGraph agent with human approval" | Loads langgraph-human-in-the-loop for interrupt() and Command resume patterns. |
| "Pick the right framework before I write any code" | Loads framework-selection to choose LangChain, LangGraph or Deep Agents. |

## Verification

Confirm representative skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/langchain-ai/skills-benchmarks/main/skills/main/langgraph-fundamentals/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/langchain-ai/skills-benchmarks/main/skills/noise/react_components/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| react-components | Pass | Pass | Pass |
| langgraph-fundamentals | Pass | Pass | Pass |
| langsmith-trace | Pass | Pass | Warn |
| langchain-oss-primer | Pass | Pass | Pass |
| deep-agents-core | Pass | Pass | Pass |
| langchain-dependencies | Pass | Pass | Pass |
| langchain-fundamentals | Pass | Pass | Pass |
| langgraph-persistence | Pass | Pass | Pass |
| api-docs | Pass | Pass | Pass |
| langchain-rag | Pass | Pass | Warn |
| database-migrations | Pass | Pass | Pass |
| framework-selection | Pass | Pass | Pass |
| testing-patterns | Pass | Pass | Pass |
| langgraph-human-in-the-loop | Pass | Pass | Pass |
| langchain-middleware | Pass | Pass | Pass |
| deep-agents-orchestration | Pass | Pass | Pass |
| langsmith-evaluator | Pass | Pass | Warn |
| deep-agents-memory | Pass | Pass | Pass |
| langsmith-dataset | Pass | Pass | Pass |
| docker-patterns | Pass | Pass | Pass |

The sample covers 20 of 22 indexed listings; two listings (langchain-agents and ecosystem-primer) have no verdict rows. There are zero Fails; three listings carry a Snyk Warn (langsmith-trace, langchain-rag, langsmith-evaluator). The repo is from the LangChain org, but the harness runs the Claude Code CLI inside Docker with permissions relaxed for headless operation, so run it in an isolated environment.

## Limitations

- Snapshot data, verified 2026-12-17: 1,328 combined installs across 22 indexed listings; 120 GitHub stars; MIT license; last pushed 2026-09-21. Counts drift over time.
- Five listings (react-components, api-docs, database-migrations, testing-patterns, docker-patterns) are distractor skills under skills/noise/ with underscore directory names that differ from their hyphenated indexed names.
- One listing, langchain-agents, has no counterpart in the current tree; its install count comes from the skills.sh index only.
- The repo is a benchmark harness first; installing it as skills does not give you a working LangChain agent on its own.
- The harness runs the Claude Code CLI in Docker and needs three API keys, so it is not a lightweight install.

## Related

- [LangSmith Skills - LLM Evaluation & Tracing Setup](/hermes/skills/catalog/langsmith-skills-setup)
- [LangChain Agent Skills](/hermes/skills/catalog/langchain-skills-setup)
- [AgentSeek Skills - LangChain and LangSmith Dev Setup](/hermes/skills/catalog/agentseek-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the production skills under skills/main/ as examples of a well-scoped SKILL.md, even if you never run the harness.
- Use pytest for benchmark runs; the vitest runner serializes Docker execution and is meant for verification.
- Interrupted runs can orphan LangSmith resources; the README documents which projects and datasets to clean up.
- Treat the noise/ skills as interference test fixtures, not guidance to follow.
- The framework-selection and langchain-oss-primer skills both insist they load first, so follow that ordering when you build with them.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
