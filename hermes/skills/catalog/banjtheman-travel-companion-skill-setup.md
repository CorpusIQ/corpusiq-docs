---
title: "Travel Companion - Trip Planning Skill Setup"
description: "banjtheman/travel-companion-skill: 0.3K combined installs across 1 listing; trip planning with flights, hotels and itineraries."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/banjtheman-travel-companion-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "travel", "browser automation", "itinerary"]
---

# Travel Companion - Setup Guide

**Source:** [banjtheman/travel-companion-skill](https://www.skills.sh/banjtheman/travel-companion-skill) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 17, 2026 (morning sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-01-30, one skill at `skills/travel-companion/SKILL.md` with `references/browser.md` and `references/agentmail.md`.
**Category:** Travel planning / browser research
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Travel Companion is a trip-planning skill: it clarifies destination, dates, budget and interests, then browses TikTok, Instagram, Eventbrite, Google Maps and Expedia for tips, events, attractions, flights and hotels. It checks weather, compiles a concise itinerary with cost estimates, and offers to email the result through AgentMail.

The repo ships no README; the skill file itself and `OPENCLAW_SKILL_GUIDE.md` are the documentation. The GitHub description describes it as an AI Travel Companion skill for Claude Code and OpenClaw. The skill drives the OpenClaw-managed browser with `profile: "openclaw"` and the browser tool's navigate, act (wait) and snapshot actions using `snapshotFormat: "ai"`.

## Installation

The skills.sh listing command is `npx skills add banjtheman/travel-companion-skill` (the repo carries no README with an install line). On OpenClaw, the skill guide's flow is:

```bash
npx skills add banjtheman/travel-companion-skill -g -y
ln -s ../../.agents/skills/travel-companion ~/.openclaw/skills/travel-companion
```

Start the browser the skill talks to and check the skill registration:

```bash
openclaw browser start
openclaw skills info travel-companion
```

Emailing an itinerary needs AgentMail. Set `AGENTMAIL_API_KEY` in the environment (get a key at agentmail.to); the skill's `references/agentmail.md` documents the `POST https://api.agentmail.to/v1/messages` call with a Bearer header.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| travel-companion | 295 | Plan trips: search flights and hotels on Expedia, discover destinations via TikTok, Instagram and Google Maps, check weather and email itineraries. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Trip planning is a research task spread across sites with no shared API: trend tips on TikTok, local events on Instagram and Eventbrite, attractions on Google Maps, flights and hotels on Expedia. Travel Companion encodes the URL patterns and a repeatable navigate, wait and snapshot workflow for each, then compiles one summary instead of a pile of tabs.

Its output contract is explicit: weather summary, TikTok and Instagram highlights, Eventbrite events, attractions with addresses, cost estimates, and an offer to email the itinerary. That structure makes the result easy to review and hand to a person.

The catch is the runtime. The skill calls the browser tool with `profile: "openclaw"`, an OpenClaw-specific configuration, and files an AgentMail email. On another agent runtime, swap in its equivalent browser tool and expect to adapt the tool call shape.

## Usage

| You say | What happens |
|---|---|
| "What's fun in DC on Friday?" | Searches TikTok, Instagram and Eventbrite for Friday events in DC and summarizes the top options. |
| "Plan a weekend in Miami under $500" | Checks Expedia flights and hotels, Instagram beach spots and TikTok food tips, then builds a two-day itinerary. |
| "Find me a hotel near the convention center" | Browses Expedia and Google Maps for options and returns costs and addresses. |
| "What's the weather going to be?" | Looks up the destination forecast and adds it to the trip summary. |
| "Email me this itinerary" | Sends the assembled plan through AgentMail using the API key from the environment. |
| "Where should I eat in Tokyo?" | Searches TikTok and Google Maps for food spots and lists them with addresses and costs. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/banjtheman/travel-companion-skill/main/skills/travel-companion/SKILL.md | head -12
```

Then check the skill registry and the browser the skill requires:

```bash
npx skills list -g
openclaw browser start
openclaw skills info travel-companion
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| travel-companion | Pass | Pass | Warn |

The sample covers 1 of 1 indexed listings. travel-companion carries Pass on the Gen Agent Trust Hub and Socket, and Warn on Snyk. The skill also reaches third-party sites in a live browser and sends email through AgentMail, so review the browser URLs and the send step before unattended use.

## Limitations

- Snapshot data, verified 2026-12-17: 295 combined installs across 1 indexed listing; 0 GitHub stars; no LICENSE file; last pushed 2026-01-30. Counts drift over time.
- The repository has no README; `skills/travel-companion/SKILL.md`, `references/browser.md`, `references/agentmail.md` and `OPENCLAW_SKILL_GUIDE.md` are the documentation.
- The browser instructions use `profile: "openclaw"` and the OpenClaw browser tool's action, wait and snapshot shape. Other agent runtimes will need the equivalent tool wired in.
- Itinerary email requires `AGENTMAIL_API_KEY` from agentmail.to; without the key the email step cannot run.
- The skill's own troubleshooting notes that Instagram can block access (fall back to TikTok and Eventbrite) and that the page may need a longer wait.
- With no LICENSE file, there is no explicit license grant for reuse; review before redistribution.

## Related

- [Travel Hacking Toolkit - Award Travel Setup](/hermes/skills/catalog/borski-travel-hacking-toolkit-setup)
- [Flight Search - Google Flights Agent Skill Setup](/hermes/skills/catalog/skillhq-flight-search-setup)
- [Dev Browser - Browser Automation for Coding Agents Setup](/hermes/skills/catalog/sawyerhood-dev-browser-setup)
- [Steel Skills - Cloud Browser Agent Setup](/hermes/skills/catalog/steel-dev-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for the destination and dates up front; the skill's first step is to confirm destination, dates, budget and interests.
- Use Eventbrite for date-specific events and TikTok or Instagram for evergreen tips.
- Increase the wait time when a page loads slowly; the skill's troubleshooting suggests 5000ms or more.
- Have the email address ready before the itinerary is built so the offer to send can complete in the same session.
- Keep the browser session logged in for sites that block anonymous access, then retry.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
