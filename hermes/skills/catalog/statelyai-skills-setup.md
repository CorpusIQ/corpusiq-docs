---
title: "Stately Skills - XState State Machines Suite Setup"
description: "statelyai/skills: 1.9K combined installs across 7 listings; Claude skills for keeping code, docs and state machines in sync with XState v5 and v6."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/statelyai-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "state machines", "xstate", "statecharts"]
---

# Stately Skills - Setup Guide

**Source:** [statelyai/skills](https://www.skills.sh/statelyai/skills) via skills.sh - 1.9K combined installs across 7 indexed listings; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 103 stars, MIT license, `main` branch, last pushed 2026-12-29, seven skills under `skills/<name>/SKILL.md` plus an unlisted `stately-agent` plugin, 155 files.
**Category:** State machines and statecharts (XState v5/v6 authoring, state management, model-based testing, live inspection, README sync)
**Quality Tier:** 🟠 Orange. 7 of 7 sampled skills, 3 scanners each: 18 Pass, 1 Warn, 2 Fail.

Stately (the company behind XState) publishes these skills as a Claude Code plugin marketplace, with Codex and the skills CLI install paths also documented. The seven indexed skills cover authoring, reviewing and migrating XState v5 and v6 state machines, keeping application state minimal, replacing end-to-end tests with model-based tests, syncing README files to code, and watching a running app in the Stately inspector.

The `stately` skill bundles a local statechart checker that runs without any account; saving and opening models in Stately instead needs sign-in to the hosted MCP server at https://mcp.stately.ai/mcp.

## Installation

Install all skills with the skills CLI, or one skill by name:

```bash
npx skills add statelyai/skills
npx skills add statelyai/skills --skill xstate-v6
```

As a Claude Code plugin:

```text
/plugin marketplace add statelyai/skills
/plugin install stately@stately
```

As a Codex plugin:

```sh
codex plugin marketplace add statelyai/skills
codex plugin add stately@stately
codex mcp login stately
```

Or copy a skill directory by hand (the `stately` skill's checker lives in its `scripts/` folder):

```sh
mkdir -p "$HOME/.agents/skills"
cp -R skills/stately "$HOME/.agents/skills/stately"
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| xstate-v5 | 683 | Design, implement, review and migrate XState v5 state machines and statecharts in TypeScript using modern v5 patterns. |
| state-management | 389 | Model, review and refactor application state across React, Redux, Zustand and Vue/Pinia so source state stays minimal and impossible states are not representable. |
| stately | 334 | Write and check XState machines, model flows as statecharts, find implicit state machines in code and review diffs for state bugs. |
| xstate-v6 | 217 | Write, review, test and migrate XState v6 machines and actors by reading the docs that ship with the installed xstate package. |
| readme | 183 | Keep README files in sync with the repo using symbolic HTML comments that track code, structure and metadata changes. |
| model-based-testing | 68 | Write model-based tests with @statelyai/test 2.0 beta and replace end-to-end tests without losing coverage. |
| inspect-app | 23 | Connect a running app to Stately live inspection so the inspector draws its actors, states and events in real time. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

State machines are easy to sketch and hard to keep correct, and the bugs they prevent (invalid flag combinations, missed transitions, deadlocks) are exactly the class of failure that ships quietly. These skills give a Hermes agent the XState conventions, checking tooling and review checklists instead of leaving it to improvise per project.

The `stately` skill is the valuable core: it finds implicit state machines already lurking in application code, makes them explicit as checked XState machines, and checks each fix before handing it back. The bundled checker runs locally with no account, so an agent can verify a model before anyone signs in to Stately.

The pairing skills round out the loop: `state-management` keeps ordinary app state minimal, `model-based-testing` turns expensive end-to-end suites into generated model tests, and `inspect-app` makes a running app's behavior observable live.

## Usage

| You say | What happens |
|---|---|
| "Model this signup flow as a statechart" | Loads `stately` and turns the flow into a checked XState machine with a diagram. |
| "Find the implicit state machines in my app" | Loads `stately`, scans the codebase and makes the hidden flags and states explicit. |
| "Migrate this XState v5 machine to v6" | Loads `xstate-v6` and rewrites the machine against the shipped v6 docs. |
| "My form state keeps getting out of sync" | Loads `state-management` and refactors to minimal source state with derived state computed. |
| "Replace our Playwright e2e suite with model tests" | Loads `model-based-testing` and generates tests from the machine with coverage parity. |
| "Watch my app's actors live" | Loads `inspect-app` and connects the running app to the Stately inspector. |
| "Keep this README synced to the code" | Loads `readme` and wires symbolic HTML comments that track changes. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/statelyai/skills/main/skills/xstate-v5/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/statelyai/skills/main/skills/stately/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| xstate-v5 | Pass | Pass | Pass |
| state-management | Pass | Pass | Pass |
| stately | Pass | Pass | Fail |
| xstate-v6 | Pass | Pass | Pass |
| readme | Pass | Pass | Pass |
| model-based-testing | Pass | Pass | Warn |
| inspect-app | Pass | Pass | Fail |

The sample covers all 7 indexed listings, with 18 Pass, 1 Warn and 2 Fail across the three scanners. The two Fail cells are both Snyk results on `stately` and `inspect-app`; the single Warn is Snyk on `model-based-testing`.

## Limitations

- Snapshot data, verified 2026-12-29: 1,897 combined installs across 7 indexed listings; 103 GitHub stars; MIT; last pushed 2026-12-29. Counts drift over time.
- The `stately` and `inspect-app` skills are synced from statelyai/viz; edits made in this repository are overwritten by the next sync.
- Saving and opening models in Stately needs sign-in to the hosted MCP server; the local checker runs without it.
- The `stately-agent` plugin skills are unlisted and internal, so the marketplace does not offer them.

## Related

- [TanStack Skills - React Server State & Router Suite Setup](/hermes/skills/catalog/tanstack-skills-setup)
- [Letta Code - 24-Skill Stateful Agent Harness Setup Guide](/hermes/skills/catalog/letta-ai-agent-harness-setup)
- [Simulink Agentic Toolkit - Model-Based Design Skills Setup](/hermes/skills/catalog/simulink-agentic-toolkit-setup)
- [Absolute Skills - AI Coding Workflow Engine Setup Guide](/hermes/skills/catalog/absolute-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; the full suite plus the Stately MCP can lengthen the skill list.
- Let the `stately` skill check a machine after every edit, not just at the end of a task.
- Run the local checker before signing in to Stately; you only need the account to save and open models.
- Use `model-based-testing` to replace end-to-end suites, and keep the model as the source of truth for coverage.
- Remember that `stately` and `inspect-app` are synced from statelyai/viz; raise fixes upstream, not in this repo.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
