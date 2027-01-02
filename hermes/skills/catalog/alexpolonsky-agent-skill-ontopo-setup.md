---
title: "Ontopo Restaurant Search Skill - Setup Guide"
description: "alexpolonsky/agent-skill-ontopo: 0.2K combined installs across 1 listing; search Israeli restaurants and check availability across date ranges."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/alexpolonsky-agent-skill-ontopo-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "restaurant search", "booking", "travel"]
---

# Ontopo Restaurant Search Skill - Setup Guide

**Source:** [alexpolonsky/agent-skill-ontopo](https://www.skills.sh/alexpolonsky/agent-skill-ontopo) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 4 stars, MIT license, `main` branch, last pushed 2026-08-05, a single SKILL.md at the repo root with `scripts/` and `tests/`, 12 files.
**Category:** Restaurant search and table availability (Israeli restaurants, booking links)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

alexpolonsky/agent-skill-ontopo is a single Agent Skills format skill for searching Israeli restaurants, checking table availability across date ranges, viewing menus and getting direct booking links via Ontopo. It works with OpenClaw, Claude, Cursor and other compatible clients.

The skill addresses a specific gap: Ontopo's site makes you browse availability one day at a time, while this tool searches date ranges, multiple restaurants and patterns like "every Friday evening" in a single query before handing back a booking link.

## Installation

Via ClawHub:

```bash
clawdhub install ontopo
```

Via the skills CLI:

```bash
npx skills add alexpolonsky/agent-skill-ontopo
```

For a manual install, clone the repository into the host's skills directory (`~/.openclaw/skills/ontopo`, `~/.claude/skills/ontopo` or `~/.cursor/skills/ontopo`). The standalone CLI needs Python 3.9+ and httpx (`pip install httpx`).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ontopo | 196 | Search Israeli restaurants, check table availability across date ranges, view menus and get direct booking links. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Restaurant availability is a date-range problem, not a single-day lookup: the useful question is "any table for two this Friday or Saturday evening", which on Ontopo's site means clicking through each day and each restaurant by hand. This skill collapses that into one query and returns a booking link, which is exactly the kind of multi-step manual browse an agent should automate.

For a Hermes agent the value is the clean command surface: search, available, check, range, menu, info and url each map to one capability, with a JSON output mode and date/time shorthand (today, tomorrow, +N) that make the results easy to consume programmatically.

## Usage

| You say | What happens |
|---|---|
| "What restaurants are available for 4 people in Tel Aviv this Saturday at 8pm?" | Searches availability for the party size and time, then returns venues with open tables. |
| "Is Mashya available any night this weekend for 2?" | Checks the restaurant across the weekend's dates. |
| "Which Tel Aviv restaurants have tables for 6 this Friday or Saturday?" | Runs the range query and lists matching venues. |
| "Check if Taizu has anything this month on a weekday" | Checks a specific venue over a date range. |
| "Send me the booking link for that place" | Returns the direct booking URL for the chosen venue. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/alexpolonsky/agent-skill-ontopo/main/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and run `python3 scripts/ontopo-cli.py search "taizu"` to verify the CLI resolves venues.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ontopo | Pass | Pass | Pass |

The single indexed listing passes all three scanners (Gen Agent Trust Hub, Socket and Snyk) with no Warn or Fail cells.

## Limitations

- Snapshot data, verified 2027-01-02: 196 combined installs across 1 indexed listing; 4 GitHub stars; MIT; last pushed 2026-08-05. Counts drift over time.
- The tool generates booking links but does not place reservations; confirmation is manual.
- Availability data comes from Ontopo's own endpoints and may be delayed or inaccurate.
- The README prints the ClawHub install as `clawdhub install ontopo`; that spelling is carried as written.
- The tool is independent and not affiliated with or endorsed by Ontopo.

## Related

- [FlyAI Skill - Travel Search and Booking Setup](/hermes/skills/catalog/alibaba-flyai-flyai-skill-setup)
- [Travel Companion - Trip Planning Skill Setup](/hermes/skills/catalog/banjtheman-travel-companion-skill-setup)
- [Travel Hacking Toolkit - Award Travel Setup](/hermes/skills/catalog/borski-travel-hacking-toolkit-setup)
- [PriceWin Skills - Hotel Deal and Flight Search Setup](/hermes/skills/catalog/pricewin-skills-hub-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use `available <date> <time>` with `--party-size` for the common "table for N at a time" query.
- Pass `--json` to get structured output an agent can filter and rank.
- Use the `range` command for a venue across several days instead of repeated single-day checks.
- Ask for recurring checks ("every Sunday morning") to catch tables that open up later.
- Generate the booking link with `url <venue>` and let the user confirm the reservation themselves.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
