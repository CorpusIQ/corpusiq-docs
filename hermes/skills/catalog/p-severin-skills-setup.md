---
title: "p-severin Skills - Scraping and Engineering Suite Setup"
description: "p-severin/skills: 2.9K combined installs across 28 listings; agent skills for web scraping, Scrapy, engineering workflows, learning, and productivity."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/p-severin-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "web scraping", "scrapy", "engineering"]
---

# p-severin Skills - Setup Guide

**Source:** [p-severin/skills](https://www.skills.sh/p-severin/skills) via skills.sh - 2.9K combined installs across 28 indexed listings; first seen Dec 14, 2026 (evening sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-12-14, skills under `skills/<domain>/<name>/` plus an always-on `plain-talk` plugin
**Category:** Web scraping, Scrapy, and engineering workflow skills
**Quality Tier:** 🟠 Orange - Snyk flags three sampled skills with Fail, on a zero-star repo.

`p-severin/skills` is a catalog of agent skills and always-on plugins for people who use coding agents. The suite is organized by domain: scraping, engineering, learning, and productivity. The scraping cluster is the core, covering the whole Scrapy lifecycle from scouting a site, through building and deploying a spider, to diagnosing a failing run.

Alongside the skills, the repo ships a `plain-talk` plugin with always-on plain-language rules for user-facing messages, installed through each harness CLI rather than the skills CLI. The author distributes the same suite across Claude Code, Codex, Cursor, Grok Build, Pi, and Antigravity marketplaces.

## Installation

Install skills with the skills CLI and plugins with each harness CLI:

```bash
npx skills add p-severin/skills --list
npx skills add p-severin/skills --skill <name>
npx skills add p-severin/skills --skill <name> -g
```

The `plain-talk` plugin installs separately per harness, for example `claude plugin marketplace add p-severin/skills --scope user` then `claude plugin install plain-talk@p-severin-skills --scope user`. Codex prompts you to trust the hooks on next start, and Cursor installs the plugin through its Marketplace.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| web-scraping-ops | 225 | Diagnose a failing scraper run or audit one before the data is trusted. |
| web-scraping-scout | 223 | Scout a site before a scraper is built or redesigned. |
| web-scraping-references | 223 | Load the shared scraping reference when another scraping skill needs it. |
| kolbs-reflection | 222 | Run a Kolb cycle reflection through Experience, Reflection, Abstraction, and Experiment. |
| scrapy-deploy | 221 | Deploy or schedule an existing Scrapy project. |
| scrapy-build | 221 | Create a Scrapy project, add a domain or spider, or migrate to web-poet. |
| show-the-change | 215 | Propose a change in code, UI, configuration, or process when the result is hard to picture. |
| plain-talk | 161 | Toggle always-on plain-language rules for user-facing messages. |
| web-scraping-simple | 152 | A simple web scraping path for one-off requests. |
| web-scraping-pipeline-design | 152 | Design a scraping pipeline before building it. |
| hook-setup | 119 | Set up or repair Python or JS/TS pre-commit hooks. |
| to-contract-tickets | 62 | Turn a plan or spec into tracker tickets whose interface and rules are fixed in a code contract before implementation. |
| step-by-step | 61 | Walk through a task with two or more open decisions or trade-offs step by step. |
| skill-refine | 61 | Audit, test or improve an existing agent skill from feedback or traces. |
| skill-create | 61 | Create a new agent skill from notes, links, a real task or project artifacts. |
| refine-md | 61 | Trim and restructure a README or human-facing Markdown doc with verified commands. |
| issue-loop | 61 | Drain a dependency graph of GitHub issues into verified, merged PRs across isolated worktrees. |
| project-statement | 58 | Write a project statement (indexed listing with no matching directory in the current tree). |
| write-digica-readme | 58 | Write a Digica-style README (indexed listing with no matching directory in the current tree). |
| obsidian-notes | 58 | Find, create, edit, summarize or organize notes in an Obsidian vault. |
| mlflow-analyzer | 58 | Analyze MLflow runs (indexed listing with no matching directory in the current tree). |
| crawlee-build | 58 | Build a Crawlee scraper (indexed listing with no matching directory in the current tree). |

The remaining 6 indexed listings range from 1 to 57 installs (anki-flashcards 57, show-value 36, generate-flashcards 9, anki-export 9, show-change 6, emil-engineering-vocabulary 1).

## Why This Matters for Hermes Agents

The scraping cluster is the reason to care. web-scraping-scout, scrapy-build, scrapy-deploy, and web-scraping-ops form a complete lifecycle that starts before the scraper exists and ends with auditing a failing run before trusting the data. For a Hermes agent that touches scraping, that is the difference between a thrown-together spider and a reviewed pipeline.

The engineering cluster is also directly useful. issue-loop drains a dependency graph of GitHub issues into merged PRs across isolated worktrees and fresh CLI agent sessions, and to-contract-tickets turns a plan or spec into tracker tickets whose interface and test names are fixed in a code contract before implementation.

The plain-talk plugin is a small but notable pattern: always-on rules for user-facing messages, enforced through each harness's hook system rather than a skill the user must remember to invoke.

## Usage

| You say | What happens |
|---|---|
| "Scout this site before we scrape it" | web-scraping-scout checks auth, pagination, parsers, and proxies. |
| "Create a Scrapy project for this domain" | scrapy-build creates the project and adds the spider. |
| "Deploy my Scrapy project" | scrapy-deploy deploys or schedules the existing project. |
| "My scraper run failed" | web-scraping-ops diagnoses the failing run. |
| "Set up pre-commit hooks" | hook-setup configures Python or JS/TS pre-commit hooks. |
| "Turn this plan into tickets" | to-contract-tickets writes tracker tickets from a fixed contract. |

## Verification

Probe the skills before installing. The web-scraping-scout skill and the README both return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/p-severin/skills/main/skills/scraping/web-scraping-scout/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/p-severin/skills/main/README.md | head -20
```

Skills live under `skills/<domain>/<name>/SKILL.md`, and the `plain-talk` plugin under `plugins/plain-talk/`. Confirm the skill you want exists in the current tree before installing.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-14) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| web-scraping-ops | Pass | Pass | Warn |
| web-scraping-scout | Pass | Pass | Fail |
| web-scraping-references | Pass | Pass | Warn |
| kolbs-reflection | Pass | Pass | Pass |
| scrapy-deploy | Pass | Pass | Warn |
| scrapy-build | Pass | Pass | Fail |
| show-the-change | Pass | Pass | Pass |
| plain-talk | Pass | Pass | Warn |
| web-scraping-simple | Pass | Pass | Warn |
| web-scraping-pipeline-design | Pass | Pass | Pass |
| hook-setup | Pass | Pass | Warn |
| to-contract-tickets | Pass | Pass | Warn |
| step-by-step | Pass | Pass | Pass |
| skill-refine | Pass | Pass | Pass |
| skill-create | Pass | Pass | Warn |
| refine-md | Pass | Pass | Pass |
| issue-loop | Pass | Warn | Fail |
| project-statement | Pass | Pass | Pass |
| write-digica-readme | Pass | Pass | Pass |
| obsidian-notes | Pass | Pass | Pass |

The sample covers 20 of 28 indexed listings. web-scraping-scout and scrapy-build carry Snyk Fail, and issue-loop carries a Socket Warn plus Snyk Fail, so review those three before production use.

## Limitations

- Snapshot data, verified 2026-12-14: 2,909 combined installs across 28 indexed listings; 0 GitHub stars; MIT; last pushed 2026-12-14. Counts drift over time.
- The install index outruns the tree: web-scraping-simple, web-scraping-pipeline-design, project-statement, write-digica-readme, mlflow-analyzer, crawlee-build, and several small tail listings carry install counts but have no matching directory in the current tree.
- The repo is zero-star and single-author, so the suite has not seen broad independent testing.
- Scraping skills do not remove legal obligations; the suite's references cover legal and ethics considerations but the user is responsible for target-site compliance.
- The `plain-talk` plugin installs through harness hooks, which Codex and Grok Build handle differently from the skills CLI path.

## Related

- [Scrapfly Skills - Web Scraping Suite Setup](/hermes/skills/catalog/scrapfly-skills-setup)
- [Oxylabs Agent Skills - Web Scraping Suite Setup](/hermes/skills/catalog/oxylabs-agent-skills-setup)
- [Crawl4AI Skill - Web Crawling and Scraping Setup](/hermes/skills/catalog/lancelin111-crawl4ai-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Follow the lifecycle order: scout, build, deploy, then ops when a run fails.
- Install skills with `--skill <name>` and `-g` for user scope, and reserve the `--list` flag for browsing.
- The `plain-talk` plugin is separate from the skills; install it through your harness CLI, not `npx skills`.
- For Anki decks, anki-flashcards ships its own `json_to_apkg.py` conversion script.
- Treat the tail listings without a tree counterpart as index-only entries until they reappear in the repo.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
