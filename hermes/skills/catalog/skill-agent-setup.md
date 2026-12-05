---
title: "Skill Agent - Omni Agent Skill Library Setup"
description: "alleneee/skill-agent: 4,536 combined installs across 13 indexed listings, a FastAPI AI agent framework bundling 13 reusable skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/skill-agent-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "omni agent", "multi-agent", "mcp"]
---

# Skill Agent - Setup Guide

**Source:** [alleneee/skill-agent](https://www.skills.sh/alleneee/skill-agent) via skills.sh - 4,536 combined installs across 13 indexed listings; first seen 2026-12-05 (morning sweep).

**GitHub:** [alleneee/skill-agent](https://github.com/alleneee/skill-agent), 27 stars, no repository-level license file, branch main, last pushed 2026-03-24, not archived. 13 SKILL.md files under `src/omni_agent/skills/<name>/` in a 435-file tree.

**Category:** Agent Skill Library - 13 reusable skills bundled in the Omni Agent FastAPI framework.

**Quality Tier:** 🟠 Orange - 13 sampled skills: 35 Pass, 3 Warn, 1 Fail (artifacts-builder, Gen Agent Trust Hub); no repository-level license file.

alleneee/skill-agent is the Omni Agent project, a production-grade AI agent framework built on FastAPI that supports 100+ LLM providers through LiteLLM, MCP tool integration, multi-agent collaboration, RAG knowledge retrieval, and sandboxed execution. It bundles 13 skills under `src/omni_agent/skills/<name>/`, each a plain SKILL.md that the framework's `get_skill` tool loads on demand by name.

The set is largely a vendored copy of Anthropic's example skills (canvas-design, algorithmic-art, mcp-builder, artifacts-builder, slack-gif-creator, theme-factory, brand-guidelines, internal-comms, webapp-testing, and a template-skill), plus three Omni Agent additions: travel-planner, self-improvement, and memory-management, the latter two documented in Chinese. The repo also carries a vendored `.claude-plugin/marketplace.json` manifest (a copy of Anthropic's `anthropic-agent-skills` marketplace) and a vendored skills README describing Claude Code plugin registration.

## Installation

```bash
# Clone the repo; the 13 skills live under src/omni_agent/skills/<name>/
git clone https://github.com/alleneee/skill-agent

# Install dependencies and run the Omni Agent framework (skills are built in)
uv sync
make dev
# or
uv run uvicorn omni_agent.main:app --reload --host 0.0.0.0 --port 8000

# The framework's get_skill tool loads skills by name from src/omni_agent/skills/
```

The skills are built in to the framework rather than fetched through a package registry; there is no `npx skills add` path. The vendored `.claude-plugin/marketplace.json` names the set as an `anthropic-agent-skills` plugin marketplace, but it is a copy of Anthropic's manifest and does not list all 13 of this repo's skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| travel-planner | 374 | Creates comprehensive travel itineraries with destination analysis, budget planning, transportation, accommodation, and local insights. |
| self-improvement | 357 | Sinks high-value experience into `.learnings/` on unexpected failures, user corrections, or reusable project patterns, then promotes it to a project rule or skill. |
| memory-management | 351 | Manages reading, writing, and updating of user memory files for preferences, user profiles, habit patterns, and session context. |
| mcp-builder | 346 | Guide for creating high-quality MCP servers that let LLMs interact with external agents, in Python (FastMCP) or Node/TypeScript (MCP SDK). |
| webapp-testing | 346 | Toolkit for testing local web apps with Playwright: UI verification, debugging, browser screenshots, and browser logs. |
| internal-comms | 346 | Write internal communications such as status reports, leadership updates, 3P updates, newsletters, FAQs, and incident reports. |
| canvas-design | 346 | Create visual art in .png and .pdf documents such as posters, art, and static designs. |
| template-skill | 345 | Placeholder template: "Replace with description of the skill and when Claude should use it." |
| slack-gif-creator | 345 | Toolkit for animated GIFs optimized for Slack, with size validators and composable animation primitives. |
| theme-factory | 345 | Style artifacts (slides, docs, reports, HTML landing pages) with 10 pre-set themes or generate a new one. |
| brand-guidelines | 345 | Apply Anthropic's brand colors and typography to artifacts that need the Anthropic look and feel. |
| artifacts-builder | 345 | Build elaborate multi-component claude.ai HTML artifacts using React, Tailwind CSS, and shadcn/ui. |
| algorithmic-art | 345 | Create algorithmic art using p5.js with seeded randomness, flow fields, and particle systems. |

The table covers all 13 indexed listings.

## Why This Matters for Hermes Agents

For a Hermes agent this is a reusable library of 13 well-defined skills rather than a bespoke integration. Each skill is a plain SKILL.md under `src/omni_agent/skills/<name>/`, so the agent can read the contract directly before loading it. Most of the set is Anthropic's example material, which means the creative, technical, and communication skills (canvas-design, artifacts-builder, mcp-builder, webapp-testing, slack-gif-creator, theme-factory, brand-guidelines, internal-comms, and algorithmic-art) are widely exercised reference patterns. Three additions are specific to this project: travel-planner, self-improvement, and memory-management, the latter two written in Chinese. The framework exposes a `get_skill` tool that loads a skill by name, so activation is cheap and on demand. For a builder, template-skill is a useful starting point for authoring new skills, and mcp-builder is directly relevant to extending an agent with external tools. The main caveat is provenance: the bundled marketplace manifest and skills README are vendored copies of Anthropic's, so treat the set as reference material and verify each skill before production use.

## Usage

| You say | What happens |
|---|---|
| "Plan a week-long trip to Japan" | travel-planner builds an itinerary with destinations, budget, transport, and accommodation. |
| "Remember the user prefers short answers" | memory-management writes the preference into the user memory files. |
| "Build an MCP server for this API" | mcp-builder provides Python (FastMCP) and Node/TypeScript guidance for a well-designed server. |
| "Test this local web app's login flow" | webapp-testing drives the app with Playwright and reports UI behavior and browser logs. |
| "Make a Slack GIF of a rocket launching" | slack-gif-creator composes an animated GIF with Slack size validation. |
| "Style this report with a consistent theme" | theme-factory applies one of 10 pre-set themes or generates a new one. |

## Verification

```bash
# Confirm a skill landed (after cloning the repo)
ls src/omni_agent/skills/travel-planner/SKILL.md

# Fetch the raw SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/alleneee/skill-agent/main/src/omni_agent/skills/travel-planner/SKILL.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| travel-planner | Pass | Pass | Pass |
| self-improvement | Pass | Pass | Pass |
| memory-management | Pass | Pass | Pass |
| mcp-builder | Pass | Pass | Warn |
| webapp-testing | Warn | Pass | Pass |
| internal-comms | Pass | Pass | Pass |
| canvas-design | Pass | Pass | Pass |
| template-skill | Pass | Pass | Pass |
| slack-gif-creator | Pass | Pass | Pass |
| theme-factory | Pass | Pass | Pass |
| brand-guidelines | Pass | Pass | Pass |
| artifacts-builder | Fail | Pass | Pass |
| algorithmic-art | Pass | Pass | Warn |

Of the 39 sampled cells, 35 are Pass, 3 are Warn, and 1 is Fail: artifacts-builder carries a Gen Agent Trust Hub Fail, while mcp-builder (Snyk), webapp-testing (Gen Agent Trust Hub), and algorithmic-art (Snyk) carry Warns. The repository has no root license file (the README mentions MIT, but no LICENSE file exists at the root and GitHub reports no license).

## Limitations

- Snapshot data, verified 2026-12-05: 4,536 combined installs across 13 indexed listings; 27 GitHub stars; last pushed 2026-03-24. Counts drift over time.
- The repository has no root license file; the README mentions MIT, but no root LICENSE exists and GitHub reports no license, so licensing is unresolved. The vendored Anthropic skills keep their own LICENSE.txt files.
- The bundled `.claude-plugin/marketplace.json` and skills README are vendored copies of Anthropic's `anthropic-agent-skills` marketplace, and the manifest does not list travel-planner, self-improvement, memory-management, or template-skill.
- artifacts-builder carries a Gen Agent Trust Hub Fail, and mcp-builder, webapp-testing, and algorithmic-art carry Warns; vet these before production use.
- self-improvement and memory-management SKILL.md files are written in Chinese.
- template-skill is an unfilled placeholder ("Replace with description of the skill and when Claude should use it"), so it is a starter, not a working skill.

## Related

- [Openwork Skills - Agent Workspace Setup](/hermes/skills/catalog/openwork-skills-setup) - agent workspace skills.
- [Open Agent Hub - Multi-Assistant Skill Library Setup](/hermes/skills/catalog/open-agent-hub-setup) - a multi-assistant skill library.
- [Alethe Orchestrate - Multi-Agent Orchestration Skill Setup](/hermes/skills/catalog/alethe-orchestrate-skill-setup) - multi-agent orchestration.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Clone the repo and read each SKILL.md under `src/omni_agent/skills/<name>/` before relying on a skill; several are vendored Anthropic examples.
- Use the framework's `get_skill` tool to load a skill by name instead of pasting instructions manually.
- Start new skills from template-skill, but replace its placeholder description first.
- Skip template-skill and artifacts-builder in production until you have vetted the placeholder and the Gen Agent Trust Hub Fail.
- For Slack animations, rely on slack-gif-creator's validators so output stays under Slack's size limits.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
