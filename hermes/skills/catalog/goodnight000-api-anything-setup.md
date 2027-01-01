---
title: "API Anything - Website-to-API Data Access Setup"
description: "goodnight000/api-anything: 0.2K combined installs across 1 listing; turn any website into a self-healing API your agent can call."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/goodnight000-api-anything-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "website data", "api generation", "web scraping"]
---

# API Anything - Setup Guide

**Source:** [goodnight000/api-anything](https://www.skills.sh/goodnight000/api-anything) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 31, 2026 (evening sweep)
**GitHub:** 4,837 stars, MIT license, `main` branch, last pushed 2027-01-01, one skill at `skills/api-anything/SKILL.md` over a large TypeScript CLI and Python client, 1,117 files.
**Category:** Website-to-API data access for agents
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skill, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

goodnight000/api-anything is API Anything, a tool that learns the requests a website's own pages make and turns them into a callable API, returning JSON usually without opening a browser. It ships as a single skill plus a TypeScript CLI, an MCP server, and a Python client. skills.sh indexes one listing, api-anything, backed by `skills/api-anything/SKILL.md` on the `main` branch.

The package leans on a shared catalog of pre-taught reads (hundreds of bundled sites, from Google Maps and Amazon to Reddit and YouTube) and can learn a missing operation in one call using a local Chromium browser, then heal the read when the site changes. It is a large, active repository (4,837 stars, MIT license), so the skill is a thin entry point over a mature CLI rather than a self-contained package.

## Installation

The skill-only install via the skills.sh listing is:

```bash
npx skills add goodnight000/api-anything
```

`npx -y api-anything setup` installs the skill and the MCP server together and recognizes Claude Code, Codex, Cursor, Claude Desktop, Gemini CLI, OpenCode and VS Code, plus Hermes with `--agents hermes`.

In Claude Code, install the plugin with `/plugin marketplace add goodnight000/api-anything` then `/plugin install api-anything@api-anything`. To add the MCP server by hand in any client that can start a local server:

```json
{
  "mcpServers": {
    "api-anything": { "command": "npx", "args": ["-y", "api-anything", "mcp"] }
  }
}
```

From the command line, `claude mcp add` (Claude Code) or `codex mcp add` (Codex) points at the same `npx -y api-anything mcp` entry. If a desktop app cannot find `npx`, `npx -y api-anything mcp --print-config` prints an entry with absolute paths.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| api-anything | 151 | Get data from a website through its own requests instead of a browser or web search, from a shared catalog or by learning a missing operation in one call, and turn a site into an API. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

For a Hermes agent, the browser is the general but expensive tool: it can click through any page, but it is slow, flaky, and often blocked by consent walls, CAPTCHAs and login screens. API Anything is the complementary fast path for the reads an agent repeats. It captures the one request that carries the data, saves it with a blank, and replays only that request, so a Google Maps search comes back as a few kilobytes of JSON instead of 217 KB of page chrome, with no API key and no account.

The skill packages that capability so an agent can prefer it before reaching for a browser or a page fetch, and the CLI's learn and heal loop extends it: teach a new site with one example, and when a site changes and a read breaks, the tool re-learns the request and saves it only if it answers. Writes are off by default, calls run on the user's machine, and sign-ins stay local, so the safety model is explicit. The repository's benchmark shows the tradeoff: on already-learned sites it is faster than a browser, but a browser remains the right tool for a site it has never seen.

## Usage

| You say | What happens |
|---|---|
| "What does Goodreads rate this book?" | api-anything returns the rating from the site's own request as JSON, without opening a browser. |
| "Flights from SFO to Vancouver on April 15" | api-anything answers from the learned Google Flights read, returning the cheapest flights. |
| "Turn this website into an API" | api-anything learns the request that carries the data and saves a reusable operation. |
| "Keep this search and tell me only what is new" | api-anything runs the search on a schedule and returns just the changes. |
| "Find every open engineering job at these companies" | api-anything writes one short program for all the lookups and saves it as a reusable job. |
| "I am signed in to LinkedIn" | api-anything copies the site's cookies from the browser you name, without asking for a password. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/goodnight000/api-anything/main/skills/api-anything/SKILL.md | head -8
```

The skill directory also carries `references/authoring.md` and `references/writes.md`. The repository itself is large (1,117 files), so treat the skill as a thin wrapper over the CLI and read `INSTALL.md` for the agent-facing instructions before adopting it.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| api-anything | Pass | Pass | Warn |

The sample covers 1 of 1 indexed listing, with 2 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn sits on Snyk. The repository's own safety model is explicit: writes are off by default, calls run on the user's machine, and cookie files are encrypted when the system has a key store.

## Limitations

- Snapshot data, verified 2026-12-31: 151 combined installs across 1 indexed listing; 4,837 GitHub stars; MIT license; last pushed 2027-01-01. Counts drift over time.
- It knows only the reads someone taught it, and a read that works for others can fail in your country; some sites refuse plain HTTP or automated browsers, and it does not solve CAPTCHAs.
- A repair can fail, in which case the read has to be taught again.
- The skill is a thin entry point over a large CLI; the single indexed listing is a small fraction of the repository's capability surface.
- Read each site's terms; the user is responsible for how the results are used.

## Related

- [HasData Agent Skills - Web Data API Skills Setup](/hermes/skills/catalog/hasdata-agent-skills-setup)
- [OpenClaw Web Scraper - Playwright Search and Read Setup](/hermes/skills/catalog/liranudi-openclaw-web-scraper-setup)
- [Obscura - Headless Browser for AI Agents Setup](/hermes/skills/catalog/h4ckf0r0day-obscura-setup)
- [Ketch - Stateless Web Research CLI Setup](/hermes/skills/catalog/1broseidon-ketch-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer api-anything for reads the agent repeats, and reserve the browser for sites it has never seen; the benchmark shows the split clearly.
- Keep writes off (the default) until a workflow genuinely needs them, and review the write guards before enabling.
- Use `npx -y api-anything setup` and pick your agent, then restart it; the setup recognizes Hermes with `--agents hermes`.
- For sign-in-only sites, `npx -y api-anything login <site>` copies cookies from the browser you name; it never asks for a password.
- Read each site's terms before automating it, and remember calls run on your machine over your network.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
