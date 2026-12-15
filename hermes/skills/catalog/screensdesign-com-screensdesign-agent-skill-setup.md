---
title: "ScreensDesign MCP - Mobile App Research Skill Setup"
description: "Setup guide for screensdesign-com/screensdesign-agent-skill: 1.9K installs; mobile app screens, flows, paywalls and App Store review research."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/screensdesign-com-screensdesign-agent-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "mobile app research", "app store", "MCP", "competitor research"]
---

# ScreensDesign MCP - Mobile App Research Skill Setup

**Source:** [screensdesign-com/screensdesign-agent-skill](https://www.skills.sh/screensdesign-com/screensdesign-agent-skill) via skills.sh - 1.9K combined installs across 1 indexed listing; first seen December 2026 (Dec 14, 2026 evening sweep)

**GitHub:** 4 stars, MIT license, `main` branch, last pushed 2026-10-05. A single companion skill at `screensdesign-data/SKILL.md` with workflow and reference files under the same directory; the hosted ScreensDesign MCP server and its data are operated separately from this repository.

**Category:** Mobile app research (MCP)

**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

The ScreensDesign MCP gives an AI agent real app screens, recorded flows, paywalls, App Store reviews and competitor context, and this repository is its public wrapper: setup documentation, MCP registry metadata, and one optional companion skill named screensdesign-data. The skill teaches the agent which research tool to use, how to check replay evidence before asserting a screen order, and how to cite the app, screen or flow it is referencing.

The skill stays compact and loads focused workflow guides (app research, market and review research, screen and flow research, app intelligence, and saved collections) only when needed. MCP access requires a ScreensDesign account with ScreensDesign Pro; the skill supplies research instructions while the hosted server supplies the data.

## Installation

Install the companion skill first, then connect the hosted MCP endpoint (Streamable HTTP, sign in with a ScreensDesign account):

```bash
npx skills@latest add screensdesign-com/screensdesign-agent-skill --skill screensdesign-data
```

```text
https://api.screensdesign.com/v1/mcp
```

Claude Code:

```bash
claude mcp add --transport http screensdesign "https://api.screensdesign.com/v1/mcp" --scope user
claude mcp login screensdesign
```

Codex:

```bash
codex mcp add screensdesign --url 'https://api.screensdesign.com/v1/mcp'
codex mcp login screensdesign
```

Cursor: add the endpoint as an `mcpServers` entry, then complete the browser sign-in when prompted.

Update an installed copy:

```bash
npx skills@latest update screensdesign-data
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| screensdesign-data | 1,920 | Researching mobile apps, competitor positioning, onboarding flows, paywalls and App Store reviews through the ScreensDesign MCP. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Agents that help with mobile product decisions usually work from descriptions, not evidence. The ScreensDesign MCP changes that by putting recorded screens, complete flows and public App Store reviews into the conversation, so a Hermes agent can compare onboarding, locate where a paywall appears, or summarize recurring complaints with the actual screens to back each claim.

The companion skill matters because it enforces evidentiary discipline. It instructs the agent to check replay context before asserting a screen order, to separate observed UI from inference, and to treat revenue and download estimates as performance signals rather than proof of conversion. That turns a raw data source into a research workflow that does not overstate what it saw.

For builders of mobile products this is a competitive research tool: competitor discovery, positioning comparisons, visual similarity matches and saved app collections all come through one MCP connection. The skill is optional, so an agent can use the MCP tools alone, but adding screensdesign-data keeps the research grounded and cited.

## Usage

| You say | What happens |
|---|---|
| "Compare onboarding in three habit trackers" | The agent pulls recorded screens in order and shows where each paywall appears. |
| "Find apps similar to my sleep app idea" | The agent lists comparable apps and summarizes recurring complaints from their public reviews. |
| "Find paywalls that show an annual price as a per-day cost" | The agent searches paywall screens and links to the actual screens. |
| "Find screens visually similar to this screenshot" | The agent returns visual matches and names the shared layout and navigation patterns. |
| "Compare App Store screenshot messaging for three meditation apps" | The agent contrasts the benefit each screenshot leads with. |
| "Open my saved app collection" | The agent loads the saved collection and compares onboarding patterns across its apps. |

## Verification

Confirm the skill landed in your agent's skills directory, then probe the shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/screensdesign-com/screensdesign-agent-skill/main/screensdesign-data/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| screensdesign-data | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings.

## Limitations

- Snapshot data, verified December 14, 2026: 1,920 combined installs across 1 indexed listing; 4 GitHub stars; MIT; last pushed 2026-10-05. Counts drift over time.
- MCP access requires a ScreensDesign account and ScreensDesign Pro; the skill itself provides research instructions only and is not a data source without the hosted server.
- The hosted MCP server and ScreensDesign data are operated separately from this repository, so the repository does not contain the research data the skill describes.
- Live MCP schemas take precedence over the bundled tool and response-field references when a tool changes.
- The single listing has a clean three-scanner record, but that sample is small.

## Related

- [ASO Skills - App Store Optimization Suite](/hermes/skills/catalog/aso-skills-setup)
- [Mobile Taste Skills - Anti-Slop React Native Design](/hermes/skills/catalog/mobile-taste-skill-setup)
- [Appllama Skills - Mobile App Design Patterns](/hermes/skills/catalog/appllama-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Connect the MCP endpoint and install the companion skill together; the skill supplies the research method and the server supplies the data.
- Ask for evidence, not summaries: have the agent link each finding to the app, screen or flow it came from.
- Use the saved-research workflow to keep recurring competitor collections across conversations.
- Keep the skill updated with `npx skills@latest update screensdesign-data`; the agent checks its installed version against the current release.
- Treat revenue and download estimates as directional signals, not proof of conversion.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
