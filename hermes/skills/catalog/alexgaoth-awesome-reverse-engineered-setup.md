---
title: "Awesome Reverse-Engineered - RE Tool Search Setup"
description: "alexgaoth/awesome-reverse-engineered: 0.4K combined installs across 1 listing; a searchable 17,000+ index of reverse-engineered open-source tools."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/alexgaoth-awesome-reverse-engineered-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "reverse engineering", "mcp", "discovery"]
---

# Awesome Reverse-Engineered - Setup Guide

**Source:** [alexgaoth/awesome-reverse-engineered](https://www.skills.sh/alexgaoth/awesome-reverse-engineered) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 1,969 stars, MIT license, `main` branch, last pushed 2026-12-25, one skill under `plugin/skills/find-reverse-engineered/`, 456 files.
**Category:** Reverse engineering discovery (index of open-source tools for closed apps, APIs, devices and file formats)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

alexgaoth/awesome-reverse-engineered is a curated index of 17,000+ open-source tools built by reverse engineering closed apps, APIs, devices, protocols, file formats, games and AI products, refreshed nightly. It ships a search site, one agent skill and an MCP server so an agent can answer "does this already exist?" before anyone starts reverse engineering from scratch.

The find-reverse-engineered skill searches the index by product, vendor or protocol, ranks results by stars, language, license and activity, reads the README and picks the right tool. The index is deliberately scoped to interoperability, preservation and research, and leaves out exploits, jailbreaks, DRM removal and credential tools.

## Installation

Install the agent skill with the skills CLI:

```bash
npx skills add alexgaoth/awesome-reverse-engineered
```

As a Claude Code plugin, run `/plugin install reverse-engineered --marketplace alexgaoth/awesome-reverse-engineered`. An MCP server is also available: add it with `claude mcp add reverse-engineered` and point it at `uvx --from "git+https://github.com/alexgaoth/awesome-reverse-engineered#subdirectory=mcp" reverse-engineered-mcp` (works for Claude Desktop, Cursor or any MCP client). For any agent or shell, the search script is one Python file: fetch `plugin/skills/find-reverse-engineered/scripts/re_index.py` and run `python3 re_index.py search tuya local`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| find-reverse-engineered | 363 | Search a curated 17,000+ index of reverse-engineered tools for closed apps, APIs, devices and file formats. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Reverse engineering has a first-order rule: search before you build, because the app, API, device or file format you are about to open has usually been done already and the work sits in a repo nobody links to. A Hermes agent given "talk to my Tuya plug locally" or "read this .psd file" can use find-reverse-engineered to locate a maintained open-source client instead of drafting a spec from nothing. Because the index ranks by stars, license, activity and health, the agent picks a live project rather than an abandoned gist. The same index is reachable three ways: the skill, an MCP server, and a single-file Python script, so it works across Claude Code, Cursor and plain shells.

## Usage

| You say | What happens |
|---|---|
| "Is there a tool to control my Tuya plug locally?" | Searches the index by product and returns ranked matches with stars, license and activity. |
| "Read this .psd file without Photoshop" | Finds a file-format parser or library from the file-formats category. |
| "Unofficial client for this chat app" | Locates a third-party or alternative client for the app. |
| "What reverse-engineers the Bambu printer protocol?" | Finds the vendor entry and links the matching project. |
| "Clone the tool I just found" | Runs `re_index.py clone` to shallow-clone the repo into a vendor directory. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/alexgaoth/awesome-reverse-engineered/main/plugin/skills/find-reverse-engineered/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| find-reverse-engineered | Pass | Pass | Warn |

The single sampled listing, find-reverse-engineered, carries 2 Pass and 1 Warn across the three scanners; the Warn is under Snyk and there are no Fail cells. The index links out to third-party projects, each with its own license and health, so review each project before depending on it.

## Limitations

- Snapshot data, verified 2026-12-25: 363 combined installs across 1 indexed listing; 1,969 GitHub stars; MIT; last pushed 2026-12-25. Counts drift over time.
- The index links third-party projects with their own licenses and health; unofficial clients can break a service's terms of use, so use them with your own accounts and data.
- Repository metadata reports MIT, and the README licenses the code as MIT and the list data as CC0 1.0.
- Only 1 of 1 listings was sampled, so the security picture is thin.
- The data refreshes nightly, so index counts and project health drift day to day.

## Related

- [belt CLI - Cloud Platform Control for Agents](/hermes/skills/catalog/belt-cli-setup)
- [leanrea - Reverse Engineering with Plain CLI Tools](/hermes/skills/catalog/leanrea-setup)
- [Awesome AI Agent Skills - 103-Skill Agent Library](/hermes/skills/catalog/awesome-ai-agent-skills-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Search by product, vendor or protocol, not by vague feature words; the index is keyed on what was reverse engineered.
- Check project health before depending on one: unofficial APIs break when the vendor changes their side.
- Keep the one-file `re_index.py` fallback in reach for agents without a skills runtime.
- Scope matters: the index excludes exploits, jailbreaks, DRM removal and credential tools, so do not expect those.
- Re-run the search before a long project; the index refreshes nightly.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
