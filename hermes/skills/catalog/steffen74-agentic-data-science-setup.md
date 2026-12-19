---
title: "Agentic Data Science - Canvas and Process Setup"
description: "steffen74/agentic-data-science: 0.7K combined installs across 19 indexed listings; a canvas, process and skills for data science with a coding agent."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/steffen74-agentic-data-science-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "data science", "machine learning", "workflow", "canvas"]
---

# Agentic Data Science - Setup Guide

**Source:** [steffen74/agentic-data-science](https://www.skills.sh/steffen74/agentic-data-science) via skills.sh - 0.7K combined installs across 19 indexed listings; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 2 stars, MIT license, `main` branch, last pushed 2026-12-14, nineteen skills under `skills/core/` and `skills/deep-learning/` (44 files).
**Category:** Data science process and workflow for agents
**Quality Tier:** 🟢 Green. 19 of 19 sampled skills, 3 scanners each: 57 Pass, 0 Warn, 0 Fail.

Steffen74/agentic-data-science encodes a canvas, a process and a set of agent skills for doing data science with a coding agent without handing over the judgment. The core idea: the agent finds facts, the human makes decisions, and every result passes explicit checks before it counts.

The canvas is one page with eleven blocks plus a log, split by owner (human decides vs agent drafts, human approves); in a project it lives as CANVAS.md and is the shared state the skills read and write. The process walks question, data, plan, experiments, review and communication, with a stop point for a human decision at each step. Nineteen skills run it, including a three-skill deep learning extension.

## Installation

Install the skills (any agent; needs Node.js 22.20 or newer):

```bash
npx skills@latest add steffen74/agentic-data-science
```

As a Claude Code plugin:

```text
claude plugin marketplace add steffen74/agentic-data-science
claude plugin install agentic-data-science@agentic-data-science
```

Then, once per project, run the setup skill to create the canvas, glossary, decision log, checks and experiment log:

```text
/setup-ds-project
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| implement-experiment | 36 | Build one experiment card check-first, evaluate on validation data and log the result. |
| grill-question | 36 | Interview the team about one question until decision, questions, audiences, success criteria and leakage boundary are sharp. |
| ask-ds | 36 | Route to the data science skill that fits the situation. |
| data-checks | 35 | Rules for check-first data analysis: what a good check is, where checkpoints go, and the anti-patterns. |
| training-protocol | 35 | Reference for trustworthy neural network training: seeds, repeated runs, tuning protocol, early stopping. |
| to-memo | 35 | Write results for an audience from the canvas: memo, README section or presentation storyline, always with limits. |
| to-experiments | 35 | Break an analysis plan into experiment cards, starting with an end-to-end baseline. |
| to-analysis-plan | 35 | Turn the canvas and conversation into a written analysis plan with agreed checkpoints. |
| tidy-notebooks | 35 | Turn exploratory notebooks into a reproducible pipeline without changing results. |
| setup-ds-project | 35 | Set up the repository once: canvas, glossary, decision log, checks, experiment log. |
| review-results | 35 | Review a result on validity and question axes before trusting it. |
| model-card | 35 | Write a model card documenting intended use, data, evaluation, limits and reproducibility. |
| leakage | 35 | Rules against data leakage: known-in-advance boundary, time series and group splits, preprocessing, tuning. |
| explore-data | 35 | Profile the datasets, write the data inventory into the canvas and surface open data decisions. |
| ds-retro | 35 | Look back on a milestone and suggest improvements to checks, glossary, canvas and instructions. |
| diagnose-surprise | 35 | Diagnose surprising results: too good, worse than baseline, jumps between runs, numbers that do not add up. |
| debug-training | 35 | Sanity-check sequence for neural network training when a network does not learn as expected. |
| audience | 35 | Rules for communicating results to decision makers and technical readers: action titles, answer first, limits in plain words. |

The remaining 1 indexed listing ranges from 18 to 18 installs.

## Why This Matters for Hermes Agents

Coding agents make analysis code cheap, but they do not make judgment cheap, and this suite is built around exactly that gap: asking a question the data can answer, knowing which information was available at prediction time, checking that a merge, split or metric is actually correct, and saying what a result means to the people who act on it. An agent left to guess produces plausible numbers; a leaking time-series split usually improves the score.

The canvas is the structural insight. Eleven blocks each carry an explicit owner (human decides, or agent drafts and human approves), and every skill reads and writes that one shared file. That turns a chat conversation into a stateful project record with a stop point at each step, which is the missing piece in most ad-hoc agent data workflows.

For a builder, the skills are a ready-made evidence discipline: data-checks and leakage encode check-first and leakage-avoidance rules, review-results grades a result on validity and question fit, and diagnose-surprise treats a too-good result as a bug until proven otherwise. Those guardrails are worth copying even if you never use the canvas.

## Usage

| You say | What happens |
|---|---|
| "Set up a new data science project" | /setup-ds-project creates CANVAS.md, GLOSSARY.md, DECISIONS.md, checks and the experiment log. |
| "Sharpen this research question" | /grill-question interviews you until decision, audiences and success criteria are sharp. |
| "Profile my datasets" | /explore-data writes the data inventory into the canvas and surfaces open data decisions. |
| "Turn this into an analysis plan" | /to-analysis-plan synthesizes a written plan with agreed checkpoints. |
| "Build the first experiment" | /to-experiments and /implement-experiment produce cards starting from an end-to-end baseline. |
| "This result looks too good" | /diagnose-surprise or /review-results checks validity and question fit. |
| "Write up what we found" | /to-memo produces a decision memo, README section or presentation storyline. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/steffen74/agentic-data-science/main/skills/core/setup-ds-project/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/steffen74/agentic-data-science/main/skills/core/grill-question/SKILL.md | head -12
```

After installing, run `/setup-ds-project` in a fresh project and confirm CANVAS.md, GLOSSARY.md, DECISIONS.md, checks/ and experiments/LOG.md are created.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| implement-experiment | Pass | Pass | Pass |
| grill-question | Pass | Pass | Pass |
| ask-ds | Pass | Pass | Pass |
| data-checks | Pass | Pass | Pass |
| training-protocol | Pass | Pass | Pass |
| to-memo | Pass | Pass | Pass |
| to-experiments | Pass | Pass | Pass |
| to-analysis-plan | Pass | Pass | Pass |
| tidy-notebooks | Pass | Pass | Pass |
| setup-ds-project | Pass | Pass | Pass |
| review-results | Pass | Pass | Pass |
| model-card | Pass | Pass | Pass |
| leakage | Pass | Pass | Pass |
| explore-data | Pass | Pass | Pass |
| ds-retro | Pass | Pass | Pass |
| diagnose-surprise | Pass | Pass | Pass |
| debug-training | Pass | Pass | Pass |
| audience | Pass | Pass | Pass |
| show-canvas | Pass | Pass | Pass |

The sample covers all 19 indexed listings and returns 57 Pass verdicts with no Warn or Fail across the three scanners. The skills are plain-text instruction files with helper scripts, and the whole suite passes clean.

## Limitations

- Snapshot data, verified 2026-12-19: 651 combined installs across 19 indexed listings; 2 GitHub stars; MIT license; last pushed 2026-12-14. Counts drift over time.
- Status is v0.2 draft, developed for and tested in a university course; the README expects changes after the first cohort.
- Several skills are adapted from Matt Pocock's skills (MIT) per NOTICE.md; the canvas and documentation are CC BY 4.0.
- The skills installer needs Node.js 22.20 or newer.
- The show-canvas skill sits below the install threshold at 18 installs.

## Related

- [Factory Plugins - Official Plugin Marketplace Setup](/hermes/skills/catalog/factory-plugins-setup)
- [Khasky Agent Skills - Code Review and Debug Suite Setup](/hermes/skills/catalog/khasky-awesome-agent-skills-setup)
- [Marimo Pair - Notebook Agent Skill Setup](/hermes/skills/catalog/marimo-team-marimo-pair-setup)
- [PMA Skills - Project Lifecycle and Code Review Setup](/hermes/skills/catalog/zzci-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run /setup-ds-project once per project before any other skill; it creates the canvas, glossary, decision log and checks.
- Start narrow but go end to end: build the end-to-end baseline before adding complexity.
- Treat a surprising result as a bug until proven otherwise; run diagnose-surprise before trusting it.
- Read docs/lessons.md for seven short lessons, each tied to one skill and one failure mode.
- Keep decisions in the human column and facts in the agent column of the canvas; the skills enforce the split.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
