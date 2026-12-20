---
title: "Balloob LLM Skills - Home Assistant and Ollama Setup"
description: "balloob/llm-skills: 0.4K combined installs across 2 listings; Home Assistant and Ollama integration skills for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/balloob-llm-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "home assistant", "ollama", "local llm"]
---

# Balloob LLM Skills - Setup Guide

**Source:** [balloob/llm-skills](https://www.skills.sh/balloob/llm-skills) via skills.sh - 0.4K combined installs across 2 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 4 stars, no LICENSE file, `main` branch, last pushed 2026-01-28, skills at repo root `home-assistant/SKILL.md` and `ollama/SKILL.md` with per-skill references (8 files).
**Category:** Home automation / local LLM integration
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

This is a small collection of custom skills by Home Assistant founder Paulus Schoutsen (balloob), grouped under a `smart-home-services` collection. The two skills help integrate Home Assistant for home automation control or data ingestion, and Ollama for local AI inference, in Python or Node.js projects.

Each skill collects and validates connection credentials (Home Assistant URL and Long-Lived Access Token; the Ollama connection), then provides API reference documentation for both languages and guides the integration.

## Installation

The repo's README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add balloob/llm-skills
```

The README's own install flow is the Claude Code plugin route: run `/plugin`, select "Add marketplace", and enter `balloob/llm-skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| home-assistant | 277 | Connect to Home Assistant: collect and validate credentials, provide Python and Node.js API references, integrate automation or data ingestion. |
| ollama | 78 | Connect to Ollama for local inference: install, model management, and API usage for text, chat, embeddings and streaming. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Both skills solve the same underlying problem: they turn a credentials-and-endpoints setup into a guided, validated flow. The Home Assistant skill collects the URL and Long-Lived Access Token, the Ollama skill walks install and connection, and both ship per-language API references so an agent integrates against the real SDK surface rather than hallucinated endpoints.

The pairing is well chosen: Home Assistant for state and control, Ollama for local inference, together covering the core of a self-hosted smart-home-plus-LLM stack. As a minimal, well-scoped collection it is also a good template for what a focused skill should look like.

## Usage

| You say | What happens |
|---|---|
| "Connect to my Home Assistant" | home-assistant collects and validates the URL and Long-Lived Access Token. |
| "Pull sensor data into this Python script" | home-assistant guides the Python API integration. |
| "Add local chat to this Node app" | ollama walks the Ollama install, connection and chat API. |
| "Generate embeddings locally" | ollama covers the embeddings API in Python or Node.js. |
| "Stream responses from a local model" | ollama guides streaming response handling. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/balloob/llm-skills/main/home-assistant/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/balloob/llm-skills/main/ollama/SKILL.md | head -12
```

After installing, confirm the two skills appear at the repo root (they sit outside a `skills/` directory) and validate credentials before the first call.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| home-assistant | Pass | Pass | Warn |
| ollama | Pass | Pass | Pass |

Across the 2 sampled skills the scanners returned 5 Pass, 1 Warn and 0 Fail verdicts. home-assistant is Warn on Snyk; ollama is Pass across all three scanners.

## Limitations

- Snapshot data, verified 2026-12-20: 355 combined installs across 2 indexed listings; 4 GitHub stars; no LICENSE file; last pushed 2026-01-28. Counts drift over time.
- The repo has no LICENSE file, so reuse terms are unclear; treat it as source you can read but not freely redistribute.
- The README frames the install for Claude Code via the `/plugin` marketplace flow; other agents install with the skills.sh command above.
- The skills sit at the repo root rather than a `skills/` directory, which some installers may not auto-discover.
- A Long-Lived Access Token grants persistent Home Assistant access; store it outside committed code.

## Related

- [Home Assistant Skills - Automation Setup Guide](/hermes/skills/catalog/home-assistant-skills-setup)
- [Home Assistant Add-ons Skills - Setup Guide](/hermes/skills/catalog/bradsjm-hassio-addons-setup)
- [AAHL Skills - Smart Home & TTS Setup](/hermes/skills/catalog/aahl-skills-setup)
- [AG-UI Skills - Agent-User Interaction Protocol Setup](/hermes/skills/catalog/ag-ui-protocol-ag-ui-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use a scoped Home Assistant Long-Lived Access Token and keep it out of version control.
- Read the per-language references (node_api.md, python_api.md) before writing integration code.
- For Ollama, confirm the model is pulled before relying on generation or embedding calls.
- Treat the collection as a small prototype scaffold: two skills, minimal moving parts, easy to audit.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
