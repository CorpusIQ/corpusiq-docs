---
title: "ClaudeSkillz - Curated Claude Code Skill Collection Setup"
description: "jackspace/claudeskillz: 6,033 combined installs across 96 indexed listings, an archived collection of 260+ Claude Code skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/claudeskillz-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "skill collection", "curated skills"]
---

# ClaudeSkillz - Setup Guide

**Source:** [jackspace/claudeskillz](https://www.skills.sh/jackspace/claudeskillz) via skills.sh - 6,033 combined installs across 96 indexed listings; first seen 2026-12-04

**GitHub:** [jackspace/claudeskillz](https://github.com/jackspace/claudeskillz), 16 stars, MIT license, branch master, last pushed 2026-08-04, archived. The repository is read-only; its README points users to Claude Code plugin marketplaces and native skill registries instead.

**Category:** Skill Collection - an archived, read-only library of Claude Code skills.

**Quality Tier:** 🟡 Yellow. 12 of 96 skills sampled: 32 Pass, 4 Warn, 0 Fail verdicts across the three scanners. Gen Agent Trust Hub returned Warn on network-diagnostics and exploratory-data-analysis, and Snyk returned Warn on firecrawl-scraper and markitdown.

ClaudeSkillz is a curated collection of 260+ Claude Code skills spanning development, cloud and infrastructure, scientific computing, and automation. Each skill ships as a folder with a human-readable SKILL.md, a token-optimized SKILL.json, and often a README, and the repository backs a static selector site that generates install scripts. skills.sh indexes 96 of the listings.

The repository was archived in August 2026 and is now read-only. The README is explicit that the content is a late-2025 snapshot that has drifted: some skills pin out-of-date library versions and a few document APIs that have since changed, and a number of skills were harvested from other authors (marked with a `_suffix` on the directory name).

## Installation

```bash
# Clone and copy the skills you want (Linux/macOS)
git clone https://github.com/jackspace/ClaudeSkillz.git temp-repo
cp -r temp-repo/skills/docker-helper ~/.claude/skills/
rm -rf temp-repo

# Or download a single skill as a tarball
curl -L https://github.com/jackspace/ClaudeSkillz/archive/master.tar.gz | tar xz --strip=2 ClaudeSkillz-master/skills/docker-helper
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| base-ui-react | 263 | Base UI (@base-ui-components/react) setup, patterns, Radix migration, Tailwind v4 and shadcn styling. |
| repository-analyzer | 241 | Codebase analysis into docs: structure, languages, frameworks, dependencies, technical debt. |
| rapid-prototyper | 223 | Minimal working prototypes for idea validation, single-file when possible. |
| hugo | 186 | Static site builds with Hugo: scaffolding, themes, Tailwind v4, CMS, and deployment. |
| windows-expert | 163 | Windows, PowerShell and WSL interop guidance for cross-platform work. |
| network-diagnostics | 148 | Automated network troubleshooting and diagnostics for WSL and Linux. |
| cloudflare-nextjs | 116 | Next.js on Cloudflare Workers via OpenNext, including migration and bindings. |
| firecrawl-scraper | 114 | Firecrawl v2 API knowledge for scraping and crawling sites into markdown. |
| context-manager | 109 | Permanent memory storage for decisions, blockers, context and procedures. |
| better-chatbot-patterns | 94 | Reusable chatbot implementation patterns: validators, tool abstraction, workflows. |
| exploratory-data-analysis | 87 | Explore and summarize datasets before modeling. |
| markitdown | 86 | Convert files to markdown. |

This table lists the 12 skills skills.sh sampled for security, which are also the highest-installed. The remaining 84 indexed skills cover Cloudflare products, scientific Python packages, and database integrations.

## Why This Matters for Hermes Agents

The value for a Hermes agent is reference material, not fresh tooling. repository-analyzer turns an unfamiliar codebase into a documented map of structure, languages, frameworks and technical debt - useful before a Hermes session dives into a new repository. context-manager provides an external-memory pattern for decisions, blockers and preferences, which maps onto a Hermes session's own need to persist context across turns. base-ui-react and cloudflare-nextjs document concrete, version-specific setups (Base UI render-prop patterns, Next.js on Cloudflare Workers via OpenNext) that are easier to read than to reconstruct from memory. Because the repository is archived, treat the skills as a snapshot to consult, not a dependency to install and expect to stay current.

## Usage

| You say | What happens |
|---|---|
| "Analyze this repository" | repository-analyzer documents structure, languages, frameworks and technical debt. |
| "Prototype this idea quickly" | rapid-prototyper builds a minimal, single-file working prototype. |
| "Remember this decision" | context-manager stores it in permanent memory and recalls it later. |
| "Build a static site" | hugo scaffolds and configures a Hugo site with themes, a CMS, and deployment. |
| "Deploy this Next.js app to Cloudflare" | cloudflare-nextjs handles the OpenNext migration, wrangler config, and bindings. |

## Verification

```bash
# Confirm a skill landed after copying
ls ~/.claude/skills/base-ui-react/SKILL.md

# Fetch a raw skill at the default branch (master)
curl -s https://raw.githubusercontent.com/jackspace/ClaudeSkillz/master/skills/base-ui-react/SKILL.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| base-ui-react | Pass | Pass | Pass |
| repository-analyzer | Pass | Pass | Pass |
| rapid-prototyper | Pass | Pass | Pass |
| hugo | Pass | Pass | Pass |
| windows-expert | Pass | Pass | Pass |
| network-diagnostics | Warn | Pass | Pass |
| cloudflare-nextjs | Pass | Pass | Pass |
| firecrawl-scraper | Pass | Pass | Warn |
| context-manager | Pass | Pass | Pass |
| better-chatbot-patterns | Pass | Pass | Pass |
| exploratory-data-analysis | Warn | Pass | Pass |
| markitdown | Pass | Pass | Warn |

Of the 36 sampled cells, 32 are Pass, 4 are Warn, and 0 are Fail, so review network-diagnostics, firecrawl-scraper, exploratory-data-analysis, and markitdown before enabling them.

## Limitations

- Snapshot data, verified 2026-12-04: 6,033 combined installs across 96 indexed listings; 16 GitHub stars; MIT license; last pushed 2026-08-04. Counts drift over time.
- The repository is archived and read-only since August 2026; nothing further will be merged or updated.
- The README warns the content is a late-2025 snapshot with drifted API docs; read a skill before trusting it.
- skills.sh indexes 96 listings while the README claims 260+ skills (261 in the badge), so the exact count varies by how you count; some skills were harvested from other authors and carry a `_suffix`.
- Four of the twelve sampled skills carry a Warn verdict (network-diagnostics, firecrawl-scraper, exploratory-data-analysis, markitdown); none carries a Fail.

## Related

- [Claude Code Skills - Agentic Coding & Skill](/hermes/skills/catalog/claude-code-skills-setup) - the modern Claude Code skills this archived collection predates.
- [Claude Skills Marketplace - Engineering Workflow Setup](/hermes/skills/catalog/claude-skills-marketplace-setup) - the native marketplace route the README recommends instead.
- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup) - a curated Claude Code toolkit directory.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Treat the repo as read-only reference material: the README itself warns the content is a late-2025 snapshot with drifted API docs, so read each skill before trusting it.
- Copy individual skills with `git clone` plus `cp` rather than installing the whole tree; most skills carry both SKILL.md and a token-optimized SKILL.json.
- For anything new, prefer the native `claude plugin marketplace add` route the README recommends over this archived collection.
- Skills harvested from other authors are marked with a `_suffix` on the directory name; credit and licensing sit with the original authors.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
