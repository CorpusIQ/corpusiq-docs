---
title: "ShinkaEvolve Skills - Program Evolution Setup"
description: "sakanaai/shinkaevolve: 1.2K combined installs across 4 listings; four skills that drive LLM-powered program evolution with the ShinkaEvolve framework."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sakanaai-shinkaevolve-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "program evolution", "evolutionary algorithms", "code optimization"]
---

# ShinkaEvolve Skills - Setup Guide

**Source:** [sakanaai/shinkaevolve](https://www.skills.sh/sakanaai/shinkaevolve) via skills.sh - 1.2K combined installs across 4 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 1,625 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-15, four skills at `skills/shinka-*/SKILL.md` (475 files).
**Category:** Program evolution / evolutionary optimization
**Quality Tier:** 🟢 Green. 4 of 4 sampled skills, 3 scanners each: 12 Pass, 0 Warn, 0 Fail.

ShinkaEvolve combines large language models with evolutionary algorithms to drive scientific code discovery, evolving a population of programs over generations with an ensemble of LLMs acting as mutation operators. It is inspired by the AI Scientist, AlphaEvolve and the Darwin Goedel Machine, and was accepted at ICLR 2026 and used by the team that won the ICFP 2025 Programming Contest.

The repository ships four agent skills that wrap the `shinka` framework for coding agents: shinka-setup scaffolds new tasks, shinka-convert turns an existing repo into a task, shinka-run launches async evolution, and shinka-inspect loads top performers back into agent context. All four skills carry clean security verdicts.

## Installation

Install the framework into a virtual environment, then install the bundled skills:

```bash
uv pip install shinka-evolve
```

Or with pip:

```bash
pip install shinka-evolve
```

Then install all four skills with the skills CLI (Python 3.10 or newer):

```bash
npx skills add SakanaAI/ShinkaEvolve --skill '*' -g -y
```

Verify the setup with `shinka_run --help` and `shinka_models`, then summarize the skill paths and ready models before running an evolution.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| shinka-setup | 297 | Create ShinkaEvolve task scaffolds and baseline programs from a target directory and description. |
| shinka-run | 294 | Launch async evolution runs with the shinka_run CLI from a task directory. |
| shinka-inspect | 290 | Load top-performing programs into agent context for iteration planning. |
| shinka-convert | 288 | Convert an existing codebase into a ShinkaEvolve task directory. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Program optimization is a natural fit for an agent that can both write code and run a verifier, and ShinkaEvolve turns that into a repeatable loop. It maintains a population of candidate programs, uses LLMs to propose diffs, evaluates them in parallel locally or on a Slurm cluster, and keeps an archive of successful solutions so knowledge transfers between evolutionary islands.

The four skills map cleanly onto an agent workflow: set up a task, convert an existing repo, run the evolution, then inspect the best results. Because the framework needs an evaluate.py scoring harness and an initial solution, the setup and convert skills handle the scaffolding that would otherwise be the most error-prone part of an agent build.

For builders, the framework is deliberately sample-efficient and verifier-driven, which suits scientific and algorithmic tasks where a metric exists and correctness matters more than surface polish. It also supports Headless CLI-backed mutation models for subscription-backed agent usage and local OpenAI-compatible embedding servers, so it can run against a range of providers.

## Usage

| You say | What happens |
|---|---|
| "Set up a ShinkaEvolve task for this code" | Generates evaluate.py and initial.<ext> from the target directory and a task description. |
| "Convert this repo into a ShinkaEvolve task" | Snapshots the relevant code, adds evolve blocks, and generates the runner and config files. |
| "Run 20 generations of evolution on examples/circle_packing" | Launches an async run with the given results directory and generation count. |
| "Show me the best programs from the last run" | Loads top performers into context as a compact Markdown bundle for planning. |
| "Inspect the shinka_run interface" | Prints the CLI help with task-dir, results_dir and keyword override flags. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/SakanaAI/ShinkaEvolve/main/skills/shinka-setup/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/SakanaAI/ShinkaEvolve/main/skills/shinka-run/SKILL.md | head -12
```

After installing, run `shinka_run --help` and `shinka_models` to confirm the CLI is on the PATH and the provider models are discoverable before starting an evolution.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| shinka-setup | Pass | Pass | Pass |
| shinka-run | Pass | Pass | Pass |
| shinka-inspect | Pass | Pass | Pass |
| shinka-convert | Pass | Pass | Pass |

The sample covers 4 of 4 indexed listings, and all four pass the Gen Agent Trust Hub, Socket and Snyk. The framework runs generated code as part of evolution, so treat candidate programs as untrusted and review them before running them outside a controlled environment.

## Limitations

- Snapshot data, verified 2026-12-19: 1,169 combined installs across 4 indexed listings; 1,625 GitHub stars; Apache-2.0 license; last pushed 2026-12-15. Counts drift over time.
- Evolution needs an evaluate.py harness and an initial solution; the skills scaffold these but do not remove the need to define a correct scoring function.
- Running evolutions spends LLM and evaluation budget, and candidate programs execute locally or on a cluster, so isolate untrusted generated code.
- The default model list leans on hosted providers; local models and embeddings require extra configuration.
- The four skills are the agent surface only; the full framework has a much larger Python surface beyond the skills.

## Related

- [Open SDD Skills - Spec-Driven Development Setup](/hermes/skills/catalog/open-skilled-sdd-setup)
- [AAHL Skills - Smart Home & TTS Setup](/hermes/skills/catalog/aahl-skills-setup)
- [Ads Skills - Meta, Google and Multi-Platform Ad Ops Setup](/hermes/skills/catalog/adkit-ads-skills-setup)
- [AG-UI Skills - Agent-User Interaction Protocol Setup](/hermes/skills/catalog/ag-ui-protocol-ag-ui-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use shinka-convert for an existing repo and shinka-setup for a brand-new task; they produce different scaffolding.
- Pin a small generation count and one evaluation job for a first smoke run before scaling up.
- Keep the evolve blocks (EVOLVE-BLOCK-START and EVOLVE-BLOCK-END) tight so mutations stay focused on the intended region.
- Prefer shinka-inspect after a run to plan the next iteration instead of re-reading raw result files.
- Never print API keys when reporting setup; read the provider env keys by name only.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
