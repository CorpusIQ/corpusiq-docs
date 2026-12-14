---
title: "Browser Extension Skills - Build and Publish Setup"
description: "Setup guide for quangpl/browser-extension-skills: 2.8K combined installs across 12 indexed listings; Chrome extension build, review and publish."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/quangpl-browser-extension-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "chrome extension", "browser extension", "manifest v3"]
---

# Browser Extension Skills - Setup Guide

**Source:** [quangpl/browser-extension-skills](https://www.skills.sh/quangpl/browser-extension-skills) via skills.sh - 2.8K combined installs across 12 indexed listings; first seen December 2026 (Dec 13, 2026 evening sweep)

**GitHub:** 67 stars, MIT, `main` branch, last pushed 2026-10-01. Twelve skills live under `skills/<name>/SKILL.md`, each with a per-skill `references/` folder loaded on demand.

**Category:** Browser extensions (Chrome extension build, review, publish)

**Quality Tier:** 🟡 Yellow. 12 of 12 sampled skills, 3 scanners each: 34 Pass, 2 Warn, 0 Fail.

quangpl/browser-extension-skills is a production-grade toolkit of 12 agent skills spanning the full Chrome extension lifecycle, from scaffolding through development, analysis, testing and Chrome Web Store publishing. Each skill ships a concise SKILL.md with an on-demand references/ folder, following the progressive disclosure pattern so the agent loads only what the task needs.

The suite targets the real friction points of extension work: scattered documentation, confusing permission warnings, multi-context debugging and opaque Chrome Web Store reviews. The 12 indexed listings range from 190 to 271 installs each, with extension-analyze, extension-test and extension-ui carrying the most.

## Installation

Install all 12 skills at once with the Skills CLI:

```bash
npx skills add quangpl/browser-extension-skills
```

Install globally (available in all projects):

```bash
npx skills add quangpl/browser-extension-skills -g
```

Install only the skills you need:

```bash
npx skills add quangpl/browser-extension-skills -s extension-create,extension-dev
```

List available skills before installing:

```bash
npx skills add quangpl/browser-extension-skills -l
```

Or clone and copy manually:

```bash
git clone https://github.com/quangpl/browser-extension-skills.git
cp -r browser-extension-skills/skills/* .claude/skills/
cp -r browser-extension-skills/skills/* ~/.claude/skills/
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| extension-analyze | 271 | Audit extensions for security issues, best practice violations, performance problems and CWS compliance. |
| extension-test | 256 | Set up and run unit, integration and E2E tests for extensions. |
| extension-ui | 254 | Build polished extension UIs for popup, sidepanel and options pages. |
| extension-manifest | 252 | Generate and validate manifest.json with optimal MV3 permissions. |
| extension-dev | 252 | Detect the framework/stack, find docs, implement features and debug across extension contexts. |
| extension-review | 236 | Scan extension source for Chrome Web Store rejection risks and generate a fix report. |
| extension-create | 236 | Auto-scaffold extensions with WXT or CRXJS. |
| extension-publish | 222 | Prepare, submit and optimize Chrome Web Store listings. |
| extension-assets | 220 | Generate icons and store listing assets for the extension. |
| extension-backend | 203 | Build backend APIs for extensions with NestJS and MongoDB. |
| extension-migration | 202 | Migrate extensions from Manifest V2 to V3. |
| extension-payment | 190 | Integrate payment gateways into extensions. |

All 12 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

These skills turn a general coding agent into an extension-development specialist that enforces Chrome Web Store and Manifest V3 rules instead of improvising them. The highest-value skills are extension-analyze and extension-review, which catch security issues, permission overreach and rejection risks before a submission reaches review, and extension-manifest, which derives minimum permissions from actual API usage.

extension-test closes the loop with Jest mocks for chrome.* APIs and Puppeteer E2E, while extension-dev and extension-create remove the scaffolding and framework-detection guesswork. A Hermes agent assigned extension work can therefore scaffold, build, test, analyze and publish through one consistent skill set rather than re-learning Chrome extension constraints per task.

## Usage

| You say | What happens |
|---|---|
| "Create a Chrome extension that highlights links" | extension-create asks for name and features, then scaffolds with WXT or CRXJS. |
| "Add a popup that shows link count" | extension-dev detects the framework and implements the popup with the chrome.tabs API. |
| "Generate all icons and store screenshots" | extension-assets creates 16/32/48/128px icons and listing images. |
| "Analyze my extension before publishing" | extension-analyze scans permissions, CSP and message handlers and reports issues. |
| "Review my extension for CWS rejection risks" | extension-review scans the source and emits a report with root causes and fixes. |
| "Publish my extension to the Chrome Web Store" | extension-publish validates the listing, packages the build and submits it. |
| "Migrate my extension from MV2 to MV3" | extension-migration walks through service workers, declarativeNetRequest and API replacements. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/quangpl/browser-extension-skills/main/skills/extension-analyze/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| extension-analyze | Pass | Pass | Pass |
| extension-test | Pass | Pass | Pass |
| extension-ui | Pass | Pass | Pass |
| extension-manifest | Pass | Pass | Pass |
| extension-dev | Pass | Pass | Warn |
| extension-review | Pass | Pass | Pass |
| extension-create | Pass | Pass | Pass |
| extension-publish | Pass | Pass | Pass |
| extension-assets | Pass | Pass | Pass |
| extension-backend | Pass | Pass | Pass |
| extension-migration | Pass | Pass | Pass |
| extension-payment | Pass | Pass | Warn |

The sample covers 12 of the 12 indexed listings.

## Limitations

- Snapshot data, verified Dec 13, 2026: 2,794 combined installs across 12 indexed listings; 67 GitHub stars; MIT; last pushed 2026-10-01. Counts drift over time.
- Two skills carry a Snyk Warn (extension-dev and extension-payment); re-check the skills.sh security pages before production use.
- The skills assume Node.js 18+ and Chrome for testing and debugging; extension-test requires a headed browser because extensions cannot run in headless Chrome.
- The repo has been quiet since the October 2026 push, so guidance may lag newer Chrome Web Store policies.
- Sponsored by Extension Booster; the README also promotes a paid Premium kit that is not part of this open-source suite.

## Related

- [Agent Browser - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/agent-browser-setup)
- [Browserbase Skills - Agent Browser Automation](/hermes/skills/catalog/browserbase-skills-setup)
- [Browser Control - Local Browser Driver Setup](/hermes/skills/catalog/anomalyco-browser-control-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run extension-analyze before every Chrome Web Store submission; it is the cheapest way to catch rejection risks early.
- Install only the skills you need with -s to keep the agent's context narrow on focused tasks.
- Prefer activeTab over broad tabs and host permissions, and validate all message senders against chrome.runtime.id.
- Keep content scripts under 50KB and make service workers event-driven rather than polling.
- The first 150 characters of a store listing description appear in search results; write them with the extension's single purpose up front.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
