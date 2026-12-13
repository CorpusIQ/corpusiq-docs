---
title: "Steel Skills - Cloud Browser Agent Setup"
description: "Setup guide for steel-dev/skills: 3.0K combined installs across 5 listings; five skills for running, debugging and hardening Steel cloud browsers."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/steel-dev-skills/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "browser automation", "web scraping", "cloud browser"]
---

# Steel Skills - Setup Guide

**Source:** [steel-dev/skills](https://www.skills.sh/steel-dev/skills) via skills.sh - 3.0K combined installs across 5 indexed listings; first seen December 2026 (Dec 12, 2026 evening sweep)

**GitHub:** 5 stars, no license, `main` branch, last pushed 2026-12-09. Five skills at the repo root (`steel-browser`, `steel-developer`, `steel-session-debugging`, `steel-reliability`, `steel-skill-creator`), each with a SKILL.md, README, references and evals; `manifest.json` carries display metadata.

**Category:** Cloud browser automation and debugging (Steel cloud browser: live browsing, SDK code, session forensics, reliability, skill authoring)

**Quality Tier:** 🟠 Orange. 5 sampled skills, 3 scanners each: 10 Pass, 1 Warn, 4 Fail.

steel-dev/skills is the official skill suite for Steel cloud browsers, a live browser you drive through the Steel CLI. The five skills split the work cleanly: steel-browser runs live web tasks the agent should do now (JavaScript-rendered pages, forms, screenshots, PDFs, downloads, login and CAPTCHA flows), steel-developer writes reusable Steel SDK/API code, steel-session-debugging produces evidence-backed diagnosis of a failed session, steel-reliability handles bot detection, proxies, CAPTCHA, identity and logins, and steel-skill-creator turns a recurring browser workflow into a reusable skill. Each skill ships a SKILL.md, README, reference files and eval cases that graders check.

## Installation

```sh
npx skills add steel-dev/skills --list
npx skills add steel-dev/skills --skill steel-browser
npx skills add steel-dev/skills --skill steel-developer
npx skills add steel-dev/skills --skill steel-session-debugging
npx skills add steel-dev/skills --skill steel-reliability
npx skills add steel-dev/skills --skill steel-skill-creator
```

Install for a specific agent with `npx skills add steel-dev/skills --skill steel-browser -a claude-code -g`. Install skills in the environment where the agent's tools run; a local installation is not automatically available to a remote or containerized agent. If native skill discovery is unavailable, install project-locally with `steel skills install steel-browser --agent universal --yes` and read `.agents/skills/steel-browser/SKILL.md` directly.

On first use, confirm the client can load steel-browser, then check the CLI:

```sh
steel --version
steel doctor --preflight
```

The browser skill targets stable CLI v0.5.0 or later. If `steel` is not on PATH, use the executable path reported by the installer (typically `"$HOME/.steel/bin/steel"`) in each tool call; shell environment changes may not persist between calls.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| steel-browser | 1,001 | Live web tasks: JavaScript-rendered pages, forms, screenshots, PDFs, downloads, login and CAPTCHA flows, and multi-step navigation through the Steel CLI. |
| steel-developer | 565 | Reusable Steel code, scripts, examples and docs built on SDKs, REST APIs, Playwright, Puppeteer, Stagehand, Browser Use, proxies and CAPTCHA APIs. |
| steel-session-debugging | 515 | Evidence-backed diagnosis of a failed Steel session from session metadata, browser logs, traces, replay links and screenshots. |
| steel-reliability | 512 | Bot detection, CAPTCHA loops, 403 pages, proxies, profiles, credentials and reliable logins. |
| steel-skill-creator | 457 | Turn a recurring browser workflow into a reusable, parameterized agent skill. |

All 5 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

WebFetch and curl fail exactly where the real web lives: pages that render in JavaScript, login walls, CAPTCHAs, downloads, and multi-step flows. Steel gives a Hermes agent a real cloud browser it can drive through a CLI, so a task that would otherwise stall becomes a scripted sequence of visit, click, type, screenshot and download. The five skills map to the phases of that work: steel-browser to run the live task now, steel-developer when the task should become reusable code, steel-session-debugging when a run failed and you need evidence instead of guesses, steel-reliability when the evidence points at bot detection or identity, and steel-skill-creator when a recurring workflow deserves its own skill. For a Hermes agent, the discipline is the value: route to the right skill, collect evidence before mitigating, and hand failed sessions from debugging to reliability instead of retrying blindly.

## Usage

| You say | What happens |
|---|---|
| "Visit this page and screenshot it" | steel-browser opens a Steel cloud browser session, navigates, and captures the screenshot. |
| "Fill out this form and download the report" | steel-browser types into the form and runs the download, recovering and cleaning up the local artifact. |
| "Write me a script that scrapes this site on a schedule" | steel-developer writes reusable Steel SDK code with proxies, profiles and CAPTCHA handling. |
| "This session failed, why?" | steel-session-debugging pulls session metadata, logs, traces and screenshots into an evidence-backed diagnosis. |
| "I keep hitting bot checks and 403s" | steel-reliability walks the mitigation ladder for detection, CAPTCHA, proxies and identity. |
| "Turn this weekly scrape into a skill" | steel-skill-creator scaffolds a parameterized skill with evals and verification. |

## Verification

Confirm the skills landed in the agent skills directory, then probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
ls -l .agents/skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/steel-dev/skills/main/steel-browser/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 12, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| steel-browser | Pass | Pass | Fail |
| steel-developer | Pass | Pass | Warn |
| steel-session-debugging | Pass | Pass | Pass |
| steel-reliability | Pass | Pass | Fail |
| steel-skill-creator | Fail | Pass | Fail |

## Limitations

- Snapshot data, verified December 12, 2026: 3,050 combined installs across 5 indexed listings; 5 GitHub stars; no license; last pushed 2026-12-09. Counts drift over time.
- The repository carries no license file, so treat it as source-available rather than under a standard permissive OSI license.
- All five skills target the Steel cloud browser specifically; none help with a different browser automation stack.
- steel-browser targets stable CLI v0.5.0 or later; older CLIs are out of scope.
- Skills install into the environment where the agent's tools run; a local install is not automatically available to a remote or containerized agent.
- Verdicts show three Snyk Fail cells (steel-browser, steel-reliability, steel-skill-creator) and one Gen Agent Trust Hub Fail (steel-skill-creator); review those before production use.

## Related

- [AgentDesk - Agent-Ready Workstation Setup](/hermes/skills/catalog/arthurzakirov-agentdesk-setup)
- [Mini Browser - Agent-First Browser CLI Setup](/hermes/skills/catalog/mini-browser-setup)
- [Browser Control - Local Browser Driver Setup](/hermes/skills/catalog/anomalyco-browser-control-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `npx skills add steel-dev/skills --list` first to confirm the catalog, then install only the skills you actually need.
- Route by phase: steel-browser for live tasks, steel-developer for reusable code, steel-session-debugging before any mitigation.
- If `steel` is not on PATH, use `"$HOME/.steel/bin/steel"` in each call; shell PATH changes may not persist between tool calls.
- Confirm API access with `steel doctor --preflight` before assuming a browsing task can run.
- Stop any interactive sessions the agent created for a task; session cleanup is part of the task, not optional.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
