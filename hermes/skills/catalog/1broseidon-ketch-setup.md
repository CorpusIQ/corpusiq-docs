---
title: "Ketch - Stateless Web Research CLI Setup"
description: "1broseidon/ketch: 0.3K combined installs across 1 listing; a stateless CLI for web search, code search, docs and scraping built for AI agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/1broseidon-ketch-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "web search", "scraping", "cli", "research"]
---

# Ketch - Setup Guide

**Source:** [1broseidon/ketch](https://www.skills.sh/1broseidon/ketch) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 790 stars, MIT license, `main` branch, last pushed 2026-12-12, one skill at `skills/ketch/SKILL.md` plus a Go CLI source tree, an `npm/` wrapper and an optional `mcp/` server (964 files).
**Category:** Web research / search and scraping CLI
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

Ketch is a fast, stateless CLI for web search, code search, library docs and scraping: one binary, no daemon, no API server to run. It collapses several provider SDKs into three research surfaces (search, code, docs) plus scrape, crawl and extract, with structured `--json` output everywhere and documented exit codes for scripted control flow.

It is built for two audiences at once: humans who want a fast terminal tool, and AI agents who want predictable output. Web search works with zero configuration through keyless providers, code search greps real OSS source, and docs answers questions from documentation with no API key. The bundled skill routes a question across these surfaces and keeps every fetch inside a token budget.

## Installation

The README installs the binary, not via `npx skills`; the skills.sh listing command is:

```bash
npx skills add 1broseidon/ketch
```

Install the binary (macOS and Linux):

```bash
curl -fsSL https://ketch.run/install | sh
```

Other paths from the README:

```bash
brew install ketch
winget install 1broseidon.ketch
npm install -g ketch-cli
go install github.com/1broseidon/ketch@latest
```

The repo is also a Claude Code plugin marketplace that wires up the MCP server and the bundled skill in one step: add the marketplace `1broseidon/ketch` and install the `ketch@ketch` plugin. The plugin registers the MCP server (via `ketch mcp serve`) and installs the research skill, but does not bundle the binary, so `ketch` v0.10.0 or newer must be on your `PATH` first.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ketch | 331 | Routing research across search, code, docs, scrape and crawl, with cited syntheses and token budgets. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Most agent research tooling means wiring up several provider SDKs, each with its own auth and response shape. Ketch replaces that with one binary and one configuration call, so an agent can inspect active backends with `ketch config` instead of probing environment variables and gluing SDKs together.

The agent-facing design is unusually disciplined. Every command takes `--json`, exit codes map to stable meanings (bad input, not found, upstream failure, missing precondition, cancelled), and tool errors carry those codes as stable message prefixes the agent can route on. That turns error handling from string-matching into control flow.

The bundled skill adds the layer a model needs: it routes a question to the right surface, keeps fetches inside a token budget, and produces cited syntheses rather than raw dumps. Combined with the keyless defaults, it is one of the few research tools an agent can start using immediately with no API key.

## Usage

| You say | What happens |
|---|---|
| "Research the current state of vector databases" | ketch search runs keyless web search, optionally scraping full content per result. |
| "Find real OSS examples of this API call" | ketch code greps public repos with repo and line context. |
| "What do the docs say about this parameter?" | ketch docs reads the first readable document a web search returns, sections verbatim. |
| "Scrape this page to clean markdown" | ketch scrape fetches the URL and extracts structured markdown. |
| "Crawl this site and track status" | ketch crawl walks the site, with background execution and status tracking. |
| "Bookmark sources for this project" | ketch tag groups sources under a project tag for later retrieval. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/1broseidon/ketch/main/skills/ketch/SKILL.md | head -12
```

After installing the binary, run `ketch version` to confirm it is on your `PATH`, then `ketch config` to see the active backends as JSON. The default `auto` search chain needs no key; add one for Brave, Tavily or another provider to lift rate limits.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ketch | Pass | Pass | Fail |

The sample covers 1 of 1 indexed listings. Ketch passes the Gen Agent Trust Hub and Socket but carries a Snyk Fail. The binary makes network requests to the providers you configure and runs headless Chrome for JS-rendered pages, so review it before use; it collects no data and has no telemetry.

## Limitations

- Snapshot data, verified 2026-12-19: 331 combined installs across 1 indexed listing; 790 GitHub stars; MIT license; last pushed 2026-12-12. Counts drift over time.
- The single indexed listing carries a Snyk Fail, so review the binary before using it in production.
- Keyless search providers are rate-limited; setting an API key (or a self-hosted SearXNG or Degoog instance) is how you get a specific provider and higher limits.
- Scraped content is third-party data; the skill treats fetched strings as data rather than instructions, and you should apply the same rule.
- The plugin does not bundle the binary, so `ketch` must be installed and on `PATH` before the plugin or skill is useful.

## Related

- [Agent Slack Skills - Slack Automation CLI for AI Agents](/hermes/skills/catalog/agent-slack-skills-setup)
- [Bailian CLI - Alibaba Model Studio Agent Skills Setup](/hermes/skills/catalog/modelstudio-cli-setup)
- [Stitch Skills - Google Design-to-Code Pipeline](/hermes/skills/catalog/stitch-skills-setup)
- [ATXP CLI - Web Agent OAuth and Payments Setup](/hermes/skills/catalog/atxp-cli-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with the keyless `auto` chain for web search; it needs no key and reports which provider served in the `backend:` field.
- Use `--multi` to federate across backends and rank-fuse, or `--random` to spread rate limits.
- Treat exit codes as control flow: 2 is bad input, 4 is upstream failure, 5 is a missing precondition like no API key.
- Point an agent's system prompt at the ketch command set once, and let the operator configure backends; the agent never needs to know which provider is behind `ketch search`.
- For agents that speak MCP instead of shelling out, run `ketch mcp serve` to expose the same surfaces as MCP tools over stdio.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
