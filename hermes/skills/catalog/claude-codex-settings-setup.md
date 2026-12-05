---
title: "Claude Codex Settings - Configs, Plugins and Hooks Setup"
description: "fcakyon/claude-codex-settings: 5,816 combined installs across 96 indexed listings, configs, plugins, hooks and skills for Claude Code, Codex and Cursor."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/claude-codex-settings-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "codex", "plugin configs"]
---

# Claude Codex Settings - Setup Guide

**Source:** [fcakyon/claude-codex-settings](https://www.skills.sh/fcakyon/claude-codex-settings) via skills.sh - 5,816 combined installs across 96 indexed listings; first seen 2026-12-04

**GitHub:** [fcakyon/claude-codex-settings](https://github.com/fcakyon/claude-codex-settings), 1,225 stars, Apache-2.0 license, branch main, last pushed 2026-12-04, not archived. 1,788 files in the tree: configs under `.claude/`, `.codex/`, `.gemini/` and `.cursor-plugin/`, plus plugin directories that each bundle skills, hooks, commands or agents.

**Category:** Configuration and Plugins - Claude Code, Codex and Cursor configs, hooks, agents and skills.

**Quality Tier:** 🟠 Orange. 12 of 96 skills sampled: 32 Pass, 3 Warn, 1 Fail verdicts across the three scanners. Snyk returned Fail on setup and Warn on tavily-usage, paper-search-usage, and agent-browser.

claude-codex-settings is a settings and configs repository, not a standalone skills collection. It bundles battle-tested configuration for Claude Code, Claude Desktop, OpenAI Codex, Cursor and Antigravity CLI: JSON settings, output styles and a statusline script under `.claude/`, TOML configs and rules under `.codex/`, Gemini and Antigravity settings under `.gemini/`, and plugin marketplaces for each tool. On top of those configs it ships plugin directories that add skills, slash commands, hooks, agents and MCP servers, plus Kimi, MiniMax and GLM API settings so those providers can back the same tools.

The 96 skills.sh listings are the SKILL.md files inside those plugins - the browser automation skill, office-format skills from Anthropic and OpenAI (docx, pdf, pptx, xlsx, slides, spreadsheet), Cloudflare, MongoDB, Stripe, Supabase, and the Vercel and frontend-design suites. A set of `sync-*.sh` scripts under `.github/scripts/` pulls many of these in from upstream vendor repositories rather than hand-maintaining them.

## Installation

```bash
# Claude Code: add the marketplace, then install a plugin
claude plugin marketplace add fcakyon/claude-codex-settings
claude plugin install humanize@claude-settings

# Codex CLI
codex plugin marketplace add fcakyon/claude-codex-settings
codex plugin add simplify@claude-settings

# Individual skills via the skills CLI
npx skills add https://github.com/fcakyon/claude-codex-settings/tree/main/plugins/code-review --skill '*'
```

Install only the plugins you need; the README lists each one with its per-tool install command.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| tavily-usage | 978 | Tavily web search and URL content extraction commands. |
| anthropic-frontend-design | 260 | Art direction and distinctive visual identity for a new UI direction. |
| paper-search-usage | 167 | Search papers across arXiv, PubMed, IEEE and Scopus, or resolve a DOI. |
| agent-browser | 152 | Drive a browser: navigate, click, fill, extract, screenshot and manage tabs. |
| vercel-react-best-practices | 140 | Vercel's React best-practices guidance for components and performance. |
| openai-frontend-design | 121 | Image-led visual concepts and concept-fidelity implementation. |
| vercel-composition-patterns | 121 | Vercel's React composition patterns for component design. |
| setup | 111 | Configure auth or MCP integration for Azure, gcloud, GitHub, Overleaf, Tavily and others. |
| web-design-guidelines | 106 | Guidelines for reviewing web interface design. |
| gcloud-usage | 104 | GCloud logs, Cloud Logging queries and GCP observability. |
| vercel-react-view-transitions | 104 | Vercel's React View Transitions API guidance. |
| vercel-react-native-skills | 98 | Vercel's React Native skill set. |

This table lists the 12 skills skills.sh sampled for security, which are also the highest-installed. The remaining 84 indexed listings cover Cloudflare, MongoDB, Stripe, Supabase, OpenShip, Overleaf and more.

## Why This Matters for Hermes Agents

For a Hermes agent this repository is a configuration layer as much as a skill source. The `.claude/CLAUDE.md` and `AGENTS.md` files carry shared agent guidance that a Hermes session can adopt as its own operating rules, and the hooks (humanize, the GitHub commit and PR guards, intelligent-compact) enforce behavior at write time rather than relying on prompt adherence. agent-browser gives the agent a real browser with a snapshot-and-ref workflow, useful when a task needs form filling, screenshots or DOM extraction that a text-only scrape cannot reach. The office-format skills add scripted document handling with validation. The Kimi, MiniMax and GLM settings let the same tooling run against non-Anthropic model providers, which matters for cost and availability.

## Usage

| You say | What happens |
|---|---|
| "Search the web for this" | tavily-usage runs Tavily search and URL content extraction. |
| "Fill this form and screenshot the result" | agent-browser drives a real browser session to interact and capture. |
| "Give this UI a distinctive art direction" | anthropic-frontend-design develops typography and composition for a new direction. |
| "Find papers on this topic" | paper-search-usage searches arXiv, PubMed, IEEE and Scopus. |
| "Block AI-sounding phrasing in my writes" | the humanize hook scans each write and blocks matched buzzwords and marks. |

## Verification

```bash
# Confirm the marketplace is registered (Claude Code)
claude plugin marketplace add fcakyon/claude-codex-settings

# Confirm a bundled skill exists at the pinned branch
curl -s https://raw.githubusercontent.com/fcakyon/claude-codex-settings/main/plugins/humanize/skills/humanize/SKILL.md | head -n 5

# Confirm a bundled config file
curl -s https://raw.githubusercontent.com/fcakyon/claude-codex-settings/main/.codex/config.toml | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| tavily-usage | Pass | Pass | Warn |
| anthropic-frontend-design | Pass | Pass | Pass |
| paper-search-usage | Pass | Pass | Warn |
| agent-browser | Pass | Pass | Warn |
| vercel-react-best-practices | Pass | Pass | Pass |
| openai-frontend-design | Pass | Pass | Pass |
| vercel-composition-patterns | Pass | Pass | Pass |
| setup | Pass | Pass | Fail |
| web-design-guidelines | Pass | Pass | Pass |
| gcloud-usage | Pass | Pass | Pass |
| vercel-react-view-transitions | Pass | Pass | Pass |
| vercel-react-native-skills | Pass | Pass | Pass |

Of the 36 sampled cells, 32 are Pass, 3 are Warn, and 1 is Fail, so review the setup skill before enabling it, and note the Warn verdicts on tavily-usage, paper-search-usage, and agent-browser.

## Limitations

- Snapshot data, verified 2026-12-04: 5,816 combined installs across 96 indexed listings; 1,225 GitHub stars; Apache-2.0 license; last pushed 2026-12-04. Counts drift over time.
- This is a settings and configs repository, not a pure skills collection: most of the 1,788 files are JSON, TOML and plugin scaffolding, and skills.sh only indexes the SKILL.md files inside the plugin directories (96 listings).
- Many bundled skills are pulled from upstream vendor repositories by `.github/scripts/sync-*.sh`, so their content and provenance are governed by those upstream projects; inspect before trusting.
- The sampled skill named `setup` is one of many per-plugin setup skills and carries the only Fail verdict (Snyk); the three Warn verdicts sit on tavily-usage, paper-search-usage and agent-browser.
- Kimi, MiniMax and GLM support ships as alternate settings files such as `.claude/settings-kimi.json`, `.claude/settings-minimax.json` and `.codex/config-zai.toml`, so switching providers swaps the model backend, not the skill set.

## Related

- [Cloudflare Skills - Edge Computing & Workers Platform](/hermes/skills/catalog/cloudflare-skills-setup) - the Cloudflare skills this repo vendors via sync scripts.
- [Agent Browser - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/agent-browser-setup) - the agent-browser skill this repo bundles.
- [Codex - Delegate Coding Tasks to OpenAI Codex CLI](/hermes/skills/catalog/codex-setup) - the Codex CLI whose configs this repo ships.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install only the plugins you need; the README lists each plugin with its per-tool install command rather than a bulk installer.
- Pull shared agent guidance with the `claude-tools:sync-claude-md` command, or symlink the bundled `CLAUDE.md` to `AGENTS.md` for Codex, Cursor and Antigravity.
- To switch model providers, swap the settings file (Kimi, MiniMax or GLM) instead of reinstalling plugins.
- Vendor skills stay current because `sync-*.sh` pulls them from upstream; run the relevant sync script before a job that depends on one.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
