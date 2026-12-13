---
title: "UiPath Skills - RPA and Agent Automation Setup"
description: "Setup guide for uipath/skills: 2.3K combined installs across 51 listings; skills for building and running UiPath RPA, flows, agents and coded apps."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/uipath-skills/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "uipath", "rpa", "automation"]
---

# UiPath Skills - Setup Guide

**Source:** [uipath/skills](https://www.skills.sh/uipath/skills) via skills.sh - 2.3K combined installs across 51 indexed listings; first seen December 2026 (Dec 12, 2026 evening sweep)

**GitHub:** 192 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-13. Skills ship in `skills/`, with `classic/skills/` and `skill-flavors/studioweb/` variants for the same surfaces.

**Category:** UiPath automation authoring, platform operations and diagnostics (RPA, Maestro Flow, Maestro BPMN, Maestro Case, agents, coded apps, API workflows).

**Quality Tier:** 🟠 Orange. 20 of 51 sampled skills, 3 scanners each: 32 Pass, 12 Warn, 16 Fail.

uipath/skills gives AI coding agents the domain knowledge to build, run, test and deploy UiPath automations and agents from a development environment. Each skill is a self-contained package of instructions and resources that teaches an agent one UiPath task. The repository is under active development and carries an Apache-2.0 license.

The 51 indexed listings split into three groups: authoring (RPA workflows, Maestro Flow, BPMN and Case plans, coded and low-code agents, coded apps, API workflows), platform and operations (the `uip` CLI, Orchestrator, admin, Test Manager), and diagnostics and feedback (troubleshoot, feedback).

## Installation

```sh
curl -fsSL https://download.uipath.com/uipath-cli/install.sh | bash
```

Windows:

```powershell
irm https://download.uipath.com/uipath-cli/install.ps1 | iex
```

The installer brings Node.js 20 or later, `@uipath/cli`, the UiPath skills for every installed AI coding agent, .NET SDK 8.0 and Python 3.11 to 3.14, then runs `uip skills install --no-interactive` to wire the skills into detected agents. Re-run it manually with `uip skills install`, or target one agent with `--agent <name>`. For CI or a CLI-only machine, skip agent skills and runtimes with `--skip-skills --skip-runtimes`.

To try a single skill without installing anything:

```bash
npx skills add UiPath/skills --list
npx skills use UiPath/skills@uipath-rpa | claude
npx skills add UiPath/skills --skill uipath-rpa
```

For ongoing use, prefer `uip skills install`: it detects every agent and keeps skills updated, and only it (plus `uip skills update` without `--repo`) follows a `versions.skills` pin.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| uipath-rpa | 199 | Create, edit, build and run .xaml and coded .cs RPA workflows with UI automation and Object Repository selectors. |
| uipath-platform | 107 | Operate UiPath Cloud, Orchestrator, Studio Web, Integration Service, Data Fabric and LLM Gateway via the uip CLI. |
| uipath-coded-apps | 89 | Scaffold, build and deploy Coded Web Apps and Coded Action Apps (React/TypeScript) to Automation Cloud. |
| uipath-review | 87 | Read-only audit of structure, quality and best practices across RPA, agents, flows, BPMN, coded apps and solutions. |
| uipath-test | 86 | Manage Test Manager projects, cases, sets, executions, logs and defects, including AI test case generation. |
| uipath-troubleshoot | 83 | Root-cause investigation across every UiPath product, runtime and activity package when the outcome is a diagnosis. |
| uipath-planner | 79 | Author automation genomes and blueprints and PDD/SDD documents, or decompose multi-project requests. |
| uipath-agents | 76 | Build and deploy UiPath agents end-to-end, coded (LangGraph, LlamaIndex, OpenAI Agents) and low-code (agent.json). |
| uipath-maestro-flow | 75 | Author, run and evaluate Maestro Flow (.flow) automations with the TypeScript builder SDK. |
| uipath-human-in-the-loop | 74 | Author approval gates, escalations and validation checkpoints in Flow, Maestro, Case or coded agents. |
| uipath-api-workflow | 73 | Author, run and package JSON API workflows, including HTTP and Integration Service connector activities. |
| uipath-maestro-case | 71 | Build and edit Maestro Case Management plans with the TypeScript builder SDK. |
| uipath-solution | 70 | Manage the .uipx solution lifecycle (init, pack, publish, deploy, activate) bundling RPA, Flow, Case, agents and apps. |

The remaining 38 indexed listings range from 1 to 69 installs.

## Why This Matters for Hermes Agents

UiPath work is artifact-driven: an RPA task opens a .xaml file, a Maestro flow opens a .flow file, a case opens a caseplan.case, and a deployment bundles them into a .uipx. Each skill owns one artifact type and routes everything else to the right neighbor, so an agent that knows which file is in play loads exactly one skill instead of guessing. The skills also push quality in the right direction: uipath-review audits without editing, uipath-troubleshoot finds root cause instead of patching symptoms, and uipath-planner turns a process definition into a solution design before any build starts.

For a Hermes agent, the value is a complete, vendor-maintained surface for a real product family: build, run, test, package, deploy, operate and diagnose, all through the `uip` CLI the skills document. The repository marks each skill Stable, Preview or In-development in a checked-in status file, so you can prefer Stable skills for production and treat the rest as moving targets.

## Usage

| You say | What happens |
|---|---|
| "Install the UiPath skills" | The onboarding installer runs `uip skills install --no-interactive` and wires skills into every detected agent. |
| "Build an RPA workflow" | uipath-rpa authors the .xaml or .cs workflow with UI automation and Object Repository selectors. |
| "Create a Maestro flow" | uipath-maestro-flow authors and validates the .flow with the TypeScript builder SDK. |
| "Why did my job fail?" | uipath-troubleshoot correlates runtime, config and source evidence to find the root cause. |
| "Deploy my automations as one package" | uipath-solution packs and publishes a .uipx bundling RPA, Flow, Case and agents. |
| "Review my project before shipping" | uipath-review audits structure and best practices read-only, without editing files. |

## Verification

Confirm the skills are wired into your agent (re-run `uip skills install` and check it reports the agent), then probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/UiPath/skills/main/skills/uipath-rpa/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 12, 2026) - re-check the security pages on skills.sh before production use:

