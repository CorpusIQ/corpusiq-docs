---
title: "Camoufox CLI - Anti-Detect Browser Automation Setup"
description: "bin-huang/camoufox-cli: 955 combined installs across 1 listing; anti-detect browser CLI and skill for AI agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bin-huang-camoufox-cli-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "browser automation", "anti-detect", "web scraping"]
---

# Camoufox CLI - Setup Guide

**Source:** [bin-huang/camoufox-cli](https://www.skills.sh/bin-huang/camoufox-cli) via skills.sh - 1.0K combined installs across 1 indexed listing; first seen Dec 15, 2026 (evening sweep)
**GitHub:** 369 stars, MIT license, main branch, last pushed 2026-11-10, skill at skills/camoufox-cli/SKILL.md with the CLI split across Python (src/camoufox_cli/) and Node (js/) implementations.
**Category:** Browser automation / anti-detect tooling
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

camoufox-cli is an anti-detect browser CLI and agent skill powered by Camoufox, which patches browser fingerprint leaks at the C++ level so a headless Firefox looks like a normal install. Playwright and Puppeteer leak that they are automated through headless flags, canvas and WebGL fingerprints, missing fonts, and screen metrics; Camoufox patches those.

It works with OpenClaw, Claude Code, Cursor, Codex, and any agent that can run shell commands. The CLI sends JSON commands to a long-running daemon over a Unix socket, keeping a ref registry between commands so the agent can target elements by reference.

## Installation

Install manually via npm (Node.js 20.10+) or pipx, then download the browser:

```bash
npm install -g camoufox-cli
camoufox-cli install
```

```bash
pipx install camoufox-cli
camoufox-cli install
```

On Linux, install system dependencies with camoufox-cli install --with-deps. Add the agent skill with npx skills add Bin-Huang/camoufox-cli. The skill is a short entry file that tells the agent to run camoufox-cli skill, which prints the usage guide for the installed CLI version.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| camoufox-cli | 955 | Anti-detect browser automation: navigate pages, fill forms, click buttons, take screenshots, and extract data on sites with bot detection, CAPTCHAs, or anti-bot blocks. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A Hermes agent that needs to reach a login-walled or bot-protected page usually has two options: drive a headless browser that gets blocked, or hand the task to a human. camoufox-cli adds a third: a fingerprint-spoofing browser the agent can steer through plain shell commands.

The accessibility-tree snapshot with @ref targeting is the important ergonomic. The agent gets a stable list of interactive elements, clicks by reference, and never has to generate fragile CSS selectors or coordinate math. Sessions and named tabs give isolated identities or cheap parallelism under one identity.

Fingerprint spoofing is only one layer. Detection that keys on IP reputation, request rate, or behavior still applies, which is why the tool pairs proxy support with persistent identities and sane pacing.

## Usage

| You say | What happens |
|---|---|
| "Open this page that blocks bots" | camoufox-cli open <url> launches the browser and navigates through Camoufox. |
| "Click the More information link" | snapshot -i lists interactive elements with @ref, then click @e3 targets the element. |
| "Fill and submit this form" | fill @e3 "text" clears and types into the input, then click submits. |
| "Take a full-page screenshot" | screenshot --full page.png captures the page to a file. |
| "Use a proxy for this session" | --proxy sets the proxy, with automatic GeoIP spoofing unless --no-geoip is set. |
| "Keep the same fingerprint across launches" | --persistent freezes fingerprint, OS, and canvas/font seeds on first launch. |
| "Run two agents in one browser" | --tab names isolate pages under one fingerprint and login state. |

## Verification

Probe the README and the skill file before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Bin-Huang/camoufox-cli/main/README.md | head -20
curl -fsSL https://raw.githubusercontent.com/Bin-Huang/camoufox-cli/main/skills/camoufox-cli/SKILL.md | head -12
```

The skill is a single entry file at skills/camoufox-cli/SKILL.md. After install, confirm the CLI is on PATH with camoufox-cli --version, then camoufox-cli skill to print the version-matched usage guide.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| camoufox-cli | Pass | Warn | Warn |

The sample covers 1 of 1 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 955 combined installs across 1 indexed listing; 369 GitHub stars; MIT; last pushed 2026-11-10. Counts drift over time.
- Fingerprint spoofing does not defeat detection keyed on IP reputation, request rate, or behavior; pair it with a proxy and sane pacing.
- The skill is a short entry file that defers to the installed CLI's own guide, so its value depends on the CLI being installed and current.
- Two scanners return Warn for the single listing, so review the security pages before production use.
- Tab names are not uniqueness-enforced; each agent must choose a unique task slug to avoid collisions.

## Related

- [Scrapling - Web Scraping Framework Skill](/hermes/skills/catalog/scrapling-setup)
- [Playwright Skill - Code-First Browser Automation Setup](/hermes/skills/catalog/playwright-skill-setup)
- [Browserbase Skills - Agent Browser Automation](/hermes/skills/catalog/browserbase-skills-setup)
- [Dev Browser - Browser Automation for Coding Agents Setup](/hermes/skills/catalog/sawyerhood-dev-browser-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Set per-session proxies in ~/.camoufox-cli/config.json instead of repeating flags on every call.
- Use --persistent for sites that must see the same device on every visit; reset an identity by deleting its profile directory.
- Pair --proxy with --no-geoip only when you need to keep real geolocation.
- Snapshot and screenshot first before clicking anything on a live account.
- Prefer named tabs for parallel work under one identity, and separate sessions for isolated identities.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
