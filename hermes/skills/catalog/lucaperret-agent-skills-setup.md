---
title: "Lucaperret Agent Skills - macOS and MCP Setup"
description: "lucaperret/agent-skills: 0.5K combined installs across 6 listings; skills for macOS Calendar, Notes, and Reminders plus MCP server deployment."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lucaperret-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "macos", "mcp", "automation"]
---

# Lucaperret Agent Skills - Setup Guide

**Source:** [lucaperret/agent-skills](https://www.skills.sh/lucaperret/agent-skills) via skills.sh - 0.5K combined installs across 6 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 7 stars, MIT license, main branch, last pushed 2026-03-19, skills under skills/name/SKILL.md with per-skill scripts/ and references/, 17 files.
**Category:** macOS automation and MCP server tooling skills
**Quality Tier:** 🟢 Green. 6 of 6 sampled skills, 3 scanners each: 18 Pass, 0 Warn, 0 Fail.

Lucaperret Agent Skills extends AI coding agents beyond editing files and running commands. The six skills split into two groups: macOS automation through AppleScript (Calendar, Reminders, Notes) and MCP server work (deploying to Vercel, adding OAuth, submitting to Anthropic's Connectors Directory).

The skills work with Claude Code, Cursor, Gemini CLI, GitHub Copilot, and other compatible agents, and each macOS skill ships shell scripts that drive the native apps through osascript.

## Installation

Install all skills from the collection:

```bash
npx skills add lucaperret/agent-skills
```

The README notes requirements by group: macOS skills need Calendar.app, Reminders.app, and Notes.app with osascript and python3 on PATH, while the MCP skills need Node.js 20 or newer, a Vercel account for mcp-vercel, and a Next.js project.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| macos-calendar | 346 | Create, list, and manage macOS Calendar events via AppleScript. |
| macos-reminders | 62 | Create, list, and manage macOS Reminders via AppleScript. |
| macos-notes | 44 | Create, read, search, and manage macOS Notes via AppleScript. |
| anthropic-connector-submit | 15 | Prepare and submit an MCP server to Anthropic's Connectors Directory. |
| mcp-vercel | 14 | Deploy a remote MCP server on Vercel with Next.js and mcp-handler. |
| mcp-oauth | 14 | Add OAuth 2.0 PKCE authentication to a remote MCP server. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

The macOS skills show how an agent can reach past the codebase into the operating system with plain AppleScript wrappers, turning calendar events, reminders, and notes into first-class agent actions. The scripts live inside each skill directory, so the implementation travels with the instructions.

The MCP skills cover the other side of the agent surface: deploying an MCP server, protecting it with OAuth 2.0 PKCE, and getting it listed where Claude users can find it. Together they form a small but complete loop from building an MCP endpoint to shipping and distributing it, which is rare to see bundled in one repo.

For builders, the anthropic-connector-submit skill is the most valuable reference: it walks the full Anthropic submission form with templates, encoding the listing requirements as reusable guidance.

## Usage

| You say | What happens |
|---|---|
| "Schedule a team meeting next Tuesday at 2pm" | Loads macos-calendar and creates a Calendar event with an alert. |
| "Remind me to buy milk" | Loads macos-reminders and creates a reminder in the default list. |
| "Note this down: the API format is prefix_xxxx" | Loads macos-notes and creates a note with the content. |
| "Set up an MCP server on Vercel for my API" | Loads mcp-vercel and creates the route handler with deploy instructions. |
| "Add OAuth login to my MCP server" | Loads mcp-oauth and sets up the PKCE flow with token endpoints. |
| "Get my MCP server listed in Claude's directory" | Loads anthropic-connector-submit and walks the submission form. |

## Verification

Confirm the calendar skill exists on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/lucaperret/agent-skills/main/skills/macos-calendar/SKILL.md | head -12
```

After installing, read the frontmatter description of each skill to confirm its trigger wording, and verify osascript and python3 are on PATH before relying on the macOS skills.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| macos-calendar | Pass | Pass | Pass |
| macos-reminders | Pass | Pass | Pass |
| macos-notes | Pass | Pass | Pass |
| anthropic-connector-submit | Pass | Pass | Pass |
| mcp-vercel | Pass | Pass | Pass |
| mcp-oauth | Pass | Pass | Pass |

The sample covers 6 of 6 indexed listings. All 18 scanner cells pass across Gen Agent Trust Hub, Socket, and Snyk.

## Limitations

- Snapshot data, verified 2026-12-23: 495 combined installs across 6 indexed listings; 7 GitHub stars; MIT; last pushed 2026-03-19. Counts drift over time.
- The macOS skills are macOS only and depend on the native Calendar, Reminders, and Notes apps.
- The MCP skills assume a Next.js project for mcp-vercel and a Vercel account.
- The repository is small and low-traffic, with install counts dominated by the single macos-calendar skill.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [belt CLI - Cloud Platform Control for Agents](/hermes/skills/catalog/belt-cli-setup)
- [Next.js 16 Agent Skills - Migration and Framework Setup](/hermes/skills/catalog/nextjs16-agent-skills-setup)
- [SFCC B2C Developer Tooling - Setup Guide](/hermes/skills/catalog/sfcc-b2c-dev-tooling-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the macOS skills you need on a Mac; they are useless on other platforms.
- Verify osascript and python3 are on PATH before relying on the AppleScript skills.
- Read the skill's frontmatter description so the trigger wording matches how you phrase requests.
- Use mcp-oauth before mcp-vercel if the endpoint needs login rather than a public route.
- Pair anthropic-connector-submit with mcp-vercel to go from deployed server to listed connector.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
