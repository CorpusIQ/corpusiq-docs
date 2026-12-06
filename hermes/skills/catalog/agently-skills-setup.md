---
title: "Agently Skills - Framework Agent Development Setup"
description: "agentera/agently-skills: 2,385 installs across 42 listings; official skills for the Agently framework covering triggers, runtime, design and migration."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/agently-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-06"
tags: ["hermes skill", "agent skill", "skill setup", "agently", "agent framework", "python"]
---

# Agently Skills - Setup Guide

**Source:** [agentera/agently-skills](https://www.skills.sh/agentera/agently-skills) via skills.sh - 2.4K combined installs across 42 indexed listings; first seen 2026-12-06 (morning sweep).

**GitHub:** [agentera/agently-skills](https://github.com/agentera/agently-skills), 37 stars, no license file declared, branch main, last pushed 2026-12-04, not archived. Eleven SKILL.md files under skills/, one per topic, each bundling grouped sub-skills for the Agently framework.

**Category:** Agent Framework Skills - the official collection for building Agently applications: triggers, runtime, request handling, design, migration and collaboration.

**Quality Tier:** 🟠 Orange - most sampled skills are Pass, but the sample carries two Fail cells (agently-collaboration Snyk Fail, and a langchain-langgraph migration skill with a Socket Fail), and the repository declares no license.

This is the framework author's own skill set, so it is the closest thing to an official manual for Agently patches. The suite is organized around the framework's moving parts. `agently` is the core skill; `agently-triggerflow` covers TriggerFlow, the framework's orchestration model, with sub-skills for subflows, state and resources, interrupts and streaming; `agently-request` and `agently-runtime` cover request building and execution. `agently-design`, `agently-agentic-design` and `agently-product-design` cover the design side, and `agently-migration` plus the langchain and langgraph migration skills cover moving an existing app onto Agently.

A notable feature is bilingual UI: the nine canonical skills share one English and Chinese dictionary, and the installer selects the language at install time. The README is explicit that this is a local installer, not a remote updater, and that overlapping local changes are backed up rather than overwritten. Several skills ship both a stable bundle and a newer migration-oriented variant, so read the README selection guidance before installing everything. The suite is deep but narrow: it is only useful if you are building on Agently.

## Installation

```bash
# From a checkout of the version you intend to install (Python 3.10+ with PyYAML)
python scripts/install.py

# Choose a language UI, or a single skill and destination
python scripts/install.py --locale en
python scripts/install.py --skills agently-product-design --dest PATH

# Or install the skills as plain SKILL.md files via skills.sh
npx skills add agentera/agently-skills
```

The installer writes to $CODEX_HOME/skills (or ~/.codex/skills) by default and saves a backup and receipt beside the target skill root. Use --dry-run to inspect changes first.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| agently | 370 | Core Agently framework skill covering the base application patterns. |
| agently-triggerflow | 299 | TriggerFlow orchestration: subflows, state, resources, interrupts and streaming. |
| agently-request | 261 | Build and shape model requests inside an Agently application. |
| agently-runtime | 258 | Runtime execution behavior for Agently agents. |
| agently-design | 194 | Design-phase guidance for an Agently app. |
| agently-stage | 186 | Stage and output handling within an Agently flow. |
| agently-migration | 167 | Migrate an existing application onto the Agently framework. |
| agently-dynamic-task | 61 | Model dynamic task creation inside an Agently agent. |
| agently-playbook | 51 | Playbook-style guidance for common Agently builds. |

The remaining 33 indexed listings range from 1 to 43 installs.

## Why This Matters for Hermes Agents

Framework skills are where an agent's generic training runs out: Agently has its own orchestration model (TriggerFlow), its own request and runtime abstractions, and a migration path from LangChain and LangGraph, none of which a generalist model knows fluently. The official set grounds the agent in those specifics instead of guessing. The bilingual installer is a real convenience for mixed-language teams, and the backup-before-overwrite behavior makes adoption reversible. The honest caveat is scope: this is only valuable if Agently is your stack, and the missing license plus two Fail cells mean you should read the terms and the failing skills before relying on them in production. For a team already building on Agently, it is the canonical reference.

## Usage

| You say | What happens |
|---|---|
| "Build me an Agently agent" | agently scaffolds the base application pattern. |
| "Wire this into TriggerFlow" | agently-triggerflow covers subflows, state and interrupts. |
| "Shape the model request" | agently-request builds the request structure. |
| "Migrate our LangGraph app to Agently" | agently-migration and the langgraph migration skill map the port. |
| "Design the product behavior" | agently-product-design and agently-design guide the design phase. |
| "Use Chinese UI for the skills" | the installer selects zh-CN at install time. |

## Verification

```bash
# Confirm the skills installed
ls ~/.codex/skills/ | grep agently
# Read the core agently contract
curl -s https://raw.githubusercontent.com/agentera/agently-skills/main/skills/agently/SKILL.md | head -n 12
# Inspect the installer before running it
python scripts/install.py --dry-run
```

## Security

skills.sh verdicts for sampled skills (verified Dec 6, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| agently | Pass | Pass | Warn |
| agently-triggerflow | Pass | Pass | Pass |
| agently-request | Pass | Pass | Pass |
| agently-runtime | Pass | Pass | Warn |
| agently-design | Pass | Pass | Pass |
| agently-stage | Pass | Pass | Warn |
| agently-migration | Pass | Pass | Warn |
| agently-dynamic-task | Pass | Pass | Pass |
| agently-playbook | Pass | Pass | Pass |
| agently-prompt-management | Pass | Pass | Pass |
| agently-model-setup | Pass | Pass | Pass |
| agently-output-control | Pass | Pass | Pass |
| agently-langgraph-to-triggerflow | Pass | Pass | Pass |
| agently-langchain-to-agently | Pass | Pass | Pass |
| agently-agent-extensions | Pass | Pass | Pass |
| agently-session-memory | Pass | Pass | Pass |
| agently-model-response | Pass | Pass | Pass |
| agently-migration-playbook | Pass | Pass | Pass |
| agently-knowledge-base | Pass | Pass | Pass |
| agently-collaboration | Pass | Pass | Fail |
| agently-agentic-design | Pass | Pass | Pass |
| agently-product-design | Pass | Pass | Warn |
| agently-langchain-langgraph-migration-playbook | Pass | Fail | Pass |
| agently-triggerflow-subflows | Pass | Pass | Pass |
| agently-triggerflow-state-and-resources | Pass | Pass | Pass |

Of the 75 sampled cells, 68 are Pass, 5 are Warn, and 2 are Fail (agently-collaboration Snyk, and the langchain-langgraph migration playbook on Socket).

## Limitations

- Snapshot data, verified 2026-12-06: 2,385 combined installs across 42 indexed listings; 37 GitHub stars; no declared license; last pushed 2026-12-04. Counts drift over time.
- The repository declares no license file, so confirm the terms in the project before commercial use.
- The suite is specific to the Agently framework; it offers little to projects on another stack.
- Two sampled skills carry Fail cells (agently-collaboration, langchain-langgraph-migration-playbook); review them before adoption.
- The installer is local only and does not fetch remote updates; re-run it from a fresh checkout to update.

## Related

- [AgentSeek Skills - LangChain and LangSmith Dev Setup](/hermes/skills/catalog/agentseek-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the README selection guidance: stable bundles and migration variants are not meant to be installed all at once.
- Back up local changes before re-running the installer; it preserves supplements but stops on overlapping edits.
- Use --dry-run first; the installer is careful but reversible is better than careful.
- If your team is bilingual, set the UI locale at install time; the framework does not switch per conversation.
- Treat the two Fail-cell skills as review-needed, and confirm the license before shipping on Agently.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
