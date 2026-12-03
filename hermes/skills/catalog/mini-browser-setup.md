---
title: "Mini Browser - Agent-First Browser CLI Setup"
description: "runablehq/mini-browser: 2.4K combined installs across 1 indexed listing of an agent-first browser CLI with composable Unix-style commands."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mini-browser-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "browser", "cli", "automation"]
---

# Mini Browser - Setup Guide

**Source:** [runablehq/mini-browser](https://www.skills.sh/runablehq/mini-browser) via skills.sh - 2.4K combined installs across 1 indexed listing

**GitHub:** [runablehq/mini-browser](https://github.com/runablehq/mini-browser), 186 stars, no LICENSE file, branch main, last pushed 2026-05-30, not archived. The single skill lives at skill/SKILL.md.

**Category:** Browser Automation - agent-first browser CLI with Unix-style commands

**Quality Tier:** 🟠 Orange. 1 of 1 skills sampled: 2 Pass, 0 Warn, 1 Fail verdicts across the three scanners.

runablehq/mini-browser (the `mb` CLI) is an agent-first browser command-line tool. Each command is a small Unix tool: it reads arguments and writes to stdout, so commands compose with pipes and `&&`. The single indexed skill teaches a coding agent the whole command surface: navigation (go, url, back, forward), observation (text, shot, snap), interaction (click, type, fill, key, move, drag, scroll), recording, tabs, JavaScript evaluation, waits, and a design audit.

The tool ships both as an npm global install and as a skills.sh skill, and it drives Chrome over the DevTools Protocol on a debug port with start and restart helper scripts.

## Installation

Install as an agent skill:

```bash
npx skills add runablehq/mini-browser --all --global
```

Or install as a global CLI:

```bash
npm install -g @runablehq/mini-browser
```

Then start Chrome and navigate:

```bash
mb-start-chrome
mb go "https://example.com"
```

`mb-restart-chrome` kills and relaunches the debug Chrome instance. The start and restart scripts honour CHROME_PORT (default 9222), CHROME_BIN, CHROME_PID_FILE, and CHROME_USER_DATA_DIR environment variables.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| mini-browser | 2,441 | Agent-first browser CLI: navigate, observe, interact, record, and audit pages via composable Unix-style commands |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

This is the Unix-philosophy take on browser automation, and it is a clean pattern for keeping an agent's browser control small and composable. Every command prints plain text to stdout, so an agent can chain `go`, `snap`, and `fill` with pipes or `&&` instead of holding a large automation framework in context. The accessibility-tree snapshot (`snap`) returns role, accessible name, center coordinates, and state flags for the visible viewport, which gives a scriptable way to target elements without parsing raw HTML. For a builder, the lesson is that a focused command surface with stable, machine-readable output is easier for an agent to drive reliably than a general-purpose browser API.

## Usage

| You say | What happens |
|---|---|
| "Go to example.com and show me the visible text" | mb go then mb text returns the page text |
| "Click the submit button" | mb snap finds the button coordinates, then mb click acts on them |
| "Fill in the email and password fields" | mb fill matches fields by label, name, or placeholder |
| "Take a screenshot at mobile width" | mb shot --width 390 --height 844 captures the viewport |
| "Record a demo of this flow" | mb record start demo.mp4 then mb record stop saves the video |
| "Run a design audit on this page" | mb audit collects colors, fonts, contrast, a11y, and SEO metadata |

## Verification

After install, confirm the skill registered:

```bash
npx skills list
```

Review the SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/runablehq/mini-browser/main/skill/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| mini-browser | Pass | Pass | Fail |

The single skill was sampled and fails Snyk; Gen Agent Trust Hub and Socket both pass. The repo also has no LICENSE file, so its redistribution terms are unspecified.

## Limitations

- Snapshot data, verified 2026-12-02: 2,441 combined installs across 1 indexed listing; 186 GitHub stars; no LICENSE file; last pushed 2026-05-30. Counts drift over time.
- The single skill fails Snyk, so review the dependency tree before treating it as clean.
- The repo has no LICENSE file, which leaves its redistribution terms unspecified until the author adds one.
- The tool needs a local Chrome instance driven over a remote debugging port; do not expose that port to untrusted networks.
- The last pushed date is May 2026, so the CLI has been quiet for several months before this snapshot.

## Related

- [Agent Browser - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/agent-browser-setup)
- [Open Browser Use Skills - Browser Automation Setup](/hermes/skills/catalog/open-browser-use-setup)
- [Dev Browser - Browser Automation for Coding Agents Setup](/hermes/skills/catalog/sawyerhood-dev-browser-setup)
- [browser-act - Record-and-Replay Browser Automation](/hermes/skills/catalog/browser-act-setup)
- [Skills Catalog](/hermes/skills/catalog)
- [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Chain commands with pipes and `&&`; every command writes plain text to stdout.
- Run `mb snap` before clicking so you target real accessibility-tree coordinates instead of guessing.
- Use `mb shot --width --height` for viewport-specific screenshots; the viewport is restored afterwards.
- Dismiss overlays before interacting: `mb js 'document.querySelector("[class*=cookie]")?.remove()'` clears a cookie banner.
- Keep the debug port local; it is the control plane for the browser instance.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
