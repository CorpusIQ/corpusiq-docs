---
title: "Notis Skills - Agent Memory, Automation and Apps Setup"
description: "mindtheflo/notis-skills: 5.2K combined installs across 13 listings; Notis agent skills for memory, automations, apps and desktop/browser control."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mindtheflo-notis-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "notis", "mcp", "automation", "desktop control"]
---

# Notis Skills - Setup Guide

**Source:** [mindtheflo/notis-skills](https://www.skills.sh/mindtheflo/notis-skills) via skills.sh - 5.2K combined installs across 13 indexed listings; first seen Dec 30, 2026 (morning sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-12-30, generated mirror exposing each skill as `skills/<name>/SKILL.md` with `references/`, 58 files.
**Category:** Agent skills and MCP integration metadata for Notis (memory, automations, Spaces apps, desktop and browser control)
**Quality Tier:** 🟠 Orange. 13 of 13 sampled skills, 3 scanners each: 28 Pass, 8 Warn, 3 Fail.

mindtheflo publishes notis-skills, an open-source set of agent skills plus the public integration metadata for the hosted Notis MCP server. The skills give agents access to Notis memory, skills, automations and more than 1,000 connected apps, plus desktop and browser control on the user's own machine. skills.sh indexes 13 listings; the repository is a generated mirror of the canonical Notis monorepo, refreshed on a nightly push.

The hosted MCP endpoint is `https://mcp.notis.ai/mcp` over Streamable HTTP with OAuth 2.1 and PKCE. This repository carries the public skills and integration metadata only; the private Notis application source is not here.

## Installation

Install the complete collection, or choose individual skills when your agent supports selective installation:

```bash
npx skills add mindtheflo/notis-skills
```

The skills talk to the hosted Notis MCP at `https://mcp.notis.ai/mcp` (Streamable HTTP, OAuth 2.1 with PKCE). Desktop control drives the Peekaboo CLI on the local shell, and browser control uses agent-browser in a local shell or the Cloud Computer, or the Notis Chrome Extension.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| notis-desktop-use | 556 | Control the user's Mac desktop through the Peekaboo CLI: screenshots, reading on-screen UI, clicking, typing and window/menu/app control. |
| notis-cli | 555 | Work through the Notis CLI to develop Notis Spaces locally or reach Notis, Composio and MCP tools not loaded directly. |
| notis-browser-control | 555 | Browser automation through agent-browser in a local shell or the Cloud Computer, or through the Notis Chrome Extension. |
| notis-automation | 555 | Schedule, automate, trigger or get reminded of anything: reminders, recurring routines, event and record-change triggers, weekly summaries. |
| notis-skill-creator | 554 | Create, update, test or package a reusable Notis skill. |
| notis-query | 553 | Discover native Notis databases and query their records with structured filters and current Space authority. |
| notis-mcp | 552 | Reach Notis through the hosted generic MCP server: discovery, validation, execution, connection and skill-backed guides. |
| notis-feedback | 496 | Gather user feedback on SDK-powered reports or Space pages through Cite and Comment, Space comments and chat context pills. |
| notis-spaces | 437 | Build apps, web apps, portals, dashboards, trackers and internal tools inside Notis Spaces. |
| notis-apps | 117 | Indexed listing with no matching folder in the current mirror (see Limitations). |
| notis-work-in-comment | 106 | Read, write, reply to, answer or monitor Notis Space comments, anchoring feedback to a page or watching a Space. |
| notis-reports | 99 | Indexed listing with no matching folder in the current mirror (see Limitations). |
| notis-space-install | 17 | Indexed listing with no matching folder in the current mirror (see Limitations). |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

Notis gives an agent durable memory, scheduled automations and a hosted MCP that spans more than 1,000 apps. These skills package that surface so a Hermes agent can route a "remind me every morning" or "build a dashboard" request to the right skill instead of guessing, and build the correct payloads for scheduled, workflow and one-time automations.

The desktop and browser control skills extend the agent into the user's actual machine: screenshots, reading on-screen UI, clicking and typing through the Peekaboo CLI, plus browser automation through agent-browser or the Chrome Extension. For builders who want agents to operate real applications rather than just chat, that is the difference between an assistant and a worker.

notis-skill-creator closes the loop: the same conventions that describe this suite can be reused to create, update, test and package new reusable skills. And because the public repository is a generated mirror whose CI performs an ephemeral all-skills install after each push, new skills appear in the skills.sh index automatically, without a manual submission step.

## Usage

| You say | What happens |
|---|---|
| "Remind me every morning at 9" | Loads notis-automation and builds a scheduled automation payload with the right trigger. |
| "Control my Mac desktop for me" | Loads notis-desktop-use and drives the Peekaboo CLI to screenshot, read UI, click and type. |
| "Build an internal dashboard" | Loads notis-spaces and scaffolds the app inside Notis Spaces. |
| "Query my Notis database" | Loads notis-query and discovers databases, then queries records with structured filters. |
| "Automate this browser task" | Loads notis-browser-control and picks the right runtime for the browser work. |
| "Connect me to the Notis MCP" | Loads notis-mcp and runs the discovery, validation, execution and connection workflow. |
| "Create a reusable skill for me" | Loads notis-skill-creator and packages a tested skill. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mindtheflo/notis-skills/main/skills/notis-automation/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/mindtheflo/notis-skills/main/skills/notis-desktop-use/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| notis-desktop-use | Pass | Pass | Warn |
| notis-cli | Pass | Pass | Warn |
| notis-browser-control | Pass | Pass | Warn |
| notis-automation | Pass | Pass | Warn |
| notis-skill-creator | Pass | Pass | Warn |
| notis-query | Pass | Pass | Fail |
| notis-mcp | Pass | Pass | Fail |
| notis-feedback | Pass | Pass | Warn |
| notis-spaces | Pass | Pass | Fail |
| notis-apps | Pass | Pass | Pass |
| notis-work-in-comment | Pass | Pass | Warn |
| notis-reports | Pass | Pass | Pass |
| notis-space-install | Pass | Pass | Warn |

The sample covers all 13 indexed listings, with 28 Pass, 8 Warn and 3 Fail across the three scanners. Gen Agent Trust Hub and Socket pass every skill; the three Fail and eight Warn cells all land in Snyk.

## Limitations

- Snapshot data, verified 2026-12-30: 5,152 combined installs across 13 indexed listings; 0 GitHub stars; MIT; last pushed 2026-12-30. Counts drift over time.
- The skills.sh index lists 13 skills, but the current mirror carries 10 `skills/<name>/SKILL.md` folders; notis-apps, notis-reports and notis-space-install carry install counts with no matching folder here, because the mirror refreshes from the canonical Notis monorepo on a nightly push.
- Mirrored skill files are generated from the private monorepo and should not be edited directly; CI regenerates them.
- Full functionality (memory, automations, 1,000+ apps) needs the hosted Notis MCP, which requires an OAuth 2.1 sign-in.
- notis-desktop-use needs the Peekaboo CLI on the user's local shell to operate the desktop.

## Related

- [Cua Skills - Computer-Use and Desktop Automation Setup](/hermes/skills/catalog/trycua-cua-setup)
- [Agent Desktop - Computer Use for Agents Setup](/hermes/skills/catalog/agent-desktop-setup)
- [DeskDive - Desktop Control Skill Setup](/hermes/skills/catalog/lymvista-deskdive-setup)
- [Flue - Desktop Software Control for Agents Setup](/hermes/skills/catalog/sfkislev-flue-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with selective install when your agent supports it; the full collection is a long skill list.
- Do not edit mirrored SKILL.md files directly; they regenerate from the canonical monorepo on a nightly push.
- Pair notis-desktop-use with the Peekaboo CLI and notis-browser-control with agent-browser or the Chrome Extension for real machine control.
- Use notis-skill-creator to package reusable skills in the same conventions the suite itself follows.
- Connect the hosted MCP only when a job needs Notis; the metadata in this repository stays public and read-only.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
