---
title: "Browser Control - Local Browser Driver Setup"
description: "Setup guide for anomalyco/browser-control: 1.1K combined installs across 3 listings; control your Chromium browser with Playwright via a local relay."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/anomalyco-browser-control-setup/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "browser automation", "playwright", "chromium"]
---

# Browser Control - Setup Guide

**Source:** [anomalyco/browser-control](https://www.skills.sh/anomalyco/browser-control) via skills.sh - 1.1K combined installs across 3 indexed listings; first seen Dec 12, 2026 (Dec 12, 2026 morning sweep)

**GitHub:** 497 stars, MIT license, `main` branch, last pushed 2026-11-23, archived. The browser-control skill lives at skills/browser-control/SKILL.md; self-iteration and gauntlet live under .opencode/skills/. The repository also holds the browser extension source, a TypeScript client, and a Rust workspace (crates/bc-studio).

**Category:** Browser automation and local browser control for coding agents

**Quality Tier:** 🟡 Beta - 0 Fail cells and 2 Warn cells (both Snyk) across 3 sampled skills.

anomalyco/browser-control is a local browser driver for trusted coding agents: it lets an agent run Playwright against your existing Chromium-family browser, using your real profile, logged-in sessions and installed extensions, instead of launching a separate headless browser. The flow is agent or CLI to a local relay to a browser extension to your browser. The driver runs locally and contains no LLM.

The repository is archived, and its README states the project has moved to Browse (anomalyco/browse), installed with `npx @opencode/browse install`; browser-control is no longer maintained. The skills.sh listing still carries 1,121 installs for the browser-control skill.

## Installation

Install the packaged skill globally so it is available across projects:

```sh
npx skills add anomalyco/browser-control --skill browser-control -g
```

The skill teaches agents to inspect before acting, preserve session identity, handle human-only steps, and recover from browser failures. For CLI-driven agents, install the CLI:

```sh
npm install --global @opencode-ai/browser-control
```

This installs two commands: browser-control for CLI and skill-driven agents, and browser-control-mcp for MCP clients. Then load the included browser extension (shipped unpacked inside the package) from your browser's extensions page and pin the toolbar button. Verify the setup with `browser-control doctor` and `browser-control status`. Because the repository is archived, new work should prefer the successor: `npx @opencode/browse install`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| browser-control | 1,121 | Drive the user's existing Chromium browser with Playwright: inspect, automate and test a visible tab, continue authenticated workflows, handle 2FA, passkeys, CAPTCHAs and payments, and record or capture authenticated flows. |

The remaining 2 indexed listings range from 8 to 19 installs: self-iteration (19) dogfoods a project-owned tool and evaluates the agent experience; gauntlet (8) runs a navigation and capability gauntlet across live websites.

## Why This Matters for Hermes Agents

Browser automation for agents usually means launching a fresh headless browser, which loses every logged-in session, extension and cookie the user already has. Browser Control inverts that: the agent drives the browser the human already uses, so authenticated workflows, 2FA, passkeys and payments continue in place instead of being recreated. The primary interface is code, where an agent sends a Playwright snippet and receives the result, logs, warnings and a summary of what changed.

The skill teaches the operating workflow: inspect before acting, preserve session identity, hand off to a human for human-only steps, and recover from browser failures. Read-only sessions reject mouse and keyboard input for safe inspection, and recording plus network capture let an agent turn a demonstrated flow into an authenticated API client. For a Hermes agent doing anything that touches a logged-in site, this is a material upgrade over headless automation.

## Usage

| You say | What happens |
|---|---|
| "Open example.com and return the page title" | browser-control runs a Playwright snippet against your browser and returns the title and URL. |
| "Continue my logged-in GitHub workflow" | The agent adopts your existing tab into a session and continues with the same page and state. |
| "Fill out this checkout but pause for payment" | The skill calls handoff() so a human completes the payment or CAPTCHA, then the script waits and verifies. |
| "Inspect this page before touching it" | snapshot() returns a compact reading of the page with refs for the next action. |
| "Record my flow and turn it into an API client" | network start/stop captures authenticated exchanges and derives a direct client with redacted secrets. |
| "Run this in read-only mode" | A read-only session allows navigation, inspection and screenshots but rejects mouse and keyboard input. |

## Verification

Confirm the skills landed in the agent skills directory after install, and probe the SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/anomalyco/browser-control/main/skills/browser-control/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 12, 2026) - re-check the security pages on skills.sh before production use:

All 3 indexed skills were sampled. browser-control and gauntlet warn on Snyk; every other cell passes across the three scanners.

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| browser-control | Pass | Pass | Warn |
| self-iteration | Pass | Pass | Pass |
| gauntlet | Pass | Pass | Warn |

The sample covers 3 of the 3 indexed listings.

## Limitations

- Snapshot data, verified Dec 12, 2026: 1,148 combined installs across 3 indexed listings; 497 GitHub stars; MIT; last pushed 2026-11-23. Counts drift over time.
- The repository is archived; its README states the project moved to Browse (anomalyco/browse) and browser-control is no longer maintained. New installs point to `npx @opencode/browse install`.
- Browser Control is a driver, not an untrusted-code sandbox: it trusts the local agent code it executes, and the extension requires broad permissions including debugger and tabCapture.
- The extension ships unpacked; Chrome Web Store distribution was not available at snapshot time.
- self-iteration (19) and gauntlet (8) sit in the long tail and live under `.opencode/skills/`, serving the project's own dogfooding and reliability loops rather than end-user workflows.

## Related

- [Chrome DevTools MCP Skills](/hermes/skills/catalog/chrome-devtools-mcp-skills-setup)
- [Hermes Browser Extension for Chrome - Setup Guide](/hermes/skills/catalog/hermes-browser-extension-setup)
- [Browser-Use - AI-Powered Browser Automation](/hermes/skills/catalog/browser-use-automation-setup)
- [Mini Browser - Agent-First Browser CLI Setup](/hermes/skills/catalog/mini-browser-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run browser-control doctor and browser-control status after install; both are read-only and report a stopped relay without starting one.
- Inspect before acting: snapshot() is the compact default, and refs stay stable across same-document captures.
- Use handoff() for CAPTCHA, 2FA and payments, and verify the expected URL or element afterward.
- Use a read-only session when you only need to inspect or screenshot, so accidental input is rejected.
- Since the repository is archived, prefer the successor (npx @opencode/browse install) for new work.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
