---
title: "Hack the Andes - Chofex Hackathon Skill Setup"
description: "cuevaio/hack-the-andes: 0.1K combined installs across 1 listing; an agent skill for Hack the Andes application and challenge flows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cuevaio-hack-the-andes-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "hackathon", "cli"]
---

# Hack the Andes - Setup Guide

**Source:** [cuevaio/hack-the-andes](https://www.skills.sh/cuevaio/hack-the-andes) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 4 stars, MIT license, `main` branch, last pushed 2026-12-30, skill at `skills/chofex-hackathon/SKILL.md` inside a hackathon monorepo, 1,494 files.
**Category:** Hackathon application and challenge workflow
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

Hack the Andes is an in-person hackathon in Lima organized by Chofex. The repository holds the participant site, application and review flows, technical qualification challenges, the `/api/v1` API, and the `andes` CLI. The chofex-hackathon skill guides a coding agent through the application and post-acceptance flows while keeping authentication, personal answers, consent and final submission approval with the participant.

During challenges the participant directs small experiment or implementation rounds; the agent pauses for fresh direction after each round and asks before every official evaluation. Power Grid starters include AGENTS.md so the guidance travels with the challenge files.

## Installation

Install the skill from the README's command:

```bash
npx skills add https://github.com/crafter-station/hack-the-andes --skill chofex-hackathon -g -y
```

The `andes` CLI itself installs separately, without Node.js or npm:

```bash
curl -fsSL https://hacktheandes.com/install | bash
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| chofex-hackathon | 112 | Applies to Hack the Andes, works through challenges, checks status and guides post-acceptance steps via the andes CLI. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A hackathon registration flow is exactly the kind of long, stateful, irreversible task where an agent needs a script: the skill keeps authentication, personal answers, consent and final submission approval with the human while the agent handles the mechanical steps through the andes CLI.

The challenge half is the interesting part for builders. The Broken Agent challenge is explicitly a human-agent collaboration: the participant chooses an adversarial trace and submits a source-bound engineering review with their own evidence and release decision, and the skill is written so the agent may implement and explain but may not invent that judgment.

That boundary, pausing after each round and asking before every official evaluation, is a reusable pattern for any workflow where the agent does the work but the human owns the judgment call.

## Usage

| You say | What happens |
|---|---|
| "Apply to Hack the Andes for me" | Walks through andes register, keeping personal answers and consent with the participant. |
| "Solve the Broken Agent challenge with me" | Works through small experiment rounds, pausing for direction after each round. |
| "Check my application status" | Runs andes status and andes requirements to show the latest application and next steps. |
| "Submit my team project" | Guides project submission and maintenance through the CLI. |
| "Reapply after a rejection" | Handles a fresh application while keeping the rejection in history. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/cuevaio/hack-the-andes/main/skills/chofex-hackathon/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| chofex-hackathon | Pass | Warn | Warn |

The sample covers the single indexed listing, with 1 Pass, 2 Warn and 0 Fail across the three scanners. The two Warn cells are Socket and Snyk.

## Limitations

- Snapshot data, verified 2027-01-01: 112 combined installs across 1 indexed listing; 4 GitHub stars; MIT; last pushed 2026-12-30. Counts drift over time.
- The skills.sh listing is cuevaio/hack-the-andes, while the README's install command points at github.com/crafter-station/hack-the-andes, so the canonical repository owner differs by source.
- The skill is event-specific: it targets Hack the Andes registration and its current challenge set, so it has limited use outside that event.
- The surrounding repository is a large monorepo (1,494 files); the skill is one small folder within it.
- Challenge eligibility rules change between event editions, so the skill's guidance can go stale after the event closes.

## Related

- [Dev Event Organizer Skills - Conferences and Meetups Setup](/hermes/skills/catalog/dev-event-organizer-skills-setup)
- [Travel Companion - Trip Planning Skill Setup](/hermes/skills/catalog/banjtheman-travel-companion-skill-setup)
- [Travel Hacking Toolkit - Award Travel Setup](/hermes/skills/catalog/borski-travel-hacking-toolkit-setup)
- [FlyAI Skill - Travel Search and Booking Setup](/hermes/skills/catalog/alibaba-flyai-flyai-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep authentication and final submission approval with the participant; the skill is written to defer those.
- Ask before every official evaluation; evaluations consume a limited attempt budget.
- Use the JSON mode (`andes --output json`) for automation and read the versioned result envelope.
- Let the agent pause for fresh direction after each challenge round instead of running ahead.
- Pin the install to the README's crafter-station URL; the skills.sh listing is under a different owner name.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
