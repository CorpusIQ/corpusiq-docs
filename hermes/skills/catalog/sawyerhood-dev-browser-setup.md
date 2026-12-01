---
title: "Dev Browser - Browser Automation for Coding Agents Setup"
description: "sawyerhood/dev-browser: 2.6K combined installs. Browser automation for coding agents via the dev-browser CLI with persistent named pages."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sawyerhood-dev-browser-setup/"
robots: "index,follow"
last_updated: "2026-11-30"
tags: ["hermes skill", "agent skill", "skill setup", "browser automation", "puppeteer", "chrome automation"]
---

# Dev Browser - Setup Guide

**Source:** [sawyerhood/dev-browser](https://www.skills.sh/sawyerhood/dev-browser) via skills.sh - 2.6K combined installs across 1 indexed listing; first seen 2026-11-30 (Nov 30 evening sweep)

**GitHub:** [sawyerhood/dev-browser](https://github.com/sawyerhood/dev-browser), 6,764 stars, MIT license, branch main, last pushed 2026-11-03, not archived. The skill lives in skills/dev-browser/SKILL.md at the repo root.

**Category:** Browser Automation - agent browser control via the dev-browser CLI

**Quality Tier:** 🟡 the single sampled listing passes Gen Agent Trust Hub and Socket, while warning on Snyk.

dev-browser is a browser automation tool from Do Browser that gives coding agents control of Chrome through short JavaScript scripts. The browser stays open between calls, so an agent can navigate, inspect, act and verify without starting over each time. It ships as a single skill plus a CLI: the skill teaches the agent to use the dev-browser CLI, and the CLI runs a warm daemon that drives real Puppeteer pages.

The headline features are persistent named pages that carry state across scripts, compact accessibility-tree snapshots that give the agent readable output with stable element refs, real Puppeteer Page objects plus a small set of agent-focused helpers, and launch-or-attach so it can start an isolated Chrome profile or connect to a browser you already have open. The release binary bundles Bun and Puppeteer, so Node is not required after installation; macOS and glibc Linux are supported, Windows and musl Linux are not yet.

## Installation

```bash
npm install -g dev-browser
dev-browser install    # only needed if dev-browser cannot find Chrome
```

Agents that discover local skills can install the bundled skill explicitly:

```bash
dev-browser install-skill --codex   # ~/.codex/skills/dev-browser/SKILL.md
dev-browser install-skill --claude  # ~/.claude/skills/dev-browser/SKILL.md
dev-browser install-skill --agents  # ~/.agents/skills/dev-browser/SKILL.md
```

Run `dev-browser install-skill` without flags to update all three locations. Legacy Claude Code plugin installation is `/plugin marketplace add sawyerhood/dev-browser` followed by `/plugin install dev-browser@sawyerhood/dev-browser`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| dev-browser | 2,641 | Browser automation with persistent named pages via the dev-browser CLI |

No indexed listings fall below the threshold; the single listing appears above.

## Why This Matters for Hermes Agents

dev-browser is a clean, single-purpose model of a skill backed by a real CLI and daemon. The SKILL.md teaches the agent a small API, while the daemon keeps browser state warm across calls, so the look-act-verify loop runs in milliseconds on a warm daemon instead of re-launching Chrome every time. The accessibility-tree snapshot with stable element refs is a strong pattern for giving an agent a grounded, readable view of a live page rather than raw HTML, and the refs plug back into Puppeteer selectors so the agent can act on what it saw. It also shows how to split a skill's teaching surface from its runtime engine, how to keep cookies and login state on disk in a persistent profile, and how to scope file I/O to a restricted tmp directory. For Hermes agent builders the biggest lesson is the security note up front: a node:vm context gives each script fresh globals, but it is isolation, not a security boundary.

## Usage

| You say | What happens |
|---|---|
| "open the browser and go to example.com" | Launch a headless browser and navigate a named page |
| "fill out the form" | Fill fields through Puppeteer selectors or stable refs |
| "take a screenshot" | Capture a JPEG and return its path and pixel dimensions |
| "scrape the page" | Take an accessibility-tree snapshot for stable element refs |
| "log into the site" | Drive a login and keep the session in the persisted profile |
| "attach to my open Chrome" | Connect to an existing browser through the connect flag |

## Verification

After install, confirm the CLI and the skill directory landed:

```bash
dev-browser --help
ls ~/.agents/skills/dev-browser/
```

Review the SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/sawyerhood/dev-browser/main/skills/dev-browser/SKILL.md
```

The repo is a single TypeScript codebase with the skill at skills/dev-browser/SKILL.md, a bin/dev-browser.cjs CLI entry point, and an MCP server exposing dev_browser_run, dev_browser_pages, dev_browser_browsers, dev_browser_stop and dev_browser_help over the same warm daemon.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| dev-browser | Pass | Pass | Warn |

Each command runs in a fresh node:vm context inside the daemon, which keeps script globals separate but is not a security boundary. The README says only to add dev-browser to a Claude Code allow list where you trust the scripts being run.

## Limitations

- Snapshot data, verified 2026-11-30: 2,641 combined installs across 1 indexed listing; 6,764 GitHub stars; MIT license; last pushed 2026-11-03. Counts drift over time.
- Windows and musl Linux are not yet supported; the release binary targets macOS and glibc Linux.
- Snap-packaged Chromium cannot read the default ~/.dev-browser/v1 directory on Ubuntu; use `dev-browser install` or point DEV_BROWSER_CHROME at another Chrome binary.
- The node:vm context is isolation, not a security boundary, so treat any script you run as trusted.
- Scripts using the same named page can interleave; browser and page creation are serialized but concurrent scripts are allowed.
- Install counts are skills.sh metrics and may not reflect actual repository usage.

## Related

- [Agent Browser - Vercel Labs CLI for AI Agents Setup](/hermes/skills/catalog/agent-browser-setup)
- [Chrome DevTools MCP Skills - Browser Debugging & Automation Setup](/hermes/skills/catalog/chrome-devtools-mcp-skills-setup)
- [Midscene Skills - AI-Powered Visual Browser Automation Setup](/hermes/skills/catalog/midscene-skills-setup)
- [Browser-Use Automation - AI Browser for Anti-Bot Sites Setup](/hermes/skills/catalog/browser-use-automation-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Tell the agent to run `dev-browser --help` first; the built-in guide covers the current API and the preferred look-act-verify workflow.
- Run a bare `dev-browser install-skill` to update the skill in all three agent locations at once.
- Launched browsers close after 30 minutes idle by default; set DEV_BROWSER_IDLE_TIMEOUT or use the idle-timeout flag, and set it to 0 to keep a browser open until `dev-browser stop`.
- Attached browsers are never closed by idle cleanup, and credentials are redacted from logs and status output.
- Use `dev-browser migrate-from-doobie` to copy durable state when upgrading from the older doobie-based 0.2 line.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
