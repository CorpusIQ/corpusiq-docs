---
title: "MassGen - Multi-Agent Scaling System Setup"
description: "massgen/massgen: 1.9K combined installs across 19 listings; skills for a multi-agent scaling system orchestrating frontier models on complex tasks."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/massgen-massgen-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "multi-agent", "agent orchestration", "media generation"]
---

# MassGen - Setup Guide

**Source:** [massgen/massgen](https://www.skills.sh/massgen/massgen) via skills.sh - 1.9K combined installs across 19 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 1,169 stars, NOASSERTION license (README badge states Apache 2.0), `main` branch, last pushed 2026-06-12, skills under `massgen/skills/<skill>/SKILL.md`, 2,681 files.
**Category:** Multi-agent orchestration and scaling framework
**Quality Tier:** 🟠 Orange. 19 of 19 sampled skills, 3 scanners each: 52 Pass, 4 Warn, 1 Fail.

MassGen (massgen/massgen) is an open-source multi-agent scaling system that runs in the terminal. It autonomously orchestrates frontier models and agents to collaborate, reason, and produce results through redundancy and iterative refinement, where every agent works the full problem and the strongest collectively validated answer wins. The skill suite teaches an agent to drive MassGen and to build on it.

The 19 indexed listings split into workflow skills for running and improving MassGen itself (massgen, massgen-config-creator, massgen-log-analyzer, massgen-develops-massgen, massgen-release-documenter, release-prep, evolving-skill-creator, skill-organizer) and capability skills for code search, code understanding, and media generation (serena, file-search, semtools, textual-ui-developer, backend-integrator, model-registry-maintainer, pr-checks, video-generation, image-generation, audio-generation, multimedia-backend-integrator). Skills live under massgen/skills/.

## Installation

The README points the skills install at the skills repo, and the MassGen runtime installs separately via pip:

```bash
npx skills add massgen/skills --all
pip install massgen
```

The `npx skills add` source is `massgen/skills` in the README, while the skills.sh listing lives under `massgen/massgen`; both resolve to the same skill files. The skills are instruction layers, so they need the MassGen runtime (`pip install massgen`) behind them to actually run the multi-agent system.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| serena | 218 | Symbol-level code understanding and navigation via Language Server Protocol (LSP), for finding symbols and tracking references. |
| file-search | 137 | Search codebases for text patterns with ripgrep and syntax-aware code with ast-grep. |
| textual-ui-developer | 103 | Develop and debug the MassGen Textual TUI with deterministic replay and snapshot regression tests. |
| evolving-skill-creator | 97 | Create evolving skills, detailed workflow plans that capture tasks, tools and execution learnings. |
| massgen-release-documenter | 95 | Follow MassGen's release documentation workflow for changelogs, case studies and docs. |
| release-prep | 94 | Prepare release documentation including CHANGELOG entry, announcement text and validation. |
| massgen-config-creator | 93 | Create structured YAML configs for MassGen examples, case studies and testing. |
| semtools | 93 | Semantic, embedding-based similarity search for code and text with optional document parsing. |
| model-registry-maintainer | 92 | Add models and keep the capabilities registry and pricing manager current with provider releases. |
| video-generation | 91 | Generate video from text or images across Grok, Google Veo and OpenAI Sora backends. |
| pr-checks | 91 | Run comprehensive PR checks including CodeRabbit review, description quality, hooks and tests. |
| massgen-log-analyzer | 90 | Run experiments and analyze logs with automation mode, logfire tracing and SQL queries. |
| massgen-develops-massgen | 90 | Run MassGen experiments programmatically, or analyze terminal UI/UX with visual tools. |
| skill-organizer | 88 | Analyze, reorganize and catalog installed skills, merging overlaps into a SKILL_REGISTRY.md. |
| backend-integrator | 86 | Integrate a new LLM backend into MassGen across the files that need touching. |
| image-generation | 78 | Create and edit images, choosing among OpenAI, Gemini/Imagen, Grok and OpenRouter backends. |
| audio-generation | 78 | Text-to-speech, music, sound effects and audio understanding via ElevenLabs and OpenAI. |
| massgen | 78 | Invoke the MassGen multi-agent system for tasks where parallel iteration beats working alone. |

The remaining 1 indexed listing is multimedia-backend-integrator (77 installs).

## Why This Matters for Hermes Agents

MassGen is a working implementation of multi-agent scaling, so its skills are a transferable playbook for builders who want consensus and refinement instead of a single model call. The massgen skill itself is the entry point, and the supporting skills show how to configure, observe and improve the system.

The developer-facing skills are unusually concrete: backend-integrator lists the files to touch when adding a provider, and model-registry-maintainer encodes the registry-and-pricing discipline. That level of detail is what makes an agent able to extend the system rather than just run it.

The search and understanding skills (serena, file-search, semtools) are useful on their own even outside MassGen, since they give an agent LSP-level symbol navigation and semantic search over a codebase.

For anyone shipping media products, the image, video and audio skills document the backend choices (OpenAI, Gemini/Imagen, Grok, Veo, Sora, ElevenLabs) and when to pick each one.

## Usage

| You say | What happens |
|---|---|
| "Spin up several agents to plan and critique this spec" | Loads massgen to orchestrate parallel agents toward a consensus answer. |
| "Search the codebase for where this symbol is defined" | Loads serena for LSP-based symbol lookup and reference tracking. |
| "Add a new model provider to MassGen" | Loads backend-integrator to walk the integration points across the codebase. |
| "Generate a short video from this prompt" | Loads video-generation and routes through Grok, Veo or Sora. |
| "Review this PR and fix the review feedback" | Loads pr-checks to run CodeRabbit review, hooks, tests and validation. |
| "Why did that MassGen run behave this way" | Loads massgen-log-analyzer to trace the run with logfire and SQL. |
| "Clean up my installed skills into a registry" | Loads skill-organizer to merge overlaps and emit SKILL_REGISTRY.md. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/massgen/massgen/main/massgen/skills/serena/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/massgen/massgen/main/massgen/skills/massgen/SKILL.md | head -12
```

After installing, confirm the runtime is present with `pip show massgen`, then read a skill's frontmatter `description` to confirm its trigger wording before relying on it.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| serena | Fail | Pass | Warn |
| file-search | Pass | Pass | Pass |
| textual-ui-developer | Pass | Pass | Pass |
| evolving-skill-creator | Pass | Pass | Pass |
| massgen-release-documenter | Pass | Pass | Pass |
| release-prep | Pass | Pass | Pass |
| massgen-config-creator | Pass | Pass | Pass |
| semtools | Pass | Pass | Pass |
| model-registry-maintainer | Pass | Pass | Warn |
| video-generation | Pass | Pass | Pass |
| pr-checks | Pass | Pass | Warn |
| massgen-log-analyzer | Pass | Pass | Pass |
| massgen-develops-massgen | Pass | Pass | Pass |
| skill-organizer | Pass | Pass | Pass |
| backend-integrator | Pass | Pass | Pass |
| image-generation | Pass | Pass | Pass |
| audio-generation | Pass | Pass | Pass |
| massgen | Pass | Warn | Pass |
| multimedia-backend-integrator | Pass | Pass | Pass |

The sample covers all 19 indexed listings. The only Gen Agent Trust Hub Fail is serena, and the flags otherwise are Snyk- or Socket-only, with 1 Fail (serena) and 4 Warn. These are prompt-and-reference skills over a local Python runtime, so the risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 1,869 combined installs across 19 indexed listings; 1,169 GitHub stars; NOASSERTION (README badge states Apache 2.0); last pushed 2026-06-12. Counts drift over time.
- GitHub reports NOASSERTION for the repository while the README badge states Apache 2.0; confirm the LICENSE file before redistributing.
- The skills are instruction layers over the MassGen runtime, so they do nothing useful without `pip install massgen` behind them.
- The media skills route to paid frontier-model backends (OpenAI, Grok, Veo, Sora, ElevenLabs), so they consume API credits.
- The README install source (`massgen/skills`) differs from the skills.sh listing (`massgen/massgen`); treat the listing URL as canonical for skills.sh.

## Related

- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Atlas Cloud Skills - Image, Video and LLM Generation](/hermes/skills/catalog/atlascloudai-atlas-cloud-skills-setup)
- [GPT Researcher - Autonomous Deep Research Agent Setup](/hermes/skills/catalog/gpt-researcher-setup)
- [Higgsfield Skills - AI Video & Image Generation](/hermes/skills/catalog/higgsfield-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills you need rather than the whole suite with `--all`, since each is a separate context cost.
- Use massgen-develops-massgen and massgen-log-analyzer when you want to tune the orchestration, not just run it.
- Keep the model registry current with model-registry-maintainer after provider releases.
- Prefer serena for symbol-level navigation and file-search for raw text, then reach for semtools only when you need meaning-based matching.
- Read each SKILL.md frontmatter `description` before relying on its trigger, since the wording is what loads the skill.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
