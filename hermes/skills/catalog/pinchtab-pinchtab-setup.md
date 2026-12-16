---
title: "PinchTab - Browser Automation Bridge and Orchestrator Setup"
description: "pinchtab/pinchtab: 1.0K combined installs across 6 listings; browser automation bridge with stealth injection and dashboard."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pinchtab-pinchtab-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "browser automation", "chrome", "web scraping"]
---

# PinchTab - Setup Guide

**Source:** [pinchtab/pinchtab](https://www.skills.sh/pinchtab/pinchtab) via skills.sh - 1.0K combined installs across 6 indexed listings; first seen Dec 15, 2026 (evening sweep)
**GitHub:** 10,652 stars, MIT license, `main` branch, last pushed 2026-12-13, single Go binary with skill directories under `skills/` plus duplicate copies under `plugins/grok/skills/` and an `plugins/openclaw/` agent plugin.
**Category:** Browser automation / multi-instance Chrome control
**Quality Tier:** 🟡 Yellow. 6 of 6 sampled skills, 3 scanners each: 14 Pass, 4 Warn, 0 Fail.

`pinchtab/pinchtab` is a standalone HTTP server that gives AI agents direct control over Chrome, installed as a user-level daemon and driven through a CLI, an HTTP API, or an MCP server. The skills.sh listing groups six indexed skills around that control plane: the main automation skill plus developer, optimization, MCP, stealth-score, and cold-start companions.

The main skill drives token-efficient browser work through stable accessibility refs such as `e5` and `e12`, with headed or headless profiles, multi-instance isolation, a real-time dashboard, and optional CloakBrowser drop-in support for sites that fingerprint stock Chromium. The optimization and stealth-score skills are internal benchmarking tooling rather than general authoring: they run blind subagents against the engine and sweep bot-detection and fingerprint sites.

## Installation

The README installs a single ~30MB binary that ships the `pinchtab` agent skill:

```bash
curl -fsSL https://pinchtab.com/install.sh | bash
pinchtab daemon install
```

Homebrew and npm are alternates:

```bash
brew install pinchtab/tap/pinchtab
npm install -g pinchtab
```

The npm package copies the `pinchtab` skill into every agent home it detects on install and upgrade. Manage the shipped copy with:

```bash
pinchtab skill status
pinchtab skill update
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pinchtab | 908 | Browser automation through PinchTab: open sites, inspect interactive elements, click through flows, fill forms, scrape page text, reuse a dedicated automation profile with approval, export screenshots or PDFs, manage multiple instances, and fall back to the HTTP API. |
| pinchtab-dev | 40 | Develop and contribute to the PinchTab project: work on source code, add features, fix bugs, run tests, and prepare PRs. |
| pinchtab-opt | 25 | Run the PinchTab optimization loop across chrome, cloak and ghost-chrome providers with blind subagents and per-provider setup tests. |
| pinchtab-mcp | 24 | Browser automation through the PinchTab MCP server connected to a remote browser instance: navigation, element interaction, data extraction, form filling, multi-step flows, and session management. |
| pinchtab-stealth-score | 16 | Run the stealth-score sweep against 15 bot-detection and fingerprint sites, comparing cloak vs chrome detection metrics. |
| pinchtab-coldstart | 8 | No counterpart in the current skills/ tree; the indexed listing has no matching skill directory. |

No indexed listings fall below the threshold; all 6 appear above.

## Why This Matters for Hermes Agents

PinchTab is server-first: install the daemon once, then every agent tool reuses the same background browser control plane instead of launching its own. That is the difference between a browser runtime an agent drives and a browser runtime it shares.

The token economics are the headline for builder teams: text extraction lands around 800 tokens per page rather than raw HTML or screenshot payloads, and accessibility refs stay stable across filter, selector, and depth changes so an agent re-clicks `e5` reliably.

Multi-instance isolation means one agent can run several Chrome processes with separate profiles in parallel, and persistent profiles let a login survive across restarts. The default posture is local-first: the server binds to 127.0.0.1, sensitive endpoint families ship disabled, and IDPI restricts browsing to locally hosted sites until you explicitly expand it, which makes the security implications of browser automation legible before wider access is enabled.

## Usage

| You say | What happens |
|---|---|
| "Open example.com and extract the text" | `pinchtab nav` plus `pinchtab text` return page text at roughly 800 tokens per page. |
| "Log into my work profile and download the weekly report" | PinchTab selects the matching headed profile and performs the action. |
| "Click element e5 and fill e3 with the email" | `pinchtab click e5` and `pinchtab fill e3` act on stable accessibility refs. |
| "Audit example.com before the release" | `pinchtab audit` produces a report with console errors, broken assets, accessibility score, and screenshots. |
| "Compare production against staging" | `pinchtab compare` diffs the two sites and can fail a CI gate with --fail-on-diff. |
| "Install the skill into every detected agent" | `pinchtab skill update` copies the pinchtab skill into each agent home it detects. |

## Verification

Probe the skill files before installing. The main skill, four companions, and the README return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/pinchtab/pinchtab/main/skills/pinchtab/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/pinchtab/pinchtab/main/skills/pinchtab-dev/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/pinchtab/pinchtab/main/skills/pinchtab-mcp/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/pinchtab/pinchtab/main/skills/pinchtab-opt/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/pinchtab/pinchtab/main/skills/pinchtab-stealth-score/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/pinchtab/pinchtab/main/README.md | head -20
```

Five of the six skills have a SKILL.md under `skills/`. The pinchtab-coldstart listing has no counterpart there, so confirm any skill you need exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pinchtab | Pass | Warn | Warn |
| pinchtab-dev | Pass | Pass | Pass |
| pinchtab-opt | Pass | Pass | Pass |
| pinchtab-mcp | Pass | Pass | Warn |
| pinchtab-stealth-score | Pass | Pass | Warn |
| pinchtab-coldstart | Pass | Pass | Pass |

The sample covers 6 of 6 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 1,021 combined installs across 6 indexed listings; 10,652 GitHub stars; MIT; last pushed 2026-12-13. Counts drift over time.
- pinchtab-coldstart carries an install count but has no matching directory in the current skills/ tree, so the install index outruns the repo layout.
- Windows binaries are published but support is limited and best-effort; on Windows, prefer `pinchtab server` or `pinchtab bridge` over the daemon workflow.
- The default IDPI posture restricts browsing to locally hosted sites until you explicitly expand it.
- Remote and distributed deployments are advanced operator-managed setups, not a turnkey internet-facing browser service.
- pinchtab-opt and pinchtab-stealth-score are internal benchmarking tooling, not general-purpose authoring skills.

## Related

- [Browserbase Skills - Agent Browser Automation](/hermes/skills/catalog/browserbase-skills-setup)
- [Playwright Skill - Code-First Browser Automation Setup](/hermes/skills/catalog/playwright-skill-setup)
- [Dev Browser - Browser Automation for Coding Agents Setup](/hermes/skills/catalog/sawyerhood-dev-browser-setup)
- [Scrapfly Skills - Web Scraping Suite Setup](/hermes/skills/catalog/scrapfly-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the daemon once with `pinchtab daemon install` so agent tools reuse the same background control plane.
- On macOS, prefer a dedicated automation browser such as Chrome for Testing over your daily Chrome, and check `pinchtab doctor browsers` before driving it.
- Treat non-local deployments as explicit security work: keep high-risk endpoint families disabled and review docs/guides/security.md first.
- Use `pinchtab skill status` to detect a stale or hand-edited skill copy before trusting agent behavior.
- For CI release gates, `pinchtab compare` with --fail-on-diff turns visual drift into a failing build.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
