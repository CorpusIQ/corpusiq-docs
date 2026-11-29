---
title: "UX Pilot Frontend Design Skill - Design UI Before Code"
description: "uxpilot-ai/frontend-design-skill: 96.6K combined installs. Free skill that designs UI screens on a UX Pilot canvas before building them in your code."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/uxpilot-frontend-design-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "ui design", "frontend", "ux pilot"]
---

# UX Pilot Frontend Design Skill - Setup Guide

**Source:** [uxpilot-ai/frontend-design-skill](https://www.skills.sh/uxpilot-ai/frontend-design-skill) via skills.sh - 96.6K combined installs across 1 indexed listing; first seen 2026-11-29 (Nov 29 morning sweep)

**GitHub:** [uxpilot-ai/frontend-design-skill](https://github.com/uxpilot-ai/frontend-design-skill) - 194 stars, Apache-2.0 license, branch main, last pushed 2026-11-25; the ui-design skill lives under `skills/ui-design/SKILL.md`, with `references/implementing.md`, an `agents/openai.yaml` manifest, and its own LICENSE.txt and NOTICE.txt.

**Category:** Design

**Quality Tier:** 🟡 Yellow - Warn on Snyk for ui-design, no Fail cells.

UX Pilot publishes a single frontend design skill that designs UI screens on a UX Pilot canvas before an agent builds them in the user's own stack. The skill reads the project first (product, audience, routes, colors, fonts and copy), writes a brief, sends it to UX Pilot to design screens the user can open and edit, then builds the chosen screens with the project's existing components and tokens. It works in Claude Code, Codex, Cursor and any agent that supports skills and MCP. The skills.sh index lists one skill at 96,621 installs.

The skill needs the UX Pilot MCP server, which is available on a free plan. When the server is not connected, the skill walks the user through the setup instead of running.

## Installation

Any Agent Skills-compatible agent can add the skill with one command:

```bash
npx skills add uxpilot-ai/frontend-design-skill
```

Or copy the `skills/ui-design` folder into the agent's skills folder (for Claude Code, `~/.claude/skills/`).

Then connect UX Pilot once. In Claude Code:

```bash
claude mcp add --transport http uxpilot https://mcp.uxpilot.net/mcp
```

Run `/mcp` in Claude Code and sign in. In Cursor, add the MCP server to `.cursor/mcp.json` and sign in; in Codex, Windsurf, VS Code and other agents, add the server URL `https://mcp.uxpilot.net/mcp` and sign in. Signing in creates a free UX Pilot account. A free plan is enough to start; if the skill runs without the MCP server connected, it walks through this setup.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ui-design | 96,621 | Design real UI screens on a UX Pilot canvas before building them, then implement the chosen screens in the project's own stack. |

All 1 indexed listing clears the 500-install threshold and appears in the table above.

## Why This Matters for Hermes Agents

The skill is a clean example of design-before-code: the agent produces screens on an external canvas the user can open and edit, and only then writes code in the project's own stack. The separation of the design step (SKILL.md) from the build step (references/implementing.md) keeps the main skill focused on connecting, briefing and showing screens, while the build reference holds the details of rebuilding a screen and checking the result. The skill also models guardrails worth copying: it asks before every credit-consuming design run, relays limit messages verbatim instead of inventing prices or plan names, and never hides a refusal from the canvas. For a Hermes builder, the MCP handoff is the instructive part: the skill detects whether the UX Pilot tools are present and, if not, stops and gives the setup for the current agent before doing anything else.

## Usage

| You say | What happens |
|---|---|
| "Design a better landing page for this app, then build it." | Reads the project, writes a brief, designs the landing page on a UX Pilot canvas and builds the chosen screen. |
| "Redesign our pricing page. Keep our brand colors." | Carries the existing colors and fonts into the brief and designs the pricing page on the canvas. |
| "Design the onboarding screens for this mobile app." | Picks the mobile canvas type and designs the onboarding flow before building it. |
| "Make this dashboard look less generic." | Designs a dashboard on the canvas, then rebuilds it with the project's own components and tokens. |
| "Show me the design before you write any code." | Returns the canvas link so the screens can be opened, compared and edited first. |

## Verification

Fetch the skill directly to review its frontmatter and instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/uxpilot-ai/frontend-design-skill/main/skills/ui-design/SKILL.md
```

After install, the `skills/ui-design` folder ships five files: SKILL.md, references/implementing.md, agents/openai.yaml, LICENSE.txt and NOTICE.txt. Confirm the UX Pilot MCP tools are present in the agent before a design run; the skill checks for them and stops with setup steps if they are missing.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ui-design | Pass | Pass | Warn |

The single listing carries a Warn on Snyk and passes Gen Agent Trust Hub and Socket. This guide is Yellow because of that Warn, so review the skill's Snyk page before relying on it in production.

## Limitations

- Snapshot data, verified 2026-11-29: 96,621 combined installs across 1 indexed listing; 194 GitHub stars; Apache-2.0; last pushed 2026-11-25. Counts drift over time.
- The skill needs the UX Pilot MCP server; on the free plan, reading the HTML of a screen UX Pilot designed is refused, and HTML imports and edits count toward a weekly allowance of actions.
- Design runs consume UX Pilot credits; the first run of a new account is free, and the skill asks before every credit-consuming run.
- On the free plan, turning screens into a React app is paid; the skill offers the free workaround of rebuilding from the screen picture instead of the exact HTML.
- With 194 stars this is an early-stage repo, so treat the install count as adoption of a young skill rather than a mature suite.

## Related

- [Interface Design Skill - Non-Templated Product UI Setup](/hermes/skills/catalog/interface-design-skill-setup)
- [Bergside Design Skills - Design Systems Setup](/hermes/skills/catalog/bergside-awesome-design-skills-setup)
- [Huashu Design Skill - HTML-First Agent Design Setup](/hermes/skills/catalog/huashu-design-setup)
- [impeccable-design-polish - Post-Generation Design Polish](/hermes/skills/catalog/impeccable-design-polish-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Review the SKILL.md with the curl path above before installing; it is the whole skill and states the exact MCP setup per agent.
- Connect the UX Pilot MCP server before the first design run so the skill detects the tools and proceeds instead of stopping with setup steps.
- Prefer way A (UX Pilot designs it) for the best result; on the free plan, way B writes the HTML and pushes it to the canvas without credits.
- Keep the canvas link front and center: share it as soon as the design run returns one, and show the screens before writing code.
- On the free plan, build each screen in a few large steps (one import, then a handful of patches) to stay within the weekly action allowance.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
