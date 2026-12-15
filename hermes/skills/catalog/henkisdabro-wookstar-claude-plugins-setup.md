---
title: "Wookstar Claude Plugins - Analytics and Dev Tooling Setup"
description: "Setup guide for henkisdabro/wookstar-claude-plugins: 1.7K combined installs across 46 listings; GTM, GA4, Ads Scripts, FFmpeg and doc skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/henkisdabro-wookstar-claude-plugins-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "analytics", "developer tooling"]
---

# Wookstar Claude Plugins - Analytics and Dev Tooling Setup

**Source:** [henkisdabro/wookstar-claude-plugins](https://www.skills.sh/henkisdabro/wookstar-claude-plugins) via skills.sh - 1.7K combined installs across 46 indexed listings; first seen December 2026 (Dec 14, 2026 evening sweep)

**GitHub:** 95 stars, NOASSERTION license (the README badge states MIT), `main` branch, last pushed 2026-12-14. Skills live under `plugins/<group>/skills/<name>/SKILL.md`; the repository is a Claude Code plugin marketplace with 32 active plugins.

**Category:** Analytics and developer tooling (Claude Code plugins)

**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 47 Pass, 9 Warn, 4 Fail.

henkisdabro/wookstar-claude-plugins is an opinionated Claude Code plugin marketplace: a curated collection of 32 active plugins across development, analytics, content, data and ops. It covers Google Tag Manager and GA4 guardrails, Google Ads Scripts and Apps Script, Shopify theme development, FFmpeg, PDF and document tooling, Tampermonkey userscripts, and a rich-text message drafter with a live browser preview.

Each plugin installs on its own, and most trigger automatically from a plain-language description. The analytics skills are rebuilt as guardrails that work with command-line tools or the vendor's own MCP servers rather than bundling their own.

## Installation

Inside Claude Code:

```
/plugin marketplace add henkisdabro/wookstar-claude-plugins
/plugin install google-tagmanager@wookstar-claude-plugins
/plugin install google-analytics@wookstar-claude-plugins
```

Or from a terminal (same arguments):

```bash
claude plugin marketplace add henkisdabro/wookstar-claude-plugins
claude plugin install message@wookstar-claude-plugins
```

On Claude Code 2.1.275 or later you can skip the marketplace step and install in one line with `--marketplace`. Skill-only plugins such as `shopify-developer`, `tampermonkey`, `react-best-practices` and the Google scripting references need nothing installed; the rest call tools on your machine (Bun for `message`, uv for `documents`, ffmpeg for `ffmpeg`, and so on).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| tampermonkey | 276 | Write and debug Tampermonkey userscripts that change or automate a website from inside the browser. |
| google-tagmanager | 264 | Guardrails for GTM work: glossary, the three JavaScript environments, pitfalls and the optimised container. |
| google-apps-script | 153 | Automate Google Workspace (Sheets, Docs, Gmail, Drive) with Apps Script services and triggers. |
| google-ads-scripts | 121 | JavaScript run inside the Google Ads UI against the AdsApp API and GAQL. |
| ffmpeg-cli | 85 | FFmpeg CLI reference for video and audio processing, format conversion and filtering. |
| timezone-tools | 74 | Retired plugin at the notice stage; Claude Code converts timezones on its own now. |
| shopify-developer | 69 | Shopify theme, Liquid, Hydrogen and app development reference. |
| google-analytics | 68 | GA4 guardrails: vocabulary, why reports disagree, data sources and the BigQuery export. |
| docx | 57 | Word document authoring; the README points Word and Excel files to Anthropic document-skills. |
| xlsx | 50 | Excel workbook authoring; the README points Word and Excel files to Anthropic document-skills. |
| prp-generator | 48 | Write a researched Product Requirement Plan with executable validation gates. |
| devtools | 44 | Browser and dev-tools guidance; no counterpart in the current plugins/ tree. |
| webapp-testing | 43 | Web-app testing through the browser; no counterpart in the current plugins/ tree. |
| fifteen-factor-app | 43 | Fifteen-Factor App methodology for cloud-native SaaS architecture. |
| react-best-practices | 42 | React and Next.js performance rules from Vercel Engineering, ranked by impact. |
| pdf-processing-pro | 42 | PDF toolkit for forms, tables, merging, splitting and validation. |
| message | 39 | Rich-text email, WhatsApp, Slack and social drafts with a live browser preview. |
| git-commit-helper | 27 | Commit message helper; no counterpart in the current plugins/ tree. |

The remaining 28 indexed listings range from 1 to 26 installs.

## Why This Matters for Hermes Agents

Wookstar collects domain expertise that general-purpose agents routinely get wrong. The Google Tag Manager and GA4 skills are built as guardrails: glossaries of the terms models blur, the mistakes they typically make, and the vendor facts that change, so an agent stops guessing at tags, events and parameters and works from a checked reference.

For a Hermes agent, the marketplace is a dependency-light way to add capability. Skill-only plugins need nothing installed, and the analytics and scripting skills drive either a command-line tool or the vendor's own MCP server, so you are not locked into a bundled server.

The collection is opinionated and actively maintained (last pushed December 14, 2026), with per-plugin evals that verify a skill still fires on its trigger prompt. That matters because a skill that does not trigger is dead weight in an agent's context.

## Usage

| You say | What happens |
|---|---|
| "Draft an email to Sarah about the project update" | The message skill loads, drafts it and opens a live browser preview. |
| "Audit this GTM container for tags that fire without consent" | The google-tagmanager skill applies its guardrails and pitfalls. |
| "Which landing pages lost the most sessions last month?" | google-analytics answers with the ga CLI or the vendor MCP server. |
| "Write a userscript that hides this element" | tampermonkey writes the script with its reference files. |
| "Turn these meeting notes into a slide deck" | quarto-revealjs builds the deck from a template. |
| "Check every action version in my workflows" | git-github resolves current GitHub Action versions, then /release minor. |

## Verification

Confirm the plugin landed, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
/plugin list
curl -fsSL -o /dev/null -w "%{http_code}" https://raw.githubusercontent.com/henkisdabro/wookstar-claude-plugins/main/plugins/tampermonkey/skills/tampermonkey/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| tampermonkey | Pass | Pass | Fail |
| google-tagmanager | Fail | Pass | Fail |
| google-apps-script | Pass | Pass | Warn |
| google-ads-scripts | Pass | Pass | Warn |
| ffmpeg-cli | Pass | Pass | Pass |
| timezone-tools | Pass | Pass | Pass |
| shopify-developer | Pass | Pass | Warn |
| google-analytics | Pass | Pass | Warn |
| docx | Pass | Pass | Warn |
| xlsx | Pass | Pass | Pass |
| prp-generator | Pass | Pass | Warn |
| devtools | Warn | Pass | Warn |
| webapp-testing | Warn | Pass | Pass |
| fifteen-factor-app | Pass | Pass | Pass |
| react-best-practices | Pass | Pass | Pass |
| pdf-processing-pro | Pass | Pass | Pass |
| message | Fail | Pass | Pass |
| git-commit-helper | Pass | Pass | Pass |
| shopify-theme-dev | Pass | Pass | Pass |
| git-worktrees | Pass | Pass | Pass |

The sample covers 20 of 46 indexed listings.

## Limitations

- Snapshot data, verified December 14, 2026: 1,733 combined installs across 46 indexed listings; 95 GitHub stars; NOASSERTION license (README badge states MIT); last pushed 2026-12-14. Counts drift over time.
- Verdicts show Snyk Fail on tampermonkey and google-tagmanager (google-tagmanager also a Gen Agent Trust Hub Fail), Gen Fail on message, and Gen Warn on devtools and webapp-testing.
- The install index outruns the plugin tree: docx, xlsx, devtools, webapp-testing and git-commit-helper carry install counts but have no matching skill directory in the current repository tree; the README routes Word, Excel and web-app testing to Anthropic's official skills.
- Some indexed listings are retired: timezone-tools sits at the notice stage, and git-worktrees is no longer published (Claude Code supports worktrees natively).
- Updating does not auto-prompt for credentials on plugins that moved to prompted settings; run `claude plugin configure` or let the upgrade script fill the values.

## Related

- [Google Tag Manager Automation - Setup Guide](/hermes/skills/catalog/aimonk2025-google-tag-manager-automation-setup)
- [FFmpeg Skill - Local Video Editing for Agents Setup](/hermes/skills/catalog/ffmpeg-skill-setup)
- [Semrush SEO Skills - Setup Guide](/hermes/skills/catalog/semrush-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Add the marketplace once, then install only the plugins you need; each installs on its own.
- Skill-only plugins need nothing installed; the rest call tools on your machine, so check the prerequisites table before use.
- Swap `/plugin ...` for `claude plugin ...` in a plain terminal or CI; the arguments are identical.
- Most plugins trigger automatically in plain language; use slash commands only for explicit forms like `/containerize`.
- Run the upgrade script with `--dry-run` first after a release; updates carry no release notes.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
