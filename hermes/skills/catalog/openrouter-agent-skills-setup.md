---
title: "OpenRouter Agent Skills - Agent Builder"
description: "openrouterarchived/agent-skills: 4.7K combined installs. Bootstrap AI agents on OpenRouter with create-agent skill, TypeScript SDK, and agent builder."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/openrouter-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-30"
tags: ["hermes skill", "agent skill", "skill setup", "openrouter", "ai agents", "typescript"]
---

# OpenRouter Agent Skills - Setup Guide

**Source:** [openrouterarchived/agent-skills](https://www.skills.sh/openrouterarchived/agent-skills) via skills.sh - 4.7K combined installs across 3 indexed listings; first seen 2026-11-30 (Nov 30 morning sweep)

**GitHub:** [openrouterarchived/agent-skills](https://github.com/openrouterarchived/agent-skills) - 28 stars, no license, branch main, last pushed 2026-01-31; the repository is archived (read-only). Skills live under skills/create-agent/ and skills/typescript-sdk/, each holding a SKILL.md and a metadata.json.

**Category:** AI Agents - build agents on the OpenRouter API (create-agent, TypeScript SDK, agent builder)

**Quality Tier:** 🟡 Yellow - two sampled listings carry Warn verdicts on Gen Agent Trust Hub and Snyk, and the third has no parsed verdicts.

openrouterarchived/agent-skills is an archived, read-only suite of three skills for building AI agents on the OpenRouter API. The repository is archived and was last pushed 2026-01-31, so the project has moved or is no longer maintained here, and the skills ship as-is through the skills.sh listing. Together the three indexed listings record 4,714 combined installs.

create-agent is the flagship listing: it bootstraps a modular AI agent with the OpenRouter SDK, extensible hooks, and an optional Ink TUI. openrouter-typescript-sdk is the TypeScript SDK for the OpenRouter API, and openrouter-agent-builder is an agent builder for the same API. The draw for builders is a ready reference for the OpenRouter client surface, from bootstrapping a new agent to driving the API from TypeScript.

## Installation

The source README was not fetched for this snapshot, so no install commands were recorded from it. The repository is archived, so there is no actively maintained CLI path to rely on. Review the skills.sh listing (https://skills.sh/openrouterarchived/agent-skills) or clone the repository at github.com/openrouterarchived/agent-skills and read each SKILL.md before wiring it into an agent.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| create-agent | 2,680 | Bootstrap a modular AI agent with OpenRouter SDK, extensible hooks, and optional Ink TUI |
| openrouter-typescript-sdk | 2,033 | TypeScript SDK for the OpenRouter API |
| openrouter-agent-builder | 1 | Agent builder for the OpenRouter API |

Every indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Agents built on the OpenRouter API tend to re-implement the same plumbing by hand: a model client, message handling, hook points for tool calls, and a TUI shell. create-agent encodes that scaffold as a skill, so a builder can bootstrap a modular agent with extensible hooks instead of starting from an empty file. The optional Ink TUI is worth noting because it gives the agent a terminal interface out of the box, which is useful for quick demos and local iteration. openrouter-typescript-sdk points an agent at the typed client surface for OpenRouter, reducing the guesswork in request and response shapes. openrouter-agent-builder covers the assembly side, but at a single install it is effectively unproven in distribution terms. Because the repository is archived, these skills are best treated as reference material to copy and adapt into a maintained codebase rather than a dependency to pin. For a builder audience, the takeaway is a worked example of structuring an OpenRouter agent project, not an ongoing upstream to track.

## Usage

| You say | What happens |
|---|---|
| Bootstrap a new AI agent on OpenRouter | create-agent scaffolds a modular agent with the OpenRouter SDK, extensible hooks, and an optional Ink TUI |
| Add a hook to my agent | create-agent applies the extensible hooks pattern for plugging tool calls into the agent |
| Give my agent a terminal UI | create-agent adds the optional Ink TUI shell |
| Call OpenRouter from TypeScript | openrouter-typescript-sdk applies the typed SDK surface for OpenRouter requests |
| Build an agent on the OpenRouter API | openrouter-agent-builder assembles an agent against the OpenRouter API |

## Verification

The skills live under skills/<name>/SKILL.md on branch main. Fetch one directly to review its frontmatter and instructions before using it:

```bash
curl -sL https://raw.githubusercontent.com/openrouterarchived/agent-skills/main/skills/create-agent/SKILL.md
curl -sL https://raw.githubusercontent.com/openrouterarchived/agent-skills/main/skills/typescript-sdk/SKILL.md
```

The fetched tree contains only create-agent and typescript-sdk, each with a SKILL.md and a metadata.json; openrouter-agent-builder has no files in the tree.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| create-agent | Warn | Pass | Warn |
| openrouter-typescript-sdk | Warn | Pass | Pass |
| openrouter-agent-builder | not parsed | not parsed | not parsed |

create-agent carries two Warn verdicts (Gen Agent Trust Hub and Snyk), openrouter-typescript-sdk carries one Warn (Gen Agent Trust Hub), and openrouter-agent-builder has no parsed security verdicts from any scanner, so its posture is unknown. No listing carries a Fail.

## Limitations

- Snapshot data, verified 2026-11-30: 4,714 combined installs across 3 indexed listings; 28 GitHub stars; no license; last pushed 2026-01-31. Counts drift over time.
- The repository is archived (read-only): the project has moved or is no longer maintained here, so no fixes, releases or security updates should be expected.
- The source README was not fetched for this snapshot, so install commands and any plugin or CLI forms could not be recorded.
- openrouter-agent-builder has no parsed security verdicts on any scanner and no files in the fetched tree, so little is known about it beyond its name.
- Install counts are front-loaded: create-agent (2,680) and openrouter-typescript-sdk (2,033) account for nearly all of the 4,714 total, while openrouter-agent-builder sits at a single install.
- The indexed openrouter-typescript-sdk listing maps to the skills/typescript-sdk/ directory in the tree.

## Related

- [Agent Toolkit - 44 Skills for Coding Agents Setup](/hermes/skills/catalog/agent-toolkit-setup)
- [Agent Context - Shared Skills for Repository Work](/hermes/skills/catalog/agent-context-setup)
- [Vercel Workflow SDK Skills - Durable Workflows Setup](/hermes/skills/catalog/vercel-workflow-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Treat this suite as reference material to adapt, not a dependency to pin: the repository is archived and read-only, so copy the parts you need into a maintained codebase.
- Read skills/create-agent/SKILL.md before adopting it; it is the only skill in the suite with a captured description and the highest-install listing.
- Point TypeScript agents at openrouter-typescript-sdk for the typed OpenRouter client surface, but confirm the SDK version against OpenRouter's current API since the repository was last pushed 2026-01-31.
- The optional Ink TUI in create-agent is a fast way to give a local agent a terminal interface for demos and iteration.
- Re-check the skills.sh security pages before production use; openrouter-agent-builder has no parsed verdicts, so review its source manually if you use it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
