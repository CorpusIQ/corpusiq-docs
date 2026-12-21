---
title: "Tesla Fleet API Skill - Vehicle Control Setup"
description: "odrobnik/tesla-fleet-api-skill: 1.0K combined installs across 1 listing; control Tesla vehicles via the official Fleet API."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/odrobnik-tesla-fleet-api-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "tesla", "vehicle", "api", "automation"]
---

# Tesla Fleet API Skill - Setup Guide

**Source:** [odrobnik/tesla-fleet-api-skill](https://www.skills.sh/odrobnik/tesla-fleet-api-skill) via skills.sh - 1.0K combined installs across 1 indexed listing; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-03-30, a single root `SKILL.md` plus Python scripts under `scripts/` (15 files).
**Category:** Vehicle control / Tesla Fleet API automation
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

This is a Moltbot skill for controlling Tesla vehicles through Tesla's official Fleet API. It is a single skill (tesla-fleet-api) whose repository carries a root SKILL.md as the agent-facing reference and a SETUP.md for prerequisites, configuration and setup instructions.

The scripts directory holds Python helpers for OAuth, command dispatch, the local proxy lifecycle, token storage and vehicle data. The README links the Tesla Fleet API docs and the Vehicle Command SDK, and installation is documented through ClawdHub rather than the skills CLI.

## Installation

The README carries no `npx skills` line; it points at a ClawdHub install (`https://clawdhub.com/s/tesla-fleet-api`) and defers setup and configuration to SETUP.md. The skills.sh listing command is:

```bash
npx skills add odrobnik/tesla-fleet-api-skill
```

Read SKILL.md for the agent-facing command and behavior reference, and SETUP.md for prerequisites, OAuth configuration and setup before using the skill.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| tesla-fleet-api | 954 | Control Tesla vehicles via Tesla's official Fleet API. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Controlling a vehicle from an agent is a high-stakes integration: the wrong command has physical consequences, and the auth flow (Tesla's Fleet API OAuth) is multi-step. This skill packages that into a single agent-facing reference plus Python scripts that handle auth, token storage, command dispatch and vehicle data, so an agent does not have to reconstruct the OAuth handshake or the command surface from scratch.

The scripts are small and readable, which matters for review: auth.py, command.py, store.py, vehicles.py, vehicle_data.py and the proxy start/stop helpers separate the concerns cleanly. For a Hermes agent, the takeaway is the pattern of keeping credentials in a token store and running commands through a local proxy rather than pasting tokens into prompts. The absence of a LICENSE file and the Snyk Fail mean you should read the code before pointing it at a vehicle.

## Usage

| You say | What happens |
|---|---|
| "Lock my car" | The skill dispatches a lock command through the Fleet API. |
| "What is my vehicle's charge state?" | vehicle_data.py queries the vehicle and returns the data. |
| "List my vehicles" | vehicles.py enumerates the vehicles on the account. |
| "Start the local proxy" | scripts/start_proxy.sh starts the proxy used to reach the Fleet API. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/odrobnik/tesla-fleet-api-skill/main/SKILL.md | head -12
```

Confirm the root SKILL.md and SETUP.md exist on the `main` branch before installing, and review the OAuth steps in SETUP.md before running any vehicle command.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| tesla-fleet-api | Pass | Pass | Fail |

The sample covers the single indexed listing. It passes the Gen Agent Trust Hub and Socket but carries a Snyk Fail. The skill stores Tesla OAuth tokens and runs Python scripts that control a vehicle, so review the scripts and keep credentials out of prompts and logs.

## Limitations

- Snapshot data, verified 2026-12-20: 954 combined installs across 1 indexed listing; 0 GitHub stars; no LICENSE file; last pushed 2026-03-30. Counts drift over time.
- It is a single skill with a single listing; there is no suite of related skills.
- The Snyk verdict is Fail, and the repository ships no LICENSE file.
- The README installs through ClawdHub rather than the skills CLI; the listing command above is the skills.sh entry point.
- Vehicle control is inherently risky; the skill assumes you have completed Tesla Fleet API OAuth and understand the command surface.

## Related

- [Letta Skills - Shared Agent Knowledge Base Setup](/hermes/skills/catalog/letta-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Complete the Tesla Fleet API OAuth and read SETUP.md before running any vehicle command.
- Keep OAuth tokens in the store.py token store and never paste them into prompts.
- Use the local proxy scripts (start_proxy.sh / stop_proxy.sh) rather than exposing the API directly.
- Test read-only calls (vehicle_data.py) before any write command like lock or charge.
- Review auth.py and command.py given the Snyk Fail before pointing the skill at a vehicle.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
