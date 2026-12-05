---
title: "CoWork OS - Local-First AI Desktop Setup"
description: "cowork-os/cowork-os: 7,337 combined installs across 96 indexed listings, a local-first AI desktop app with approval-first workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cowork-os-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "ai desktop", "local-first", "productivity"]
---

# CoWork OS - Setup Guide

**Source:** [cowork-os/cowork-os](https://www.skills.sh/cowork-os/cowork-os) via skills.sh - 7,337 combined installs across 96 indexed listings; verified 2026-12-04.

**GitHub:** [CoWork-OS/CoWork-OS](https://github.com/CoWork-OS/CoWork-OS), 564 stars, MIT license, branch main, last pushed 2026-12-04, not archived. 6,386 files in the tree; skills live under `resources/skills/<name>/SKILL.md`.

**Category:** Productivity - a free, open-source AI desktop app whose bundled skills are indexed on skills.sh.

**Quality Tier:** 🟡 Yellow. 12 of 96 skills sampled: 30 Pass, 6 Warn, 0 Fail verdicts across the three scanners. Warns fall on stock-analysis, price-tracker, slack, and legal-verified-research-memo (Snyk), and crypto-trading (Socket and Snyk).

CoWork OS is a free, open-source AI agent desktop app for macOS and Windows that does real work across files, documents, the browser, the inbox, and scheduled jobs. It is local-first: bring your own API key for OpenAI, Anthropic, Gemini, or OpenRouter, or run local models through Ollama, and keep workspace, memory, skills, and history on your machine. The default approval profile lets the agent work inside the workspace but stops before anything leaves it. skills.sh indexes 96 of the bundled skills under resources/skills with 7,337 combined installs.

## Installation

```bash
# macOS (Apple Silicon, macOS 13 or later)
curl -fsSL https://coworkosapp.com/install.sh | bash

# Any platform with Node.js 24 (installs the desktop app and the cowork CLI)
npm install -g cowork-os

# Or add the bundled skills from skills.sh
npx skills add cowork-os/cowork-os
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| humanizer | 283 | Rewrite AI-generated text to sound natural and human-written. |
| legal-contract-negotiation-review | 233 | Analyze counterparty contract changes and produce severity-rated counterpositions. |
| usecase-smart-home-brain | 184 | Coordinate smart-home actions across integrations with dry-run and safety confirmation. |
| stock-analysis | 165 | Analyze stocks, ETFs, and crypto via Yahoo Finance and Alpha Vantage. |
| price-tracker | 137 | Track and compare prices across e-commerce sites using web scraping. |
| frontend-design | 133 | Design and build production-grade frontends with a distinctive aesthetic. |
| slack | 127 | Control Slack via the slack tool, including reactions and pinning. |
| video-frames | 124 | Extract frames or short clips from videos using ffmpeg. |
| financial-modeling | 121 | Build and analyze three-statement financial models with scenario analysis. |
| proofread | 120 | Check a document for grammar and clarity. |
| legal-verified-research-memo | 107 | Generate a legal research memo with claim-level source verification. |
| crypto-trading | 102 | Use ccxt (Python) for crypto prices, balances, and orders across exchanges. |

These 12 rows are the skills skills.sh sampled for security, which are also the highest-installed. The remaining 84 indexed skills cover email, calendars, note apps, YouTube, code review, and local web search.

## Why This Matters for Hermes Agents

CoWork OS is relevant to a Hermes agent in two ways. First, it can import a Hermes setup directly: `cowork import --from hermes` reads ~/.hermes without changing it and previews what it would bring over - persona, memory, skills, model choice, bots, and scheduled jobs - so a Hermes user can move to a visible, approvable desktop front end without losing state. Second, its bundled skills are plain Markdown SKILL.md files a Hermes agent can reuse: humanizer for de-AI-ing drafts, stock-analysis for market research, and legal-contract-negotiation-review for redlining. The approval-before-action model - watch every step, approve anything that leaves the workspace - is a useful reference for how a Hermes agent should gate risky side effects.

## Usage

| You say | What happens |
|---|---|
| "Import my Hermes setup" | `cowork import --from hermes --dry-run` shows what it would bring over before anything is written. |
| "Make a spreadsheet of these invoices" | The agent builds the file and opens it beside the chat, editable, and you can ask for changes. |
| "Summarize my inbox and draft replies" | The inbox agent triages and drafts; nothing sends until you approve. |
| "Reword this to sound human" | humanizer removes LLM tells from the text. |
| "Track the price of this item" | price-tracker scrapes e-commerce sites and compares prices. |

## Verification

```bash
# Install the desktop app and CLI
npm install -g cowork-os

# Add the bundled skills from skills.sh
npx skills add cowork-os/cowork-os

# Fetch a raw SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/CoWork-OS/CoWork-OS/main/resources/skills/humanizer/SKILL.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| humanizer | Pass | Pass | Pass |
| legal-contract-negotiation-review | Pass | Pass | Pass |
| usecase-smart-home-brain | Pass | Pass | Pass |
| stock-analysis | Pass | Pass | Warn |
| price-tracker | Pass | Pass | Warn |
| frontend-design | Pass | Pass | Pass |
| slack | Pass | Pass | Warn |
| video-frames | Pass | Pass | Pass |
| financial-modeling | Pass | Pass | Pass |
| proofread | Pass | Pass | Pass |
| legal-verified-research-memo | Pass | Pass | Warn |
| crypto-trading | Pass | Warn | Warn |

Of the 36 sampled cells, 30 are Pass, 6 are Warn, and 0 are Fail, so review stock-analysis, price-tracker, slack, legal-verified-research-memo, and crypto-trading before enabling them.

## Limitations

- Snapshot data, verified 2026-12-04: 7,337 combined installs across 96 indexed listings; 564 GitHub stars; MIT license; last pushed 2026-12-04. Counts drift over time.
- The desktop app targets macOS and Windows; Linux is supported only through the packaged headless server or the npm CLI.
- Releases are not notarized by Apple or code signed for Windows, so first launch needs an extra approval step.
- "Cowork" is an Anthropic product name; CoWork OS is an independent project not affiliated with Anthropic.
- Six of the thirty-six sampled verdict cells carry a Warn, so vet the five flagged skills before production use.

## Related

- [OpenClaw Control Center - Agent Monitoring Dashboard](/hermes/skills/catalog/openclaw-control-center-setup) - the agent desktop CoWork OS positions itself as a local-first alternative to.
- [Awesome Hermes Agent Ecosystem - Comprehensive Ecosystem](/hermes/skills/catalog/awesome-hermes-agent-ecosystem-setup) - the broader Hermes skills ecosystem this imports from.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Import a Hermes setup with `cowork import --from hermes --dry-run` first; the dry run shows the persona, memory, skills, and bots before anything is written.
- Start with the default approval profile and only relax it after you trust the agent's judgment on risky steps.
- Reuse individual skills like humanizer or stock-analysis as plain SKILL.md files rather than adopting the whole app.
- Re-run `npm install -g cowork-os` to update to the latest release.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
