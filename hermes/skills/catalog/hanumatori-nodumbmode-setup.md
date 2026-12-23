---
title: "nodumbmode - Predictable Design Problems Skills Setup"
description: "hanumatori/nodumbmode: 0.9K combined installs across 7 listings; agent skills for avoiding predictable design, planning and feedback problems."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/hanumatori-nodumbmode-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "product design", "planning", "feedback", "edge cases"]
---

# nodumbmode - Setup Guide

**Source:** [hanumatori/nodumbmode](https://www.skills.sh/hanumatori/nodumbmode) via skills.sh - 0.9K combined installs across 7 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 52 stars, no LICENSE file, `main` branch, last pushed 2026-12-22, flat `<skill>/SKILL.md` layout with references/ and tests/ dirs across 56 files.
**Category:** Design, planning and feedback discipline for agents
**Quality Tier:** 🟡 Yellow. 7 of 7 sampled skills, 3 scanners each: 19 Pass, 2 Warn, 0 Fail.

nodumbmode is a set of agent skills built from real mistakes on real projects, published by elia hanumatori. Each skill starts from a specific screwup rather than theoretical best practice, and the README states no theoretical material makes it in.

The seven skills form a chain: nodumb checks the problem before bulk edits, ask-nodumb works through product and UX decisions, edge-hunt finds missed edge cases, system-feedback verifies what the UI actually tells users, and nodumb-design designs screens from goal to form. nodumb-loop routes a task between them.

## Installation

Install with the skills CLI:

```bash
npx skills@latest add hanumatori/nodumbmode
```

For a non-interactive run in CI or a script:

```bash
npx skills@latest add hanumatori/nodumbmode -g -y -a claude-code -a codex --skill '*'
```

`-g` installs globally, `-y` skips prompts, `--skill '*'` picks every skill and `-a` names a target agent. Update by naming each skill:

```bash
npx skills@latest update nodumb-loop nodumb nodumb-design edge-hunt ask-nodumb changelog-discipline system-feedback
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| nodumb | 215 | Common-sense manifesto: check the problem, scale and facts before writing nontrivial code. |
| ask-nodumb | 180 | Work through product and UX decisions with questions, hidden assumptions and a case for one option. |
| system-feedback | 174 | Design visible feedback for state transitions so people can trust what actually happened. |
| changelog-discipline | 170 | Record every finished code change with reasoning, not a commit dump. |
| edge-hunt | 76 | Find edge cases by combining states, data, event order, failures and concurrent changes. |
| nodumb-loop | 51 | Route a long task between skills, picking only the check that can move it forward. |
| nodumb-design | 10 | Design screens and flows from goal to form, from references to composition and style. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

The whole set is an argument against the cheapest failure mode of an agent: starting to write code before the problem, scale or facts are pinned down. nodumb makes that check explicit and returns a single recommended move with its boundary and a way to tell it worked.

The edge-hunt and system-feedback skills target the bugs that survive ordinary review. Edge-hunt cross-combines states, data, order, failures and concurrency into testable scenarios, while system-feedback checks whether what users think happened matches what the system actually did, especially for async and background work.

Because the skills are short and scenario-driven rather than API-specific, they transfer cleanly to a Hermes agent and compose through nodumb-loop, which routes between them as a task changes.

## Usage

| You say | What happens |
|---|---|
| "Before I do this bulk edit" | Runs nodumb to check the problem, scale and facts first. |
| "Help me decide what to build" | Uses ask-nodumb to pin the problem, surface assumptions and weigh options. |
| "What edge cases am I missing" | Runs edge-hunt across states, data, event order and failures. |
| "Does this UI tell users what happened" | Uses system-feedback to design feedback for the state transition. |
| "Record what I changed and why" | Uses changelog-discipline for a reasoning-bearing changelog entry. |
| "Design this screen" | Runs nodumb-design from goal to references to composition and style. |
| "This task spans several skills" | Lets nodumb-loop pick the one check that moves the work forward. |

## Verification

Confirm skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/hanumatori/nodumbmode/main/nodumb/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/hanumatori/nodumbmode/main/edge-hunt/SKILL.md | head -12
```

After installing, check that the seven skill directories appear under `~/.agents/skills/` and are linked into your agent's own skills directory.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| nodumb | Pass | Pass | Warn |
| ask-nodumb | Pass | Pass | Pass |
| system-feedback | Pass | Pass | Pass |
| changelog-discipline | Pass | Pass | Pass |
| edge-hunt | Pass | Pass | Pass |
| nodumb-loop | Pass | Pass | Pass |
| nodumb-design | Pass | Pass | Warn |

The sample covers all 7 indexed listings with 19 Pass, 2 Warn and 0 Fail. The two Warns are Snyk hits on nodumb and nodumb-design; everything else passes all three scanners.

## Limitations

- Snapshot data, verified 2026-12-22: 876 combined installs across 7 indexed listings; 52 GitHub stars; no LICENSE file; last pushed 2026-12-22. Counts drift over time.
- The repo has no LICENSE file and GitHub reports no license.
- The core SKILL.md bodies are written in Russian; the README and changelog-discipline are in English, so non-Russian agents rely on the README summaries.
- Avoid `--all` during install; the README notes it picks every known agent, including ones that do not support global installs, and errors on each.
- Two sampled skills carry a Snyk Warn (nodumb, nodumb-design).

## Related

- [Agent Architect - Agent System Design Setup](/hermes/skills/catalog/agent-architect-setup)
- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [Astral Plugins - Python uv, ruff and ty Setup](/hermes/skills/catalog/astral-sh-claude-code-plugins-setup)
- [Automattic Agent Skills - WordPress Development Setup](/hermes/skills/catalog/automattic-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with `--skill '*'` and `-a` for a named agent instead of `--all`, which errors on unsupported agents.
- Name each skill in `skills update` to avoid updating every installed skill including third-party ones.
- Read the README's English summaries first if the Russian SKILL.md bodies are a barrier.
- Let nodumb-loop own multi-skill tasks rather than running the whole chain manually.
- Symlink `~/.agents/skills/<name>` into your agent's skills dir if the CLI copies but does not link.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
