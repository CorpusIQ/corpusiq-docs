---
title: "Johnny.Decimal Skills - Setup Guide"
description: "johnnydecimal/skills: 0.3K combined installs across 2 listings; agent skills for reading and writing your Johnny.Decimal index and filing files."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/johnnydecimal-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "johnny decimal", "filing", "knowledge organization"]
---

# Johnny.Decimal Skills - Setup Guide

**Source:** [johnnydecimal/skills](https://www.skills.sh/johnnydecimal/skills) via skills.sh - 0.3K combined installs across 2 indexed listings; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 24 stars, MIT license, `main` branch, last pushed 2026-11-28, two skills under `skills/<name>/SKILL.md` with an `agents/openai.yaml` each plus a `.claude-plugin` manifest, 11 files.
**Category:** Personal knowledge organization (Johnny.Decimal filing and index management)
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

johnnydecimal/skills gives an agent read and write access to your Johnny.Decimal system: the jdex skill works your index, and the johnnydecimal skill is reference material the first skill loads. Two routes exist (files you own, or a read-only Claude Code plugin), and both skills get their Johnny.Decimal knowledge from the MCP server rather than a bundled copy.

The jdex skill finds files, looks up IDs, traces how things work, and writes notes, while leaning on the JD CLI for new IDs and file moves. It works on one ID at a time and will not guess which one you mean.

## Installation

Pick one route; running both gives you every skill twice. The files-you-own route:

```bash
npx skills add johnnydecimal/skills
```

Update later with `npx skills update`. As a read-only Claude Code plugin, run `claude plugin marketplace add johnnydecimal/skills` then `claude plugin install johnnydecimal-skills@johnnydecimal`.

Before use, tell the skills where your system is with a config file at ~/.config/johnnydecimal/config.json, and connect the MCP server:

```bash
claude mcp add --transport http jd https://johnnydecimal.com/mcp
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| jdex | 160 | Read and write the user's JDex: find files, look up IDs, trace how things work, file or rename documents and answer factual questions about their own information. |
| johnnydecimal | 154 | Reference material on how the Johnny.Decimal system works; loaded by jdex, not invoked directly. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Personal knowledge systems fail when they drift out of date. A jdex skill turns your Johnny.Decimal index into something an agent can actually query, so a Hermes agent answers "where does X money go" from your index instead of a guess. The one-ID-at-a-time rule keeps filing deterministic: the skill never guesses which ID you mean, and never deletes a file. Notes land in the agent's own AC.05 area, so standing instructions persist across sessions. Reference material is loaded rather than duplicated, so the skill stays current with the published Johnny.Decimal rules.

## Usage

| You say | What happens |
|---|---|
| "Read my jdex and catch up" | Loads jdex, reads your index and summarizes what it finds. |
| "File this download" | Loads jdex, proposes a name and asks before filing it into the right ID. |
| "Where does X money go?" | Loads jdex and answers from your own index instead of guessing. |
| "Move my Downloads into the system" | Loads jdex and walks the move_in process; the JD CLI moves each file, the skill moves nothing. |
| "Name this file properly" | Loads jdex and proposes a name following your published naming rules. |
| "Set a standing rule for this area" | Loads jdex and writes it as an AC.05 note for that part of your system. |

## Verification

Confirm both skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/johnnydecimal/skills/main/skills/jdex/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/johnnydecimal/skills/main/skills/johnnydecimal/SKILL.md | head -12
```

Both return the frontmatter. The skills need the MCP server and a config file to do useful work.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| jdex | Pass | Pass | Warn |
| johnnydecimal | Pass | Pass | Pass |

The sample covers both indexed listings, with 5 Pass and 1 Warn across the three scanners. The single Warn cell lands on Snyk for jdex. The skills read and write your index through the JD CLI and MCP server, so connect only an account that owns the systems you want to change.

## Limitations

- Snapshot data, verified 2026-12-28: 314 combined installs across 2 indexed listings; 24 GitHub stars; MIT; last pushed 2026-11-28. Counts drift over time.
- The skills get their Johnny.Decimal knowledge from the MCP server rather than a local copy, so they need the server connected to stay current.
- Without the JD CLI, the jdex skill reads and writes notes but makes no new IDs and moves no files.
- The jdex skill works on one ID at a time and will not guess which one you mean.

## Related

- [QMD Skills - Local Markdown Search Engine Setup](/hermes/skills/catalog/tobi-qmd-setup)
- [Vibe Study Skills - Obsidian Study Notes Setup](/hermes/skills/catalog/szeyu-vibe-study-skills-setup)
- [Write Notes Like DeepSeek - Agent Decision Notes Setup](/hermes/skills/catalog/czm15053-write-notes-like-deepseek-setup)
- [Study Buddy - University Study Companion Skill Setup](/hermes/skills/catalog/liunian06-study-buddy-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Tell the skills where your system is with the config file first, or let `jd agent-setup` write it for you.
- Mark the usual system "default" and give each a sys identifier when you run more than one.
- Leave standing instructions as AC.05 notes so later sessions pick them up.
- Prefer the files-you-own route so you can edit the skills; the plugin route is read-only.
- Install the JD CLI if you want new IDs made or files moved.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
