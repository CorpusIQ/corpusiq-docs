---
title: "DozalDevs Skills - AI Employee Operator Setup"
description: "dozaldevs/dozaldevs-skills: 4.7K combined installs across 5 listings; hire, run, monitor and manage DozalDevs AI employees."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dozaldevs-dozaldevs-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "ai employees", "agent workforce", "automation"]
---

# DozalDevs Skills - Setup Guide

**Source:** [dozaldevs/dozaldevs-skills](https://www.skills.sh/dozaldevs/dozaldevs-skills) via skills.sh - 4.7K combined installs across 5 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-12-18, five skills at `skills/<name>/SKILL.md` each with a `references/` directory (59 files).
**Category:** AI employee operations / agent workforce
**Quality Tier:** 🟠 Orange. 5 of 5 sampled skills, 3 scanners each: 11 Pass, 1 Warn, 3 Fail.

DozalDevs Skills lets a coding assistant run the DozalDevs AI-employee platform: hire an employee, run it, check its work and approve it, all in plain words. The publisher, DozalDevs, ships five skills built around a shared umbrella, `operate-ai-employees`, which handles API key auth, the production base URL, tenant resolution and the async task model before routing to the four job skills.

The four job skills split the employee lifecycle cleanly: `hire-ai-employee` drives the multi-turn hiring wizard, `run-ai-employee` triggers an existing employee and hands back task handles without blocking, `monitor-and-review-ai-employee-work` reads task status and drives the approve or reject decision, and `manage-ai-employees` lists, pauses, renames and inspects employees plus their connected apps and schedules. The CLI companion, `dozaldevs`, does the same work from a terminal.

## Installation

```bash
npx skills add DozalDevs/dozaldevs-skills
npm install -g dozaldevs
```

Then add an API key from the DozalDevs dashboard and log the CLI in:

```bash
dozaldevs login
```

Paste the key when prompted; it is saved on the machine. On a server or in CI, set `DOZALDEVS_API_KEY` instead of logging in. Confirm the profile in use with `dozaldevs whoami` and list employees with `dozaldevs list-dozals --human`. Node 20 or newer is required.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| hire-ai-employee | 938 | Drive the multi-turn hiring wizard to create and activate a new AI employee from a plain-English description. |
| run-ai-employee | 937 | Trigger, start or test-run an existing AI employee, with a dry-run to list required inputs. |
| monitor-and-review-ai-employee-work | 936 | Check whether a task is done, see its output, and approve or reject work with logs. |
| manage-ai-employees | 936 | List, pause, reactivate, rename or inspect employees and manage apps, schedules and members. |
| operate-ai-employees | 935 | Umbrella skill: API key auth, base URL, tenant resolution and routing to the four job skills. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Operating a fleet of background agents is the exact class of work where a human should not be clicking buttons: checking whether a recap bot finished, approving its output, or restarting a stuck run. DozalDevs Skills turns that whole loop into natural-language operations a Hermes agent can execute, with the human only seeing the approve or reject decision.

The split between the umbrella and the four job skills is a clean delegation pattern. One skill owns auth and routing so credentials and tenant logic live in a single place, and the job skills stay focused on their step of the lifecycle. Each job skill explicitly names which other skills to load first and which neighboring skill owns the next step, which makes the handoffs unambiguous.

The dry-run path is worth copying for Hermes workflows: `run-ai-employee` can list required inputs without triggering a job, so an agent can validate a request before it spends a run. That mirrors a cheap "plan first, execute after confirmation" gate.

## Usage

| You say | What happens |
|---|---|
| "List my AI employees" | Reads the employee roster with status, config and schedules. |
| "Hire a bot that writes a weekly recap" | Drives the hiring wizard and relays its button questions back to you. |
| "Run the recap bot now" | Triggers the employee and returns task handles without blocking. |
| "Is the recap ready? Show me what it wrote" | Reads task status and output and offers approve or reject. |
| "Reject it and shorten it" | Rejects the work and records the follow-up instruction. |
| "Why did that run go wrong? Show its logs" | Reads run logs and live status for diagnosis. |
| "Pause the recap bot" | Pauses the employee without deleting it. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/DozalDevs/dozaldevs-skills/main/skills/hire-ai-employee/SKILL.md | head -12
```

After installing, run `dozaldevs whoami` to confirm the active organization profile, then `dozaldevs list-dozals --human` to verify the key reaches the platform.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| hire-ai-employee | Pass | Pass | Fail |
| run-ai-employee | Pass | Pass | Pass |
| monitor-and-review-ai-employee-work | Pass | Pass | Warn |
| manage-ai-employees | Pass | Pass | Fail |
| operate-ai-employees | Pass | Pass | Fail |

The sample covers 5 of 5 indexed listings. Gen Agent Trust Hub and Socket Pass on all five; three listings carry a Snyk Fail (hire-ai-employee, manage-ai-employees, operate-ai-employees) and one a Snyk Warn (monitor-and-review-ai-employee-work). The skills send your API key to the DozalDevs API and execute platform operations, so review the Snyk findings before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 4,682 combined installs across 5 indexed listings; 0 GitHub stars; MIT license; last pushed 2026-12-18. Counts drift over time.
- The repo is new and unproven: zero GitHub stars at snapshot time, and three of five skills carry a Snyk Fail.
- Operations are real and consequential: hiring, running and approving employees can spend platform quota and act on connected apps, so the approve step should stay human-confirmed.
- A global `npm install -g dozaldevs` is required for the CLI; the skills read credentials and tenant state through that CLI and the `DOZALDEVS_API_KEY` environment variable.
- The README targets Claude Code, Cursor and Codex; Hermes can read the SKILL.md layer, but CLI-driven steps assume the `dozaldevs` binary is on PATH.

## Related

- [Canva Skills - Design Workflows for Agents](/hermes/skills/catalog/canva-sdks-skills-setup)
- [Power BI Agentic Development - Skills and Agents Suite](/hermes/skills/catalog/power-bi-agentic-dev-setup)
- [Agent Context - Shared Skills for Repository Work](/hermes/skills/catalog/agent-context-setup)
- [Agent Pulse Skill - Local AI Agent Activity Monitor Setup](/hermes/skills/catalog/agent-pulse-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load `operate-ai-employees` first; it establishes auth and routing that every job skill expects.
- Use the dry-run on `run-ai-employee` to list required inputs before spending a run.
- Keep the approve or reject decision with the human; the skills can drive it but should not auto-approve.
- When multiple organizations are configured, check `dozaldevs whoami` and pass `--profile` for one-off commands.
- Update the CLI with `npm i -g dozaldevs@latest` and the skills with `npx skills update` when a version prompt appears.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
