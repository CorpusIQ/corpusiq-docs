---
title: "LCA Skills - LangChain Academy and LangSmith Setup"
description: "langchain-ai/lca-skills: 1.8K combined installs across 2 indexed listings; LangSmith tracing and code evaluation skills for agent debugging."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/langchain-ai-lca-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "langsmith", "langchain", "evaluation", "tracing"]
---

# LCA Skills - Setup Guide

**Source:** [langchain-ai/lca-skills](https://www.skills.sh/langchain-ai/lca-skills) via skills.sh - 1.8K combined installs across 2 indexed listings; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 3 stars, no LICENSE file, `main` branch, last pushed 2026-02-18, two skills at `skills/langsmith-fetch/SKILL.md` and `skills/langsmith-code-eval/SKILL.md` with bundled inspector scripts (6 files).
**Category:** LLM observability / evaluation
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 6 Pass, 0 Warn, 0 Fail.

LCA Skills is a small collection of agent skills for LangChain Academy and LangSmith workflows. The repo is a separate repository from langchain-ai/langchain-skills and should not be treated as the same suite: it ships only two skills focused on LangSmith tracing and evaluation.

langsmith-fetch pulls LangSmith traces to debug agent behavior, while langsmith-code-eval creates code-based evaluators for LangSmith-traced agents through a nine-step collaborative workflow that inspects trace structure and generates evaluator and experiment-runner code. Both listings pass all three skills.sh scanners, and the repo bundles Python scripts for inspecting datasets and traces.

## Installation

Install all skills:

```bash
npx skills add langchain-ai/lca-skills
```

Install a specific skill by path:

```bash
npx skills add langchain-ai/lca-skills/tree/main/skills/langsmith-code-eval
```

For Claude Code:

```bash
npx skills add langchain-ai/lca-skills -a claude-code
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| langsmith-fetch | 1,745 | Fetch LangSmith traces to debug agent behavior, review conversation history and investigate tool calls. |
| langsmith-code-eval | 52 | Create code-based evaluators for LangSmith-traced agents with a nine-step collaborative workflow and experiment runners. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Agent debugging splits into two questions: what did the agent actually do, and how good was it. These two skills map cleanly onto that split, which makes the repo a useful minimal reference for builders assembling an observability stack around LangSmith.

langsmith-fetch answers the first question by pulling traces so the agent can review the conversation and each tool call instead of reasoning from a vague error. langsmith-code-eval answers the second by turning evaluation criteria into runnable Python evaluators and experiment runners against LangSmith datasets.

Both skills are intentionally small and instruction-focused, which keeps the evaluation loop cheap to wire into an existing agent rather than adopting a larger framework.

## Usage

| You say | What happens |
|---|---|
| "Why did the agent call that tool?" | langsmith-fetch retrieves the trace and walks the tool-call sequence. |
| "Build an evaluator for answer quality" | langsmith-code-eval designs a code-based evaluator and generates the runner. |
| "Score my agent's outputs against this dataset" | Creates evaluators and runs an experiment against the LangSmith dataset. |
| "Inspect the structure of this trace" | Runs the bundled `inspect_trace.py` to show the trace shape before writing an evaluator. |
| "Show me what is in this dataset" | Runs the bundled `inspect_dataset.py` to list the dataset's fields and samples. |

## Verification

Confirm both skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/langchain-ai/lca-skills/main/skills/langsmith-fetch/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/langchain-ai/lca-skills/main/skills/langsmith-code-eval/SKILL.md | head -12
```

Both skills require LangSmith API access to fetch traces and run experiments; confirm your LangSmith credentials are configured before exercising them.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| langsmith-fetch | Pass | Pass | Pass |
| langsmith-code-eval | Pass | Pass | Pass |

The sample covers both indexed listings: 6 Pass, 0 Warn and 0 Fail across the three scanners. The skills read LangSmith traces and datasets and generate evaluator code, so they only act on data your LangSmith account can already access.

## Limitations

- Snapshot data, verified 2026-12-17: 1,797 combined installs across 2 indexed listings; 3 GitHub stars; no LICENSE file; last pushed 2026-02-18. Counts drift over time.
- The repo has no LICENSE file in the tree even though the README states Apache 2.0; treat the license as unconfirmed.
- This is a separate repository from langchain-ai/langchain-skills, not the same suite.
- The repo is lightly maintained: 3 stars, 6 files, last pushed 2026-02-18.
- The skills require LangSmith API access; without credentials they can explain the workflow but cannot fetch traces or run experiments.

## Related

- [LangChain Agent Skills](/hermes/skills/catalog/langchain-skills-setup)
- [LangSmith Skills - LLM Evaluation & Tracing Setup](/hermes/skills/catalog/langsmith-skills-setup)
- [LangChain Agent Skills - LangGraph and LangSmith Setup](/hermes/skills/catalog/soba-labs-langchain-agent-skills-setup)
- [Deep Agents Memory - LangChain Persistent Memory](/hermes/skills/catalog/deep-agents-memory-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run langsmith-fetch first to read the trace, then design the evaluator with langsmith-code-eval.
- Inspect the dataset or trace structure with the bundled scripts before writing evaluation code.
- Install a single skill by path with the `/tree/main/skills/<name>` form when you only need one.
- Treat the nine-step collaborative workflow as the evaluator design checklist, not just code generation.
- Read the EVALUATOR_REFERENCE.md before extending the generated evaluator patterns.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
