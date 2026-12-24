---
title: "Reticle - Proof Layer for AI Agents Setup"
description: "reticlehq/reticle: 4.1K combined installs across 20 listings; proof skills that drive the real app and return pass, fail or cannot tell with evidence."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/reticlehq-reticle-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "verification", "testing", "browser automation"]
---

# Reticle - Setup Guide

**Source:** [reticlehq/reticle](https://www.skills.sh/reticlehq/reticle) via skills.sh - 4.1K combined installs across 20 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 1,376 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-23, one skill per folder under `skills/<name>/SKILL.md` plus a root `SKILL.md` and `plugins/reticle/SKILL.md`, 4,491 files.
**Category:** Agent verification and proof: drive the real app and return pass, fail or cannot-tell verdicts with evidence.
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 41 Pass, 11 Warn, 8 Fail.

Reticle is a proof layer for AI agents. A coding agent writes a change and says done; Reticle drives the real app in the browser or on the desktop, reads what happened from the inside, and returns a verdict with its evidence. For your own code that verdict includes the file:line to fix.

The 20 indexed skills split into a core install-and-verify pair plus one specialist skill per thing worth proving: audit-my-app sweeps a whole running app, debug-broken-ui traces a silent failure, verify-ui-change checks a single edit, false-green-tests finds why a green suite still ships bugs, and a family of verify-* skills cover CLI runs, forms, login, pagination, keyboard access and more. Reticle is open source (Apache-2.0), runs on your machine, and works with any agent that speaks MCP.

## Installation

The README installs through the Reticle server, not a skill installer. First check your app with nothing installed, then wire the agent:

```bash
cd path/to/your-app
npx @reticlehq/server
npx @reticlehq/server init
```

`init` adds a dev-only SDK, registers Reticle with every coding agent it finds, and writes agent rules. Use `--dry-run` to see the plan before anything is written. To install it as a skill, run `npx skills add reticlehq/reticle --skill reticle`; on Claude Code the plugin path is `/plugin marketplace add reticlehq/reticle` then `/plugin install reticle@reticlehq`. A one-line installer that puts `reticle` on your PATH is `curl -fsSL https://raw.githubusercontent.com/reticlehq/reticle/main/install/install.sh | sh`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| install-and-verify | 306 | Verify a change by driving the running app and returning a real verdict; also installs and wires Reticle. |
| reticle | 304 | Verify and drive any app from the inside and return a verdict with the file:line to fix. |
| audit-my-app | 283 | Sweep a whole running web app for broken controls, console errors and failed requests. |
| design-system-compliance | 279 | Check rendered UI against design tokens for hardcoded colors and broken controls. |
| debug-broken-ui | 279 | Find why something in a running web app does not work when the console is empty. |
| drive-desktop-app | 278 | Drive and verify an Electron or Tauri desktop app including main-process IPC. |
| agentic-tdd | 278 | Test-driven development against the running app by declaring the consequence first. |
| verify-ui-change | 274 | Check a web app change actually works in the running app before calling it done. |
| fix-what-i-pointed-at | 274 | Pick up bugs a human flagged by pointing at them in the running app. |
| replay-user-flows | 271 | Save a user journey as a deterministic regression check with no model in the loop. |
| test-error-states | 269 | Force error, loading and timeout states and check the UI handles them. |
| false-green-tests | 238 | Find out why tests pass but the app is broken; catch false greens. |
| verify-unattended | 218 | Install, instrument and verify a web app end to end without pausing for a human. |
| verify-cli-run | 125 | Prove a command-line tool actually did what it said, beyond its exit code. |
| verify-keyboard-access | 88 | Verify controls take keyboard focus and fire their action from the keyboard. |
| verify-form-validation | 87 | Check a form rejects bad input and no request goes out. |

The remaining 4 indexed listings range from 51 to 74 installs.

## Why This Matters for Hermes Agents

A coding agent is built to produce a change, so it is optimistic by design and rarely opens the app it edited. Verification is the opposite: it goes to find out, and is ready to come back with a no. This suite gives a Hermes agent a real red-green loop over the running app instead of mocks or screenshots, which is the difference between "looks right" and "is right".

The verdict discipline is the durable part. Only yes is a pass; unknown means cannot tell, and a quiet green never rests on evidence the tool does not have. For an agent that reports done to a human, that honesty is worth more than any single check.

For builders, the flow replay is the most useful mechanic: a journey that passed once is saved as a flow and re-runs deterministically with no model, so today's fix cannot quietly break last week's feature, and CI can gate on it.

## Usage

| You say | What happens |
|---|---|
| "Verify the sign-up flow with Reticle" | The agent drives the flow and returns a verdict with the request, state and console evidence. |
| "I changed checkout, verify it before you tell me it is done" | Loads verify-ui-change to drive the page and return pass or fail with the file:line. |
| "The page looks fine but something is wrong" | Loads debug-broken-ui to read the click, request, store and console together. |
| "Record the login flow and re-verify after every change" | Saves the journey as a flow that replays with no model in the loop. |
| "Walk the main routes and tell me anything broken" | Loads audit-my-app to click every reachable control and report faults. |
| "Prove this desktop app saved the record" | Loads drive-desktop-app to drive the app through its accessibility tree. |

## Verification

Confirm the root skill file and one specialist skill exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/reticlehq/reticle/main/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/reticlehq/reticle/main/skills/agentic-tdd/SKILL.md | head -12
```

After `init`, run `npx @reticlehq/server status` to confirm the app connected, then `npx @reticlehq/server doctor` if anything does not answer. Setup is finished only when the first run returns a verdict.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| install-and-verify | Pass | Pass | Fail |
| reticle | Pass | Pass | Fail |
| audit-my-app | Pass | Pass | Warn |
| design-system-compliance | Pass | Pass | Warn |
| debug-broken-ui | Pass | Pass | Fail |
| drive-desktop-app | Pass | Pass | Warn |
| agentic-tdd | Pass | Pass | Warn |
| verify-ui-change | Pass | Pass | Fail |
| fix-what-i-pointed-at | Pass | Pass | Warn |
| replay-user-flows | Pass | Pass | Fail |
| test-error-states | Pass | Pass | Fail |
| false-green-tests | Pass | Pass | Pass |
| verify-unattended | Pass | Pass | Fail |
| verify-cli-run | Pass | Pass | Warn |
| verify-keyboard-access | Pass | Pass | Warn |
| verify-form-validation | Pass | Pass | Warn |
| verify-optimistic-update | Pass | Pass | Warn |
| verify-login-logout | Pass | Pass | Fail |
| verify-pagination | Pass | Pass | Warn |
| verify-language-switch | Pass | Pass | Warn |

The sample covers all 20 indexed listings: 41 Pass, 11 Warn and 8 Fail across the three scanners. Every Fail and Warn cell sits in the Snyk column; Gen Agent Trust Hub and Socket are Pass across the board.

## Limitations

- Snapshot data, verified 2026-12-24: 4,121 combined installs across 20 indexed listings; 1,376 GitHub stars; Apache-2.0; last pushed 2026-12-23. Counts drift over time.
- Needs Node 20.11+ and a web app that runs locally; it verifies your own app, not sites you do not own.
- Cannot see yet: IndexedDB, Web Workers, closed shadow roots and cross-origin iframes; it says so rather than guessing.
- The computer realm is new: Linux on Wayland takes no pointer or keys from a program, and the HUD, `--open` and `--doctor` are macOS only for now.
- The dev-only SDK ships in development builds only; production builds exclude it, and the bridge listens only on `127.0.0.1`.

## Related

- [BrowserOS - Agent-First Browser Setup](/hermes/skills/catalog/browseros-setup)
- [Allium Skills - Specification Language Setup](/hermes/skills/catalog/juxt-allium-setup)
- [Agent Slack Skills - Slack Automation CLI for AI Agents](/hermes/skills/catalog/agent-slack-skills-setup)
- [Automattic Agent Skills - WordPress Development Setup](/hermes/skills/catalog/automattic-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `npx @reticlehq/server init --dry-run` first; it shows every file change before anything is written.
- Register your store in the `reticle-dev` file so the agent verifies what the app believes, not only what it rendered.
- Treat `unknown` as cannot tell, never as a pass, and report it with the reason Reticle gives.
- Say "save that as a flow" after a passing check, then commit `.reticle/flows/` so CI can replay it.
- Run `npx @reticlehq/server doctor` the moment anything stops; it names the browser, service, port or page problem.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
