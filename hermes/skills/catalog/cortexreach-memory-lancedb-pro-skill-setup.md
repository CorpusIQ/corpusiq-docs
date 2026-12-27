---
title: "Memory LanceDB Pro Skill - OpenClaw Memory Plugin Setup"
description: "cortexreach/memory-lancedb-pro-skill: 0.3K combined installs across 1 listing; a Claude Code skill for the OpenClaw long-term memory plugin."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cortexreach-memory-lancedb-pro-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "memory", "openclaw", "lancedb"]
---

# Memory LanceDB Pro Skill - Setup Guide

**Source:** [cortexreach/memory-lancedb-pro-skill](https://www.skills.sh/cortexreach/memory-lancedb-pro-skill) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 228 stars, no LICENSE file, `main` branch, last pushed 2026-03-22, a single skill at the repo root (SKILL.md plus references/full-reference.md), 4 files.
**Category:** Agent memory (long-term memory plugin skill for OpenClaw and Claude Code)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 0 Warn, 2 Fail.

cortexreach/memory-lancedb-pro-skill is a single Claude Code skill that teaches an agent every feature of memory-lancedb-pro, a production-grade long-term memory plugin for OpenClaw AI agents. The skill covers installation, the 7-step optimal configuration workflow, Smart Extraction, hybrid retrieval, Weibull decay lifecycle, multi-scope isolation, self-improvement governance and all nine MCP tools. The underlying plugin is maintained separately at CortexReach/memory-lancedb-pro.

## Installation

The skills.sh listing command is:

```bash
npx skills add cortexreach/memory-lancedb-pro-skill
```

The README carries none; it is a knowledge skill, not a plugin, and is installed by cloning into the skills directory. For Claude Code:

```bash
git clone https://github.com/CortexReach/memory-lancedb-pro-skill.git ~/.claude/skills/memory-lancedb-pro
```

For OpenClaw, clone into `~/.openclaw/workspace/skills/memory-lancedb-pro-skill` instead. The underlying plugin installs separately with `openclaw plugins install memory-lancedb-pro@beta`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| memory-lancedb-pro | 270 | Guide agents through installing and configuring the OpenClaw memory plugin, from Smart Extraction to hybrid retrieval and self-improvement governance. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Long-term agent memory is easy to bolt on and hard to configure well. This skill encodes the whole configuration surface of memory-lancedb-pro, so an agent can guide a user through a 7-step optimal setup, choose among four deployment plans, and avoid the common pitfalls (workspace plugin enablement, the autoRecall default, jiti cache, scope isolation) without reading the source.

The hybrid retrieval and Weibull decay details matter for builders who care about recall quality: the skill documents the fusion formula, reranking, decay tiers and multi-scope isolation, which are the difference between memory that is useful and memory that is noise. The self-improvement governance piece also closes the loop, turning lessons into reusable skill entries.

For agents that run without a budget, the skill includes a fully local deployment plan on Ollama with no API cost.

## Usage

| You say | What happens |
|---|---|
| "Help me enable the best memory config" | Runs the 7-step workflow and presents four deployment plans with provider links. |
| "Set up fully local memory" | Walks through Plan D on Ollama with zero API cost. |
| "Explain memory_recall" | Documents all nine MCP memory tools and when to use each. |
| "Isolate memory per agent" | Configures multi-scope isolation with global, agent, project and user scopes. |
| "Why does my memory decay" | Explains the Weibull decay lifecycle and its three tiers. |
| "Log a lesson I just learned" | Uses self-improvement governance to record an entry in LEARNINGS.md. |

## Verification

Confirm the skill file and its reference exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/cortexreach/memory-lancedb-pro-skill/main/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/cortexreach/memory-lancedb-pro-skill/main/references/full-reference.md | head -8
```

After installing, confirm the SKILL.md loads with its trigger phrases and that the references/full-reference.md file is present.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| memory-lancedb-pro | Fail | Pass | Fail |

The single sampled listing carries 1 Pass and 2 Fail across the three scanners: Gen Agent Trust Hub and Snyk flag it while Socket passes. There is only one listing to sample, so treat this skill as community code and re-check its skills.sh security page before production use.

## Limitations

- Snapshot data, verified 2026-12-27: 270 combined installs across 1 indexed listing; 228 GitHub stars; no LICENSE file; last pushed 2026-03-22. Counts drift over time.
- The README and skill text state MIT, but the repo carries no LICENSE file, so the license is declared rather than filed.
- This is a knowledge skill, not the plugin itself; it depends on the separate CortexReach/memory-lancedb-pro plugin being installed.
- A single listing with a single sampled verdict: Gen Agent Trust Hub and Snyk flag it, so review before production use.

## Related

- [Memory LanceDB Pro Skill - OpenClaw Memory Setup](/hermes/skills/catalog/win4r-memory-lancedb-pro-skill-setup)
- [ai-memory - Cross-Agent Long-Term Memory Setup](/hermes/skills/catalog/akitaonrails-ai-memory-setup)
- [Episodic Memory - Semantic Search for Coding Agents](/hermes/skills/catalog/episodic-memory-setup)
- [Elite Long-Term Memory - WAL Protocol Agent Memory](/hermes/skills/catalog/elite-longterm-memory-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the underlying plugin first (openclaw plugins install memory-lancedb-pro@beta), then add this skill.
- Say "help me enable the best config" to get the 7-step workflow instead of reading raw config.
- Use the local Plan D with Ollama for zero API cost while testing.
- Keep references/full-reference.md; it holds the DB schema and scoring internals loaded on demand.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
