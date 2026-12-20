---
title: "Loom Skills - AMD Loom Model Porting Suite Setup"
description: "loom-fun/loom-skills: 1.2K combined installs across 13 listings; build, optimize, run and share LLM programs on AMD Strix Halo GPUs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/loom-fun-loom-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "llm", "amd", "gpu", "inference"]
---

# Loom Skills - Setup Guide

**Source:** [loom-fun/loom-skills](https://www.skills.sh/loom-fun/loom-skills) via skills.sh - 1.2K combined installs across 13 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 82 stars, MIT license, `main` branch, last pushed 2026-12-16, nine shared skills at `skills/<name>/SKILL.md` plus an installer and marketplace files (1,881 files).
**Category:** LLM inference / model porting on AMD GPUs
**Quality Tier:** 🟠 Orange. 13 of 13 sampled skills, 3 scanners each: 24 Pass, 8 Warn, 7 Fail.

Loom Skills equips an agent with everything it needs to author and serve optimized model programs for AMD Strix Halo GPUs on AMD Loom, an inference stack where model support and optimizations live outside the server. The suite covers installing Loom, porting GGUF LLMs and diffusers image models, optimizing while proving correctness, benchmarking against llama.cpp, and publishing model cards.

The skills are split so an agent can select the right one per task: loom is the entry point, loom-setup installs and serves, loom-port-llm and loom-port-image port models, loom-roofline estimates limits, loom-optimize improves speed, loom-benchmark validates, and loom-fleet runs campaigns across a Hugging Face org.

## Installation

Claude Code:

```text
/plugin marketplace add loom-fun/loom-skills
/plugin install loom@loom
```

Codex and Pi, using the skills CLI:

```bash
npx skills add loom-fun/loom-skills --skill '*'
```

Without Node.js, use the Python 3.12+ fallback (standard library only):

```bash
git clone https://github.com/loom-fun/loom-skills
cd loom-skills
python3 scripts/install_skills.py
```

Requirements: Linux or Windows 11 (Git Bash), an AMD GPU (ROCm-class), Python 3.12+ with venv, and git.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| loom | 114 | Entry point that chooses the workflow and applies shared operating rules. |
| loom-optimize | 114 | Make a Loom port faster while proving it stays correct with per-kernel profiles. |
| loom-setup | 113 | Install Loom, fetch catalog models, and start, stop or inspect loom-serve. |
| loom-roofline | 113 | Compute hardware ceilings and pick achievable optimization targets with a stopping rule. |
| loom-port-llm | 113 | Port a GGUF LLM to Loom and validate it against llama.cpp. |
| loom-demo-ui | 113 | Start the Loom Playground web UI for chat, audio, images and embeddings. |
| loom-benchmark | 113 | Correctness and performance methodology vs llama.cpp ROCm, with honest reporting. |
| loom-kb | 107 | Route to the right knowledge-base facts for a given model, GPU and task. |
| loom-fleet | 107 | Run targeted fixes, campaigns, HF-org population and skill self-improvement. |
| loom-migrate | 103 | Migrate the fleet and skills to a new hrx-loom SDK release. |
| loom-port-image | 85 | Port a diffusers text-to-image model to Loom and benchmark quality. |
| loom-org | 6 | Populate and polish the loom-fun Hugging Face org with model cards. |
| loom-improve | 6 | Improve the loom skills themselves against KPIs with fresh-agent trials. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

Porting a model to new hardware is a long, error-prone loop: install, port, benchmark, optimize, re-check. Loom Skills turns that loop into a scripted workflow with explicit gates - golden token comparison, tool-calling checks, concurrency checks - so an agent can run it end to end instead of pasting one-off commands.

The roofline skill is the discipline worth copying: it computes the hardware ceiling first and picks a target with a stopping rule, which keeps "make it faster" from becoming an open-ended budget burn. The benchmark skill insists on honest reporting (tables, an executive artifact) rather than a cherry-picked number.

For builders running inference locally, this is a concrete pattern for wrapping a binary, a server and a model catalog in skills that share sibling scripts, with a Python-only fallback installer for machines without Node.

## Usage

| You say | What happens |
|---|---|
| "Install Loom and serve moonshine." | Runs loom-setup to install hrx-loom, fetch the model and start loom-serve. |
| "Port Qwen3-4B-Instruct-2507 and validate it against llama.cpp." | Runs loom-port-llm to build the package and compare tokens. |
| "Is 50% faster decode achievable for this model?" | Runs loom-roofline to compute the ceiling and give a yes or no with a target. |
| "Optimize this model." | Runs loom-optimize with a 30-minute default budget and gates on every kept build. |
| "Open a browser playground for my running model." | Runs loom-demo-ui to start the Playground UI. |
| "Benchmark my Loom port." | Runs loom-benchmark and returns HTML and Markdown reports against llama.cpp. |

## Verification

Confirm the entry-point skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/loom-fun/loom-skills/main/skills/loom/SKILL.md | head -12
```

After install, list the available skills and confirm the version pin:

```bash
npx skills list
cat skills/loom-setup/sdk.json
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| loom | Pass | Pass | Warn |
| loom-optimize | Warn | Pass | Warn |
| loom-setup | Pass | Pass | Fail |
| loom-roofline | Pass | Pass | Pass |
| loom-port-llm | Fail | Warn | Fail |
| loom-demo-ui | Pass | Pass | Pass |
| loom-benchmark | Pass | Warn | Warn |
| loom-kb | Pass | Pass | Pass |
| loom-fleet | Fail | Pass | Fail |
| loom-migrate | Pass | Pass | Fail |
| loom-port-image | Pass | Pass | Fail |
| loom-org | Pass | Pass | Warn |
| loom-improve | Pass | Pass | Warn |

The sample covers all 13 indexed listings. Two skills carry a Gen Agent Trust Hub Fail (loom-port-llm, loom-fleet), and five skills carry a Snyk Fail (loom-setup, loom-port-llm, loom-fleet, loom-migrate, loom-port-image). The skills download binaries from PyPI and GitHub releases and run model code, so review the scripts and the SDK source before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 1,207 combined installs across 13 indexed listings; 82 GitHub stars; MIT license; last pushed 2026-12-16. Counts drift over time.
- The workflow targets AMD ROCm-class GPUs (developed on gfx1151); it will not help with NVIDIA-only or CPU-only setups.
- loom-org and loom-improve sit at 6 installs each and are noted as merged into loom-fleet, so treat them as historical listings.
- Five skills carry a Snyk Fail and two carry a Gen Agent Trust Hub or Socket Fail; review before trusting them near production models.
- The skills can download Loom and llama.cpp releases without asking, but they ask before accepting a model license or another source's executable.

## Related

- [WordPress Agent Skills - Audit and Optimize Setup](/hermes/skills/catalog/agent-skills-wordpress-setup)
- [LLM Council - Five Advisor Decision Skill Setup](/hermes/skills/catalog/aiwithremy-claude-skills-llm-council-setup)
- [DemoLab - Gemini Demo Build Skills Setup](/hermes/skills/catalog/demolab-setup)
- [Factorial Code Skills - Setup Guide](/hermes/skills/catalog/factorial-code-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install all nine skills together (`--skill '*'`); they share sibling scripts and the entry point routes between them.
- Ask the roofline question before any open-ended "optimize this model" so the agent works to a target and a budget.
- Set a time budget in the prompt ("within a 2-hour budget") to keep downloads and long-context tests bounded.
- Keep to either the plugin or a skills install in Claude Code to avoid duplicate skill directories.
- The authors publish over 50 loom-serve model cards on Hugging Face under loom-fun; use them as validated starting points before porting from scratch.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
