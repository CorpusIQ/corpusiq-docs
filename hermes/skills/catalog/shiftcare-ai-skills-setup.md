---
title: "ShiftCare AI Skills - Care Platform Agent Setup"
description: "shiftcare/ai-skills: 0.7K combined installs across 11 listings; teach agents to run ShiftCare rostering, notes and compliance via MCP."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/shiftcare-ai-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "healthcare", "mcp", "rostering"]
---

# ShiftCare AI Skills - Setup Guide

**Source:** [shiftcare/ai-skills](https://www.skills.sh/shiftcare/ai-skills) via skills.sh - 0.7K combined installs across 11 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 4 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-11; 11 skills under `skills/shiftcare-<name>/SKILL.md`, 71 files total.
**Category:** Healthcare operations / MCP integration
**Quality Tier:** 🟡 Yellow. 11 of 11 sampled skills, 3 scanners each: 28 Pass, 5 Warn, 0 Fail.

ShiftCare AI Skills, published by ShiftCare, teach an AI assistant (Claude, ChatGPT, Microsoft Copilot) to work with a ShiftCare account through the ShiftCare MCP server. ShiftCare is care management software for disability, aged care and home care providers in Australia, the United Kingdom, the United States and Canada, covering rostering, care delivery, documentation, compliance and billing.

Without these skills an assistant connected to ShiftCare has to guess how rostering, compliance and billing fit together. With them, it follows the steps an experienced coordinator would, and it always asks for confirmation before changing anything in the account.

## Installation

The README's install command:

```bash
npx skills add shiftcare/ai-skills
```

Then ask your assistant to "Connect me to ShiftCare". One of the installed skills does this: it asks which region you are in, sets the connection up, sends you to a normal ShiftCare browser login, and checks everything works. Pick up later versions with:

```bash
npx skills update
```

You need a ShiftCare account with AI access switched on (an Admin enables this under Account, AI Settings, AI Access, "MCP - External AI Model Access"), and write actions stay off until an Admin enables Allow Write Actions.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| shiftcare-daily-rundown | 68 | Sweep yesterday's and today's shifts and report what needs a coordinator's attention, grouped by urgency. |
| shiftcare-mcp | 68 | Connect an agent to the ShiftCare MCP server and verify the connection works. |
| shiftcare-basics | 68 | Understand ShiftCare domain concepts and pick the right MCP tools for rostering, clients, staff, notes and billing. |
| shiftcare-staff-compliance-check | 67 | Sweep staff credentials and report what has expired, is expiring, missing or unverified. |
| shiftcare-onboarding-check | 67 | Check whether a ShiftCare account is set up and report a setup scorecard with next steps. |
| shiftcare-create-shift | 67 | Create a shift from a plain-language request, resolving names, types and times, then write once with confirmation. |
| shiftcare-cancel-shift | 67 | Cancel a shift, choosing correctly between client-billed and no-charge, then write once and verify. |
| shiftcare-complaints | 66 | Lodge, triage and progress complaints through the complaints MCP tools. |
| shiftcare-create-note | 66 | Write a note about a client as a communication or a shift progress note, with confirmation before writing. |
| shiftcare-action-items | 66 | Suggest, assign and track corrective action items that come out of a complaint. |
| shiftcare-client-summary | 65 | Read-only client summary, care handover or recent activity for one client. |

No indexed listings fall below the threshold; all 11 appear above.

## Why This Matters for Hermes Agents

These skills are a worked example of layering domain rules on top of an MCP tool surface. The raw ShiftCare MCP exposes tools; the skills teach an agent which tool to pick for a request, how to resolve names to IDs, how to choose between "cancelled by client" and "cancelled by us, without charge", and when to read the consequences back for confirmation before writing once. That is the difference between an agent that can call a tool and an agent that can do a coordinator's job.

The confirmation discipline is the part worth copying: every write skill reads the whole booking or note back for explicit confirmation, writes once, and verifies. Read-only skills are marked read-only, and the suite is explicit that compliance determinations stay with the human and their regulator, no skill makes them.

The permission model is also instructive: the assistant sees only what the user's own ShiftCare role allows, write actions are an admin-only toggle, and back-office roles stay read-only regardless. That is a clean boundary for any agent that touches a system of record.

## Usage

| You say | What happens |
|---|---|
| "Connect me to ShiftCare" | shiftcare-mcp sets up the region, login and connection and verifies it works. |
| "What needs my attention today?" | shiftcare-daily-rundown reports missed clock-ins, vacant shifts and compliance items by urgency. |
| "Book a shift for Mary tomorrow 9 to 5 with Sarah" | shiftcare-create-shift resolves names, picks the shift type and writes once after confirmation. |
| "Cancel Thursday's shift" | shiftcare-cancel-shift picks the right cancellation reason and reads the pay consequences back. |
| "Add a note about the call from Mary's daughter" | shiftcare-create-note files it as a client communication or a shift progress note. |
| "Which credentials are expiring soon?" | shiftcare-staff-compliance-check reports expired, expiring, missing and unverified records. |
| "Log a complaint about this missed shift" | shiftcare-complaints lodges and triages the complaint, or flags an escalation path. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/shiftcare/ai-skills/main/skills/shiftcare-daily-rundown/SKILL.md | head -12
```

After installing, say "Connect me to ShiftCare" and confirm the skill reports a working connection before asking anything else.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| shiftcare-daily-rundown | Pass | Pass | Warn |
| shiftcare-mcp | Pass | Pass | Pass |
| shiftcare-basics | Pass | Pass | Warn |
| shiftcare-staff-compliance-check | Pass | Pass | Pass |
| shiftcare-onboarding-check | Pass | Pass | Warn |
| shiftcare-create-shift | Pass | Pass | Pass |
| shiftcare-cancel-shift | Pass | Pass | Pass |
| shiftcare-complaints | Pass | Pass | Pass |
| shiftcare-create-note | Pass | Pass | Pass |
| shiftcare-action-items | Pass | Pass | Warn |
| shiftcare-client-summary | Pass | Pass | Warn |

The sample covers all 11 indexed listings, with every Gen Agent Trust Hub and Socket verdict a Pass and no Fails. Five skills carry a Snyk Warn. The assistant signs in to ShiftCare in a browser with no keys to copy around, and write actions are admin-gated.

## Limitations

- Snapshot data, verified 2026-12-21: 735 combined installs across 11 indexed listings; 4 GitHub stars; Apache-2.0 license; last pushed 2026-12-11. Counts drift over time.
- Requires a ShiftCare account with AI access switched on; support workers cannot connect, and back-office roles are read-only through an assistant.
- Your care data leaves ShiftCare when you ask for it and is handled under the AI provider's terms; meeting your own privacy and regulatory obligations for that data remains your responsibility.
- The installer is Vercel's open-source skills CLI, which sends anonymous install counts; set DISABLE_TELEMETRY=1 to switch that off.
- Compliance determinations are yours and your regulator's; no skill makes them for you.

## Related

- [BibiGPT Skill - Video Summary for Agents Setup](/hermes/skills/catalog/jimmylv-bibigpt-skill-setup)
- [Serac Skills - ServiceNow MCP Agent Guides Setup](/hermes/skills/catalog/serac-labs-serac-setup)
- [Webflow Skills - Site Building for Agents Setup](/hermes/skills/catalog/webflow-skills-setup)
- [GitLab MCP Skill - GitLab API Access for Agents](/hermes/skills/catalog/zereight-gitlab-mcp-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install, then say "Connect me to ShiftCare"; shiftcare-mcp is the one you use first, and shiftcare-basics assumes that connection already exists.
- Keep Allow Write Actions off until you need it; even with it on, writing through an assistant is admin-only.
- Make shiftcare-daily-rundown a morning habit; it is read-only and names the concrete next step for every finding.
- Set DISABLE_TELEMETRY=1 before the first install if you do not want anonymous install counts sent.
- Read the MCP data handling overview before connecting if you handle personal or health data.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