The sample covers 20 of the 51 indexed listings. Five skills carry a Gen Agent Trust Hub Fail, and eleven carry a Snyk Fail.

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| uipath-rpa | Pass | Warn | Warn |
| uipath-platform | Fail | Warn | Warn |
| uipath-coded-apps | Fail | Pass | Fail |
| uipath-review | Pass | Pass | Fail |
| uipath-test | Pass | Pass | Fail |
| uipath-troubleshoot | Pass | Pass | Warn |
| uipath-planner | Pass | Pass | Warn |
| uipath-agents | Pass | Pass | Fail |
| uipath-maestro-flow | Pass | Pass | Warn |
| uipath-human-in-the-loop | Pass | Pass | Fail |
| uipath-api-workflow | Pass | Pass | Fail |
| uipath-maestro-case | Pass | Pass | Warn |
| uipath-solution | Fail | Pass | Fail |
| uipath-feedback | Fail | Pass | Warn |
| uipath-admin | Pass | Pass | Fail |
| uipath-maestro-bpmn | Pass | Pass | Fail |
| uipath-ixp | Pass | Pass | Warn |
| uipath-tasks | Pass | Pass | Warn |
| uipath-governance | Fail | Warn | Fail |
| uipath-functions | Pass | Pass | Fail |

## Limitations

- Snapshot data, verified December 12, 2026: 2,313 combined installs across 51 indexed listings; 192 GitHub stars; Apache-2.0; last pushed 2026-12-13. Counts drift over time.
- The repository is a work in progress: the README flags active development, and skill maturity ranges from Stable to Preview to In-development in the checked-in status file.
- Security verdicts are sampled, not complete: only 20 of the 51 listings have published verdicts here; the other 31 have none in this pack.
- The install index outruns the README catalog: 51 listings are indexed on skills.sh, but only a subset is catalogued in the README, and some listings (for example uipath-a2a-agents and uipath-activity-migrator) are marked In-development.
- Manual plugin installs are discouraged: only `uip skills install` follows a `versions.skills` pin; a plugin added from GitHub tracks `main` instead.

## Related

- [AgentDesk - Agent-Ready Workstation Setup](/hermes/skills/catalog/arthurzakirov-agentdesk-setup)
- [Smux - tmux Setup for AI Agent Terminal Automation](/hermes/skills/catalog/shawnpana-smux-setup)
- [Fugazi QA Skills - Test Automation Setup](/hermes/skills/catalog/fugazi-test-automation-skills-agents-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the installer once and let `uip skills install --no-interactive` wire every detected agent; pass `--agent claude` to target a single agent.
- Try before adopting: `npx skills use UiPath/skills@uipath-rpa | claude` runs one skill without writing anything to your project.
- In Claude Code, run `/uipath:install-permissions` once to install the curated read-only allowlist and cut the per-command approval prompts.
- Route by artifact: .xaml or .cs to uipath-rpa, .flow to uipath-maestro-flow, .bpmn to uipath-maestro-bpmn, .uipx to uipath-solution; use uipath-planner for cross-product PDD/SDD work.
- On Windows, clone with `git clone -c core.symlinks=true` because the repository uses git symlinks.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
