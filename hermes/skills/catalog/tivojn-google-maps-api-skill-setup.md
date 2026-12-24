---
title: "Google Maps API Skill - CLI Client Setup"
description: "tivojn/google-maps-api-skill: 0.4K combined installs across 1 listing; a zero-dependency Python client for 20+ Google Maps APIs with HTML output."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tivojn-google-maps-api-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "google maps", "geocoding", "cli"]
---

# Google Maps API Skill - Setup Guide

**Source:** [tivojn/google-maps-api-skill](https://www.skills.sh/tivojn/google-maps-api-skill) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 7 stars, no LICENSE file (README states MIT), `main` branch, last pushed 2026-02-16, a single SKILL.md at the root with scripts/gmaps.py and an example HTML page, 7 files.
**Category:** Location and mapping APIs (a CLI client for 20+ Google Maps Platform REST APIs with interactive HTML output)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 1 Warn, 1 Fail.

tivojn/google-maps-api-skill is a complete CLI client for over 20 Google Maps Platform REST APIs, built as a Claude Code skill with no external dependencies (Python standard library only). It covers geocoding, directions, Places search, weather, air quality, pollen, solar, elevation, Street View, address validation and more from a single gmaps.py script.

Beyond raw JSON, the skill can generate interactive HTML pages with maps, routes, dashboards and Street View panoramas in a Warm Stone Sunrise theme, and it asks before generating HTML. It also ships production architecture guidance for multi-user API key handling.

## Installation

```bash
claude skill install tivojn/google-maps-api-skill
```

Then add the API key:

```bash
echo 'GOOGLE_MAPS_API_KEY=your_key_here' >> ~/.env
```

The README does not carry an npx skills add line; use `npx skills add tivojn/google-maps-api-skill` as the skills.sh listing command instead.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| google-maps-api | 409 | Drive 20+ Google Maps Platform REST APIs from one Python CLI, with interactive HTML output and API-key guidance. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A single gmaps.py covering 20+ APIs means an agent does not need a different client library per Google Maps service. The stdlib-only constraint matters for portability: the skill runs anywhere Python does, without installing SDKs.

The guided API enablement and the key-security docs handle the two things that break location work in practice: a disabled API and a leaked key. The skill detects an API that is not enabled and offers to walk you through enabling it, and the .env is gitignored so keys stay local.

## Usage

| You say | What happens |
|---|---|
| "What's the weather in Tokyo?" | Runs the weather command against the Tokyo coordinates. |
| "Find the best pizza near Times Square" | Runs a Places text search and returns nearby results. |
| "How do I drive from LA to San Francisco?" | Returns directions with a chosen travel mode such as transit. |
| "Is this address valid?" | Runs validate-address against the address validation API. |
| "Can I put solar panels on this roof?" | Runs the solar command for the address coordinates. |
| "Show me a map of that route" | Generates an interactive HTML page (after asking) with the route drawn. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/tivojn/google-maps-api-skill/main/SKILL.md | head -20
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| google-maps-api | Pass | Fail | Warn |

The single indexed listing was sampled: Gen Agent Trust Hub Pass, Socket Fail, Snyk Warn (1 Pass, 1 Warn, 1 Fail). The Socket Fail and Snyk Warn are worth reviewing on the skills.sh security page before production use.

## Limitations

- Snapshot data, verified 2026-12-24: 409 combined installs across 1 indexed listing; 7 GitHub stars; no LICENSE file; last pushed 2026-02-16. Counts drift over time.
- The repo has no LICENSE file in the tree, but the README states MIT; treat the README as the intended license and confirm before reuse.
- Most APIs charge per request (with a $200 monthly free credit); the skill does not manage billing.
- The key is embedded in generated HTML pages for personal use; multi-user apps need the two-key backend proxy setup described in SKILL.md.
- The repo has not been pushed since February 2026, so it may lag newer Google Maps API changes.

## Related

- [Debug Skill - Interactive Debugger for Coding Agents](/hermes/skills/catalog/almogbaku-debug-skill-setup)
- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)
- [Claude Ads - Paid Media Skill Suite Setup](/hermes/skills/catalog/claude-ads-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the API key in ~/.env and never commit it; the .env is gitignored by design.
- Enable only the APIs you use in the Google Cloud console; the skill detects and walks you through missing ones.
- Ask for HTML output only when a visual result helps, since the skill always asks first.
- Use the production architecture section of SKILL.md before deploying anything multi-user.
- Watch the $200 monthly free credit; heavy polling can burn through it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
