---
title: "Browser DevTools Skills - Automation and Debugging Setup"
description: "serkan-ozal/browser-devtools-skills: 0.6K combined installs across 10 listings; browser automation, testing and debugging skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/serkan-ozal-browser-devtools-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "browser automation", "debugging", "testing"]
---

# Browser DevTools Skills - Setup Guide

**Source:** [serkan-ozal/browser-devtools-skills](https://www.skills.sh/serkan-ozal/browser-devtools-skills) via skills.sh - 0.6K combined installs across 10 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 7 stars, no LICENSE file, `main` branch, last pushed 2026-03-09, skills under `skills/<name>/SKILL.md` with domain reference docs, 23 files.
**Category:** Browser automation, testing and debugging via the Browser DevTools MCP
**Quality Tier:** 🟡 Yellow. 10 of 10 sampled skills, 3 scanners each: 22 Pass, 8 Warn, 0 Fail.

serkan-ozal/browser-devtools-skills is a set of agent skills for the Browser DevTools MCP and CLI, covering browser automation, testing and debugging. Two CLI reference skills (browser-devtools-cli and node-devtools-cli) document the full command surface, while eight task-specific skills wrap common jobs like visual testing, accessibility audits, API mocking and React debugging.

The suite is built on Playwright for browser automation and the Inspector Protocol for Node.js backend debugging. skills.sh indexes 10 listings; the README notes an Elastic License 2.0 (ELv2), though the repo ships no LICENSE file and skills.sh reports no license.

## Installation

Install the skills with the skills CLI, and the underlying CLI globally:

```bash
npx skills add serkan-ozal/browser-devtools-skills
npm install -g browser-devtools-mcp
```

The browser CLI drives Playwright-based navigation, screenshots, form filling and accessibility snapshots. For Node.js backend debugging, start the node daemon with `PLATFORM=node node-devtools-cli daemon start --port 2021` (use `--port 2021` if the browser daemon already holds port 2020).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| react-debugging | 83 | Inspect React components, props and the component tree to find which component renders an element. |
| browser-testing | 81 | Automate browser interactions and form testing via navigation, clicks and form filling. |
| debugging | 64 | Console, network, tracepoints, logpoints and exception monitoring for non-blocking debugging. |
| visual-testing | 61 | Screenshots, responsive testing and Figma comparison for visual regressions and design validation. |
| browser-devtools-cli | 59 | Complete CLI reference for browser automation: navigation, content extraction, a11y, HTTP mocking and React DevTools. |
| accessibility-audit | 58 | WCAG compliance and ARIA validation from ARIA snapshots, AX tree analysis and keyboard navigation. |
| performance-audit | 56 | Web Vitals (LCP, CLS, INP) and Node.js performance metrics for page and backend bottlenecks. |
| api-testing | 46 | Mock backend APIs, intercept requests and monitor network traffic to test offline and error behavior. |
| observability | 42 | OpenTelemetry, distributed tracing and log correlation across frontend and backend requests. |
| node-devtools-cli | 40 | CLI for Node.js backend debugging via tracepoints, logpoints and the Inspector Protocol. |

No indexed listings fall below the threshold; all 10 appear above.

## Why This Matters for Hermes Agents

Browser and backend debugging for agents usually means pasting console output, which is noisy and slow. This suite gives an agent a structured CLI for the things it already needs: navigate, screenshot, extract content, mock APIs, read accessibility snapshots and attach tracepoints to Node processes. The task-specific skills encode the recipe for each job, so an agent does not improvise selectors or Web Vitals measurements. Mocking and request interception let an agent test offline and error paths without a live backend, which is hard to do reliably by hand. For builders wiring an agent to a web app, the pairing of a browser CLI and a Node debugger covers the full stack in one install.

## Usage

| You say | What happens |
|---|---|
| "Navigate to example.com and screenshot the homepage" | Runs the browser CLI navigation and content commands to load and capture the page. |
| "Mock the payments API and test the error path" | Loads api-testing and intercepts the request with a stub response. |
| "Find which component renders this button" | Loads react-debugging and inspects the React component tree. |
| "Audit this page for WCAG issues" | Loads accessibility-audit and validates ARIA and keyboard navigation. |
| "Why is this page slow to load" | Loads performance-audit and measures LCP, CLS and INP. |
| "Add a tracepoint on line 42 of server.js" | Starts the node daemon and attaches a tracepoint via the Inspector Protocol. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/serkan-ozal/browser-devtools-skills/main/skills/browser-devtools-cli/SKILL.md | head -5
curl -fsSL https://raw.githubusercontent.com/serkan-ozal/browser-devtools-skills/main/skills/react-debugging/SKILL.md | head -5
```

After installing, check the skills are present in the agent's skills directory and read each SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| react-debugging | Pass | Pass | Warn |
| browser-testing | Pass | Pass | Warn |
| debugging | Pass | Pass | Pass |
| visual-testing | Pass | Warn | Warn |
| browser-devtools-cli | Pass | Pass | Warn |
| accessibility-audit | Pass | Warn | Warn |
| performance-audit | Pass | Pass | Warn |
| api-testing | Pass | Pass | Pass |
| observability | Pass | Pass | Pass |
| node-devtools-cli | Pass | Pass | Pass |

All 10 indexed listings were sampled, with 22 Pass, 8 Warn and 0 Fail across the three scanners. Every skill passes the Gen Agent Trust Hub; the 8 Warn cells split between Socket (visual-testing, accessibility-audit) and Snyk (the rest).

## Limitations

- Snapshot data, verified 2026-12-25: 590 combined installs across 10 indexed listings; 7 GitHub stars; no LICENSE file; last pushed 2026-03-09. Counts drift over time.
- License is ambiguous: the README declares Elastic License 2.0 (ELv2), but the repo ships no LICENSE file and skills.sh reports no license.
- The repo was last pushed 2026-03-09, so the skill set is dormant relative to newer browser and Playwright releases.
- The node-devtools-cli daemon needs a separate port when the browser daemon is already running.

## Related

- [Chrome DevTools MCP Skills](/hermes/skills/catalog/chrome-devtools-mcp-skills-setup)
- [Chrome DevTools AXI - Agent Browser CLI Setup](/hermes/skills/catalog/chrome-devtools-axi-setup)
- [Agent React DevTools - React Runtime Debugging Setup](/hermes/skills/catalog/callstackincubator-agent-react-devtools-setup)
- [Open Browser Use Skills - Browser Automation Setup](/hermes/skills/catalog/open-browser-use-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the browser daemon on the default port and the node daemon on `--port 2021` when both are needed.
- Use api-testing's HTTP mocking to exercise error and offline paths without a live backend.
- Prefer the task-specific skills over hand-rolling commands; they encode the selectors and measurement recipes.
- Keep the global browser-devtools-mcp CLI installed so the skill commands resolve on the PATH.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
