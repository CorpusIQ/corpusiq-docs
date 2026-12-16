---
title: "CamoFox Browser - Anti-Detection Browser Server Setup"
description: "redf0x1/camofox-browser: 860 combined installs across 5 listings; anti-detection browser server wrapping the Camoufox engine."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/redf0x1-camofox-browser-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "browser automation", "anti-detection", "web scraping"]
---

# CamoFox Browser - Setup Guide

**Source:** [redf0x1/camofox-browser](https://www.skills.sh/redf0x1/camofox-browser) via skills.sh - 0.9K combined installs across 5 indexed listings; first seen Dec 15, 2026 (evening sweep)
**GitHub:** 465 stars, MIT license, `main` branch, last pushed 2026-12-11, TypeScript REST API with skill directories under `skills/`.
**Category:** Anti-detection browser automation
**Quality Tier:** 🟡 Yellow. 5 of 5 sampled skills, 3 scanners each: 8 Pass, 7 Warn, 0 Fail.

`redf0x1/camofox-browser` is a TypeScript REST API wrapping the Camoufox stealth browser engine, a Firefox fork with C++ engine-level fingerprint spoofing rather than JavaScript injection. It ships five skills: the full-coverage camofox-browser reference, a CLI reference, a Reddit automation skill, a dogfood QA testing skill, and a Gemini image generation skill.

Anti-detection happens at the browser engine level, so it does not rely on the fragile JavaScript patches that Puppeteer, Playwright, and Selenium use. The server is language-agnostic over HTTP, supports multi-session isolation and persistent profiles, and is distinct from bin-huang/camoufox-cli, a separate project that should not be conflated with this one.

## Installation

From source, with Node.js 22+ (the browser engine installs during `npm install`):

```bash
git clone https://github.com/redf0x1/camofox-browser.git
cd camofox-browser
npm install
npm run build
npm start
```

The npm CLI auto-starts the server when needed:

```bash
npm install -g camofox-browser
camofox open https://example.com
```

Add the skills to an AI coding assistant:

```bash
npx skills add redf0x1/camofox-browser
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| camofox-browser | 284 | Anti-detection browser automation: stealth web browsing, undetectable scraping, fingerprint spoofing, proxy rotation, and privacy-focused browser automation. |
| camofox-cli | 195 | CLI reference for the 50+ camofox commands, terminal-based browser control, and quick command-syntax lookup. |
| reddit | 136 | Reddit automation with the CamoFox CLI: login, browse, post, comment, and reply with anti-detection. |
| dogfood | 125 | QA testing workflow for web apps with console capture, error detection, and Playwright tracing. |
| gemini-image | 120 | Automate image generation on Google Gemini using the CamoFox CLI. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Standard browser automation is easily detected by modern anti-bot systems, and JavaScript-level patches get bypassed quickly. A Hermes agent that needs to reach Cloudflare-gated or fingerprinting sites benefits from engine-level spoofing rather than a patchwork of injected scripts.

The REST API is the integration point: any language or agent can drive the browser over HTTP without a Playwright or Selenium binding, and accessibility snapshots annotated with stable `eN` element refs keep interaction precise and token-efficient.

Persistent per-user Firefox profiles mean cookies, localStorage, and IndexedDB survive across sessions, so a login done once stays logged in for later runs. The auth vault keeps credentials out of stdout with AES-256-GCM and Argon2id, so an agent can inject credentials into a tab without ever seeing the password.

For builder teams the layout is instructive: five skills under `skills/`, an OpenClaw plugin manifest at the repo root, and a companion CamoFox MCP server for Claude, Cursor, and VS Code integration.

## Usage

| You say | What happens |
|---|---|
| "Stealth scrape this site" | camofox-browser drives the engine with fingerprint spoofing and proxy rotation. |
| "What are the camofox commands?" | camofox-cli returns the CLI reference for terminal-based browser control. |
| "Post this to Reddit" | The reddit skill automates login, browsing, posting, commenting, and replying with anti-detection. |
| "Test this website for bugs" | dogfood runs systematic QA with console capture, error detection, and Playwright tracing. |
| "Generate an image with Gemini" | gemini-image automates image generation on gemini.google.com. |

## Verification

Probe the skills before installing. All five SKILL.md files and the README return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/redf0x1/camofox-browser/main/skills/camofox-browser/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/redf0x1/camofox-browser/main/skills/camofox-cli/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/redf0x1/camofox-browser/main/skills/reddit/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/redf0x1/camofox-browser/main/skills/dogfood/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/redf0x1/camofox-browser/main/skills/gemini-image/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/redf0x1/camofox-browser/main/README.md | head -20
```

Skills live at `skills/<name>/SKILL.md` with a `references/` folder per skill. Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| camofox-browser | Warn | Warn | Warn |
| camofox-cli | Pass | Pass | Pass |
| reddit | Pass | Warn | Warn |
| dogfood | Pass | Pass | Warn |
| gemini-image | Pass | Warn | Pass |

The sample covers 5 of 5 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 860 combined installs across 5 indexed listings; 465 GitHub stars; MIT; last pushed 2026-12-11. Counts drift over time.
- The project is in Preview: the API surface is not frozen, local state has no automatic migration, and downgrades may require clearing local state.
- It requires Node.js 22+ and significant memory for the browser and concurrent contexts.
- The Windows x64 contract is headless-only; headed and virtual display modes are Linux-only.
- It is distinct from bin-huang/camoufox-cli, a separate project with a similar name.
- The reddit and gemini-image skills automate third-party platforms, whose own policies may apply to automated use.

## Related

- [Scrapling - Web Scraping Framework Skill](/hermes/skills/catalog/scrapling-setup)
- [Playwright Skill - Code-First Browser Automation Setup](/hermes/skills/catalog/playwright-skill-setup)
- [Browserbase Skills - Agent Browser Automation](/hermes/skills/catalog/browserbase-skills-setup)
- [Dev Browser - Browser Automation for Coding Agents Setup](/hermes/skills/catalog/sawyerhood-dev-browser-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the API key set and CAMOFOX_HOST on loopback unless you intentionally expose the server, and re-check the Preview compatibility policy before upgrading.
- Use persistent profiles so a login done once survives across sessions and runs.
- Use the auth vault with --inject for credentials so the agent never sees the raw password.
- Prefer accessibility snapshots over screenshots for token-efficient, structured interaction.
- Symlink skills from the repo rather than copying SKILL.md files manually, so they stay up to date.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
