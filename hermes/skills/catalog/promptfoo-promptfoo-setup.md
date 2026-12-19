---
title: "Promptfoo Skills - Setup Guide"
description: "promptfoo/promptfoo: 1.0K combined installs across 10 listings; test, evaluate and red-team LLM prompts, agents and RAGs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/promptfoo-promptfoo-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "llm eval", "red teaming", "testing", "prompt engineering"]
---

# Promptfoo Skills - Setup Guide

**Source:** [promptfoo/promptfoo](https://www.skills.sh/promptfoo/promptfoo) via skills.sh - 1.0K combined installs across 10 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 28,611 stars, MIT license, `main` branch, last pushed 2026-12-19; skills spread across `plugins/promptfoo/skills/`, `.agents/skills/`, `.claude/skills/` and `examples/openai-agents/skills/` in a 5,899-file monorepo.
**Category:** LLM evaluation / red teaming
**Quality Tier:** 🟠 Orange. 10 of 10 sampled skills, 3 scanners each: 24 Pass, 4 Warn, 2 Fail.

Promptfoo is a CLI and library for evaluating and red-teaming LLM-based applications, now part of OpenAI and MIT licensed. It tests prompts and agents, compares models side by side (OpenAI, Anthropic, Azure, Bedrock, Ollama and more) and runs red-teaming and vulnerability scans, all from declarative YAML configs with CI/CD integration.

The ten indexed skills wrap that product surface for agents: `promptfoo-evals` and `promptfoo-provider-setup` cover eval authoring and target wiring, `promptfoo-redteam-setup` and `promptfoo-redteam-run` build and execute adversarial scans, three enterprise skills drive the authenticated Promptfoo Enterprise MCP, and `redteam-plugin-development`, `search-params` and `discount-review` round out plugin authoring and in-repo examples.

## Installation

The repository README documents the product CLI (`npm install -g promptfoo`, then `promptfoo init --example getting-started` and `promptfoo eval`) and carries no `npx skills add` line. The skills.sh listing command is:

```bash
npx skills add promptfoo/promptfoo
```

Most LLM providers need an API key; set it as an environment variable (for example `export OPENAI_API_KEY=...`) before running evals. The product also installs via `brew install promptfoo` or `pip install promptfoo`, or runs uninstalled through `npx promptfoo@latest`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| promptfoo-evals | 463 | Write, run and QA eval suites: promptfooconfig.yaml, providers, tests, assertions, model-graded rubrics and CI gates. |
| promptfoo-provider-setup | 153 | Connect Promptfoo to a model, live HTTP API or local Python/JavaScript provider. |
| promptfoo-redteam-setup | 115 | Create a red team scan from an app, code or docs with plugins and probe generation. |
| promptfoo-redteam-run | 112 | Execute, inspect and rerun an existing redteam scan and export results. |
| redteam-plugin-development | 94 | Build redteam plugins and graders and modify attack templates. |
| search-params | 82 | Manage URL search params and hash state in the web viewer. |
| promptfoo-enterprise-target | 4 | Create, find and verify saved team targets in Promptfoo Enterprise or Cloud via MCP. |
| promptfoo-enterprise-setup | 4 | Connect Codex to a Promptfoo Enterprise deployment through its authenticated MCP server. |
| promptfoo-enterprise-scan-template | 4 | Design or refine reusable Enterprise or Cloud scan templates. |
| discount-review | 2 | Inspect the discount policy fixture with a repeatable checklist and helper script. |

No indexed listings fall below the threshold; all 10 appear above.

## Why This Matters for Hermes Agents

Agents are the hardest kind of LLM application to test: their behavior depends on tool calls, multi-step state and prompts that change every run. Promptfoo is one of the few tools that treats agents and RAGs as first-class eval targets, with model-graded rubrics, CI gates and a red-teaming mode that generates adversarial probes against an application.

For an agent builder, the provider-setup and evals skills turn "is my prompt still good after this change" into a repeatable assertion that can run in CI. The redteam skills go further, attacking trust boundaries and injecting the kind of probes that expose prompt-injection and jailbreak gaps before they reach production. The enterprise trio extends the same workflow to shared team targets through an MCP server.

The caveat is maturity: the three enterprise listings carry single-digit installs and two Snyk Fails, so they are early. The core eval and redteam skills are the high-value, high-install surface.

## Usage

| You say | What happens |
|---|---|
| "Set up an eval for my prompt" | Uses promptfoo-provider-setup to wire the target, then promptfoo-evals to author tests and assertions. |
| "Red team my customer-support agent" | Uses promptfoo-redteam-setup to select plugins and probes, then promptfoo-redteam-run to execute and export results. |
| "Compare GPT and Claude on my eval suite" | Uses promptfoo-evals with multiple providers to run side-by-side model comparisons. |
| "Write a custom redteam plugin" | Uses redteam-plugin-development for plugin and grader standards. |
| "Connect to our Promptfoo Enterprise team" | Uses promptfoo-enterprise-setup for MCP sign-in and target access. |
| "Add a CI gate so bad prompts block the build" | Uses promptfoo-evals to wire assertions into a CI/CD step. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/promptfoo/promptfoo/main/plugins/promptfoo/skills/promptfoo-evals/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/promptfoo/promptfoo/main/plugins/promptfoo/skills/promptfoo-redteam-setup/SKILL.md | head -12
```

Both return 200. After installing, confirm the CLI works with `promptfoo --version`, then run a sample eval with `promptfoo init --example getting-started` before wiring your own config.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| promptfoo-evals | Pass | Pass | Pass |
| promptfoo-provider-setup | Pass | Pass | Warn |
| promptfoo-redteam-setup | Pass | Pass | Warn |
| promptfoo-redteam-run | Pass | Pass | Fail |
| redteam-plugin-development | Pass | Pass | Pass |
| search-params | Pass | Pass | Pass |
| promptfoo-enterprise-target | Pass | Pass | Fail |
| promptfoo-enterprise-setup | Pass | Pass | Warn |
| promptfoo-enterprise-scan-template | Pass | Pass | Warn |
| discount-review | Pass | Pass | Pass |

The sample covers 10 of 10 indexed listings. All ten pass the Gen Agent Trust Hub and Socket; Snyk flags four listings with Warn (provider-setup, redteam-setup, enterprise-setup, enterprise-scan-template) and two with Fail (redteam-run, enterprise-target). The core eval and redteam skills are the most widely installed, so review the two Snyk Fails before running scans in production.

## Limitations

- Snapshot data, verified 2026-12-18: 1,033 combined installs across 10 indexed listings; 28,611 GitHub stars; MIT license; last pushed 2026-12-19. Counts drift over time.
- The install counts are concentrated: 463 for promptfoo-evals and 153 for provider-setup, with the three enterprise listings at 4 installs each.
- Snyk flags promptfoo-redteam-run and promptfoo-enterprise-target with Fail; re-check before production use.
- The enterprise skills target the Promptfoo Enterprise MCP server, which requires a paid deployment and authenticated sign-in, not just a local CLI.
- Eval and redteam runs can consume provider quota; the skills run real model calls, so set API keys deliberately and watch spend on large suites.

## Related

- [Claude Night Market - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/athola-claude-night-market-setup)
- [Claude Elixir Phoenix - Elixir/Phoenix Plugin Setup](/hermes/skills/catalog/claude-elixir-phoenix-setup)
- [Neon AI Development Toolkit - Rules Setup](/hermes/skills/catalog/neondatabase-ai-rules-setup)
- [UiPath Skills - RPA and Agent Automation Setup](/hermes/skills/catalog/uipath-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always wire the target with promptfoo-provider-setup before writing evals; a broken connection is the most common first-run failure.
- Use model-graded rubrics for subjective quality and deterministic assertions for facts, so CI gates stay stable.
- Run redteam scans against a staging target first; the probes are adversarial by design.
- Export redteam results and diff them between runs to catch regressions in attack success rate.
- Keep API keys in environment variables and never paste them into prompts or commands.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
