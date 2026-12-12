---
title: "New API Skills - AI Gateway Management Setup"
description: "Setup guide for quantumnous/skills: 1.3K combined installs across 2 listings; manage New API models, groups, tokens, balance and plugins."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/quantumnous-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "ai gateway", "api keys", "plugin development"]
---

# New API Skills - Setup Guide

**Source:** [quantumnous/skills](https://www.skills.sh/quantumnous/skills) via skills.sh - 1.3K combined installs across 2 indexed listings; first seen Dec 12, 2026 (Dec 12, 2026 morning sweep)

**GitHub:** 105 stars, MIT license, `main` branch, last pushed 2026-11-13. Two skills, each a SKILL.md plus a docs directory: skills/newapi (also a scripts directory of Node.js helpers) and skills/newapi-plugin-dev, with a .claude-plugin/marketplace.json at the root. skills.sh lists the publisher as quantumnous, while the README installs from github.com/QuantumNous/skills.

**Category:** AI gateway administration and plugin development

**Quality Tier:** 🟠 Orange - both skills carry a Gen Agent Trust Hub Fail; Snyk warns on both and Socket warns on newapi.

quantumnous/skills ships two agent skills for New API (new-api), the open-source AI gateway platform. The main skill, newapi, manages models, groups, tokens and balance on a New API instance and copies or applies API keys without exposing secrets. newapi-plugin-dev guides an agent through writing, testing and publishing a New API plugin on the newapi.ai community marketplace.

Both indexed listings were sampled for security verdicts, and each carries a Gen Agent Trust Hub Fail cell, which places this suite in the Orange tier. The repository is MIT licensed.

## Installation

Install the main skill:

```sh
npx skills add https://github.com/QuantumNous/skills --skill newapi
```

Then configure the three required variables, exported as environment variables (for example in your shell profile):

```sh
export NEWAPI_BASE_URL=https://your-newapi-instance.com
export NEWAPI_ACCESS_TOKEN=your-access-token
export NEWAPI_USER_ID=1
```

The skill auto-detects one of Bun (preferred), Node.js 18 or later, or Deno. For plugin work, install the companion skill:

```sh
npx skills add https://github.com/QuantumNous/skills --skill newapi-plugin-dev
```

newapi-plugin-dev needs no configuration; testing uses a new-api release binary or the calciumion/new-api Docker image.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| newapi | 1,238 | Manage New API resources: list models and groups, check balance, create tokens, switch a token's group, and copy or apply keys to config files without exposing secrets. |
| newapi-plugin-dev | 14 | Develop, test and publish New API plugins: write plugin.js, README.md and CHANGELOG.md, lint them, and publish on the newapi.ai marketplace. |

No indexed listings fall below the threshold.

## Why This Matters for Hermes Agents

AI gateways are where an organization's model access, keys and spend actually live, and managing them by hand is error-prone. newapi turns those chores into slash commands: list models and groups, check balance, create tokens, switch a token's group, and copy or apply a key to a config file without ever printing it. The secure key handling is the part that matters most for agents, which otherwise tend to leak secrets into shells and logs.

The plugin skill extends the same gateway. An agent that writes a New API plugin gets a guided path through plugin.js, its README.md and CHANGELOG.md, the new-api plugin lint step, and publishing to the newapi.ai marketplace. For a Hermes agent asked to stand up or operate a self-hosted model gateway, or to extend one with a new async task API, these two skills cover both the day-to-day operations and the extension path.

## Usage

| You say | What happens |
|---|---|
| "List the models on my New API instance" | The newapi skill runs /newapi models to list available models. |
| "What is my account balance?" | /newapi balance shows the account balance. |
| "Create a new API token for the dev group" | /newapi create-token <name> --group=dev creates the token. |
| "Put my API key into .env without showing it" | /newapi apply-token <token_id> .env writes the real key into the file securely. |
| "Build a plugin for a video generation API" | newapi-plugin-dev writes plugin.js, README.md and CHANGELOG.md and validates them with new-api plugin lint. |
| "Run this command with my token but do not print it" | /newapi exec-token <token_id> <command> runs the command with the key substituted securely. |

## Verification

Confirm the skills landed in the agent skills directory after install, and probe a SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/QuantumNous/skills/main/skills/newapi/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 12, 2026) - re-check the security pages on skills.sh before production use:

Both indexed skills were sampled, and each carries a Gen Agent Trust Hub Fail; Snyk warns on both, and Socket warns on newapi.

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| newapi | Fail | Warn | Warn |
| newapi-plugin-dev | Fail | Pass | Warn |

The sample covers 2 of the 2 indexed listings.

## Limitations

- Snapshot data, verified Dec 12, 2026: 1,252 combined installs across 2 indexed listings; 105 GitHub stars; MIT; last pushed 2026-11-13. Counts drift over time.
- Both skills carry a Gen Agent Trust Hub Fail in the skills.sh sample, so review the security pages before trusting them with production gateway credentials.
- newapi requires one of Bun, Node.js 18 or later, or Deno, plus the three NEWAPI_* environment variables before its commands work.
- newapi-plugin-dev has far fewer installs (14) than newapi (1,238); it is the niche extension path rather than the primary workflow.
- skills.sh lists the publisher as quantumnous, while the repository README installs from github.com/QuantumNous/skills; the two locations serve identical SKILL.md content.

## Related

- [OpenRouter Agent Skills - Agent Builder](/hermes/skills/catalog/openrouter-agent-skills-setup)
- [Venice AI Skills - API Integration Setup](/hermes/skills/catalog/veniceai-skills-setup)
- [vLLM Skills - Deployment and Benchmarking Setup](/hermes/skills/catalog/vllm-project-vllm-skills-setup)
- [oRPC Skills - Typesafe API Setup](/hermes/skills/catalog/middleapi-orpc-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Export the three NEWAPI_* variables in your shell profile so every invocation has them without a project .env file.
- Prefer Bun if it is available; the skill auto-detects Bun, Node.js 18 or later, or Deno.
- Use apply-token and exec-token for keys instead of pasting tokens into commands, so secrets never reach the transcript or shell history.
- Install newapi-plugin-dev only when you are writing or fixing a plugin; it needs a new-api release binary or Docker image for testing.
- Re-check the skills.sh security pages before production use; both skills carry Gen Agent Trust Hub Fail cells in the sample.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
