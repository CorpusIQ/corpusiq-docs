---
title: "Google ADK Python - Agent Development Kit Setup"
description: "Setup guide for google/adk-python: 2.2K combined installs across 18 indexed listings; agent-builder, debug and eval skills for ADK Python."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/google-adk-python-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "agent development kit", "python", "google"]
---

# Google ADK Python - Setup Guide

**Source:** [google/adk-python](https://www.skills.sh/google/adk-python) via skills.sh - 2.2K combined installs across 18 indexed listings; first seen December 2026 (Dec 13, 2026 morning sweep)

**GitHub:** 22,642 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-13. The agent skills live under `.agents/skills/<name>/SKILL.md`, with additional skills under `contributing/samples/` and `src/google/adk/integrations/bigquery/skills/`.

**Category:** Agent Development Kit (ADK) contributor and developer skills

**Quality Tier:** 🟡 Yellow. 18 of 18 sampled skills, 3 scanners each: 34 Pass, 5 Warn, 0 Fail.

google/adk-python is Google's open-source, code-first Python toolkit for building, evaluating, and deploying sophisticated AI agents with flexibility and control. The repo bundles a set of agent skills for ADK contributors and developers: an agent-builder that assembles agents and workflows, plus skills for debugging, architecture, style, review, documentation, sample authoring, git conventions and snippet verification.

The skills.sh index lists 18 skills from this repo, dominated by adk-agent-builder (893 installs); the long tail reaches down to 1-install listings such as adk-pr-analyze and bigquery-ai-ml. These are contributor tooling rather than end-user agent skills: they encode how to build, review, document and ship ADK code itself.

## Installation

Install the ADK Python framework, then the agent skills:

```bash
# Install the framework (Python 3.11+)
pip install google-adk

# Optional integrations
pip install "google-adk[extensions]"

# Install the agent skills (Agent Skills format)
npx skills add google/adk-python
```

ADK ships a CLI and dev server with the framework: `adk run path/to/my_agent` and `adk web path/to/agents_dir`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| adk-agent-builder | 893 | Build ADK Python agents: LLM agents with tools, graph workflows, conditional routing, fan-out and join, schema-validated delegation, human-in-the-loop pauses and pytest coverage. |
| adk-debug | 165 | Diagnose misbehaving ADK agents via sessions, events, tool calls and the request sent to the model; covers the adk run CLI and adk web dev server endpoints. |
| adk-architecture | 164 | Explain how the ADK runtime fits together: node and graph execution, Context and Event flow, checkpoint and resume, tracing and the public API rules. |
| adk-style | 139 | Apply ADK Python style and conventions: private-by-default visibility, imports, type hints, Pydantic v2, formatting, docstrings, logging and test layout. |
| adk-setup | 127 | Set up a local ADK dev environment: uv virtualenv, dependency extras, pre-commit hooks and a first unit-test run. |
| adk-sample-creator | 119 | Create a new sample agent under contributing/samples/ following the conventions the existing samples use. |
| adk-git | 113 | Write commit messages and PR descriptions using ADK Conventional Commits scopes, subject lines and the linked-issue and testing-plan sections. |
| adk-review | 109 | Review uncommitted ADK changes and report correctness, design, public-API, test, sample and documentation gaps as a prioritized findings report. |
| adk-unit-guide | 104 | Write a hands-on developer guide for one ADK code unit with a minimal runnable example, options table and limitations. |
| adk-unit-design | 96 | Write an as-built architecture document for one ADK code unit to docs/design/, describing the code as implemented. |
| adk-verify-snippets | 92 | Verify that every Python block in a Markdown file compiles and runs, with a pass/fail report per snippet. |
| weather-skill | 58 | Provide weather information from reference data, used as a sample skill in the environment-and-skills samples. |

The remaining 6 indexed listings range from 1 to 2 installs.

## Why This Matters for Hermes Agents

ADK is Google's agent framework, and these skills encode how the ADK maintainers expect agent code to be written, reviewed and documented. For a Hermes agent working in an ADK codebase, adk-agent-builder turns "build me an agent" into correct, tested code instead of a plausible approximation, while adk-debug and adk-architecture cover the failure and design modes respectively. The review, style, git and documentation skills together form a ready-made contribution loop: review a diff, follow house style, word the commit, and document the unit. The caveat is scope: these are contributor skills for the adk-python repo itself, and their value outside that repo is as reference material for how a mature agent framework is engineered.

## Usage

| You say | What happens |
|---|---|
| "Build an agent with tools and a workflow" | adk-agent-builder writes the LLM agent, graph nodes, routing and pytest coverage. |
| "Why is my agent looping?" | adk-debug inspects sessions, events and tool calls to find the cause. |
| "How does ADK checkpoint and resume work?" | adk-architecture explains the runtime model and event flow. |
| "Review my changes" | adk-review produces a prioritized findings report across correctness, API stability and docs. |
| "Write a guide for this class" | adk-unit-guide writes a runnable developer guide under docs/guides/. |
| "Do the code snippets in this doc run?" | adk-verify-snippets extracts and executes each Python block and reports pass/fail. |
| "Set up my checkout" | adk-setup creates the uv virtualenv, installs extras and runs a first test. |

## Verification

Confirm the framework installed, then review a shipped SKILL.md on `main` before relying on it (returns 200):

```bash
pip show google-adk | head -3
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/google/adk-python/main/.agents/skills/adk-agent-builder/SKILL.md
```

The skills ship in the repo under `.agents/skills/`; after `npx skills add google/adk-python`, confirm they landed in your agent's skills directory.

## Security

skills.sh verdicts for sampled skills (verified Dec 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| adk-agent-builder | Pass | Pass | Pass |
| adk-debug | Pass | Pass | Warn |
| adk-architecture | Pass | Pass | Pass |
| adk-style | Pass | Pass | Warn |
| adk-setup | Pass | Pass | Warn |
| adk-sample-creator | Pass | Pass | Pass |
| adk-git | Pass | Pass | Pass |
| adk-review | Pass | Pass | Pass |
| adk-unit-guide | Pass | Pass | Pass |
| adk-unit-design | Pass | Pass | Pass |
| adk-verify-snippets | Pass | Warn | Warn |
| weather-skill | Pass | Pass | Pass |
| adk-pr-triage | not parsed | not parsed | not parsed |
| adk-issue | not parsed | not parsed | not parsed |
| adk-issue-fix | not parsed | not parsed | not parsed |
| adk-issue-analyze | not parsed | not parsed | not parsed |
| adk-pr-analyze | not parsed | not parsed | not parsed |
| bigquery-ai-ml | Pass | Pass | Pass |

## Limitations

- Snapshot data, verified Dec 13, 2026: 2,189 combined installs across 18 indexed listings; 22,642 GitHub stars; Apache-2.0; last pushed 2026-12-13. Counts drift over time.
- Five sampled skills (adk-pr-triage, adk-issue, adk-issue-fix, adk-issue-analyze, adk-pr-analyze) have no parsed security verdicts; their pages returned no scannable content.
- These are contributor skills for the adk-python repo itself; they reference ADK internals, repo conventions and repo-local paths rather than general agent behavior.
- weather-skill appears at three paths under contributing/samples/environment_and_skills/, each describing the same sample skill.
- The six smallest listings (adk-pr-triage through bigquery-ai-ml) carry 1 to 2 installs each.

## Related

- [Agentic MCP - Agent-MCP Integration Setup](/hermes/skills/catalog/agentic-mcp-setup)
- [Build MCP Server - Anthropic Official Setup Guide](/hermes/skills/catalog/build-mcp-server-setup)
- [Gohypergiant Agent Skills - Engineering Collection](/hermes/skills/catalog/agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use adk-agent-builder for building agents, not adk-architecture or adk-debug; each skill names what it is not for, and cross-using them wastes context.
- Read the "Don't use" clause in each skill before invoking it; the ADK skills are heavily scoped by exclusion.
- For a change touching Runner, Workflow, BaseNode or a public API, run adk-review; it is required for those paths.
- Install the framework before the skills; most skills assume an ADK checkout or the google-adk package is present.
- Run adk-verify-snippets after editing any Markdown with Python examples to catch stale code blocks.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
