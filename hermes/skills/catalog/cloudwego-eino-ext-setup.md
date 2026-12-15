---
title: "CloudWeGo Eino Ext - Go LLM Framework Extensions Setup"
description: "cloudwego/eino-ext: 1.6K combined installs across 4 listings; official extensions for the Eino Go LLM framework, from components to callbacks."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cloudwego-eino-ext-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "go", "llm framework", "eino"]
---

# CloudWeGo Eino Ext - Setup Guide

**Source:** [cloudwego/eino-ext](https://www.skills.sh/cloudwego/eino-ext) via skills.sh - 1.6K combined installs across 4 indexed listings; first seen Dec 15, 2026 (morning sweep)
**GitHub:** 848 stars, Apache-2.0 license, `main` branch, last pushed 2026-11-30, a large Go monorepo (1,312 files) with four skills under `skills/` (eino-agent, eino-guide, eino-compose, eino-component).
**Category:** Go LLM framework / Eino extensions
**Quality Tier:** 🟠 Orange. 4 of 4 sampled skills, 3 scanners each: 11 Pass, 0 Warn, 1 Fail.

`cloudwego/eino-ext` is the official extensions repository for Eino, CloudWeGo's Go framework for building LLM applications. The repo hosts component implementations (ChatModel, Tool, Retriever, Indexer, Embedding and more), callback handlers for tracing systems such as Langfuse and LangSmith, and DevOps tooling for visualized debugging and graph editing.

The four indexed skills cover the framework end to end: eino-guide for concepts and navigation, eino-component for selecting and configuring components, eino-compose for Graph/Chain/Workflow orchestration, and eino-agent for the agent development kit. Each ships as a `SKILL.md` under `skills/` with a `reference/` folder of deeper docs, inside a repo whose main README is framework-level rather than skills-specific.

## Installation

The repo README is the framework-level Eino extension README and does not document a skills install flow; the install command comes from the skills.sh listing:

```bash
npx skills add cloudwego/eino-ext
```

The four skills live under `skills/` in the eino-ext monorepo as `SKILL.md` files, each with a `reference/` folder of deeper markdown docs.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| eino-agent | 412 | Build Eino agents with the ADK: ChatModelAgent with ReAct, middleware, the event-driven Runner, human-in-the-loop, model resilience and push-based TurnLoop. |
| eino-guide | 397 | Answer general questions about Eino, get started, or navigate the framework concepts and decide which Eino skill to use. |
| eino-compose | 397 | Orchestrate Eino pipelines with Graph, Chain and Workflow, including streaming, branching, parallelism and checkpointed state. |
| eino-component | 393 | Choose and configure Eino components: ChatModel, AgenticModel, Embedding, Retriever, Indexer, Tool, document loaders/parsers, prompts and callbacks. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Eino is a real framework with a real learning curve: components, orchestration graphs and an agent development kit each have their own abstractions. These four skills compress that into navigable knowledge, so an agent can pick the right component or compose a graph without re-deriving the framework's API surface.

The division of labor is the value: eino-guide routes the question, eino-component selects configuration, eino-compose builds the graph, and eino-agent handles the ADK. A Hermes agent writing Go LLM applications can lean on the skill that matches the task instead of holding the whole framework in context.

For builders, this is also a clean example of skills living inside a mature monorepo, with each skill's `reference/` folder pointing at focused markdown docs rather than one giant prompt.

## Usage

| You say | What happens |
|---|---|
| "Build a ReAct agent in Go with Eino" | eino-agent configures a ChatModelAgent with the ReAct pattern and middleware. |
| "Which Eino component do I use for embeddings?" | eino-component selects and configures the matching Embedding implementation. |
| "Compose a multi-step Eino pipeline" | eino-compose builds the Graph or Chain and wires streaming between nodes. |
| "I am new to Eino, where do I start?" | eino-guide walks the framework concepts and points to the right skill. |
| "Add human-in-the-loop to my agent" | eino-agent sets up interrupt/resume in the Runner. |
| "Wire Langfuse tracing into my Eino app" | eino-component configures the Langfuse callback handler. |

## Verification

Probe the skills before installing. All four SKILL.md files and the README return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/cloudwego/eino-ext/main/skills/eino-agent/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/cloudwego/eino-ext/main/skills/eino-guide/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/cloudwego/eino-ext/main/skills/eino-component/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/cloudwego/eino-ext/main/skills/eino-compose/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/cloudwego/eino-ext/main/README.md | head -20
```

Skills live under `skills/<name>/SKILL.md` with a `reference/` folder each. Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| eino-agent | Fail | Pass | Pass |
| eino-guide | Pass | Pass | Pass |
| eino-compose | Pass | Pass | Pass |
| eino-component | Pass | Pass | Pass |

The sample covers 4 of 4 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 1,599 combined installs across 4 indexed listings; 848 GitHub stars; Apache-2.0; last pushed 2026-11-30. Counts drift over time.
- eino-agent carries a Gen Agent Trust Hub Fail, the single Fail across the four sampled skills.
- The repo README is framework-level and documents no skills install flow; the skills CLI command comes from the skills.sh listing.
- The monorepo is large (1,312 files), and the skills are a small slice of it; most of the repo is Go component code, not skills.
- The README is bilingual (README.md and README.zh_CN.md), so some deep component docs are Chinese-first.

## Related

- [LangChain Agent Skills](/hermes/skills/catalog/langchain-skills-setup)
- [CXUU Golang Skills - Go Engineering Suite](/hermes/skills/catalog/cxuu-golang-skills-setup)
- [OpenAI Agents Python Skills - Multi-Agent Setup](/hermes/skills/catalog/openai-agents-python-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with eino-guide when the task is unframed; it routes to the right specialist skill.
- Use eino-component's reference list before writing glue code: OpenAI, Claude, Gemini, Milvus, Elasticsearch and Redis implementations are already covered.
- Let eino-compose own the graph wiring rather than hand-rolling orchestration in your own code.
- Report security issues to ByteDance Security (security.bytedance.com/src) instead of opening a public issue, per the README.
- Review eino-agent closely before production use; it is the one sampled skill with a Gen Agent Trust Hub Fail.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
