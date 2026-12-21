---
title: "Skills Hub - General Agent Skills Setup"
description: "xiaojiongqian/skills-hub: 0.4K combined installs across 26 listings; general-purpose skills for development, Playwright and novel writing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/xiaojiongqian-skills-hub-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "github", "playwright", "development", "writing"]
---

# Skills Hub - Setup Guide

**Source:** [xiaojiongqian/skills-hub](https://www.skills.sh/xiaojiongqian/skills-hub) via skills.sh - 0.4K combined installs across 26 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 3 stars, MIT license, `main` branch, last pushed 2026-05-07, skills under `skills/<name>/SKILL.md` plus project packs and local link scripts (115 files).
**Category:** General development / multi-purpose agent skills
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 42 Pass, 16 Warn, 2 Fail.

skills-hub is a public general-purpose skills repository following the standard `skills/<name>/SKILL.md` layout, so a single `npx skills add xiaojiongqian/skills-hub` installs the whole set across supported agents. It spans GitHub workflow skills, browser automation, a novel-writing orchestrator, design and architecture thinking, and debugging helpers.

Four skills (design-eye, eng-lead, system-architect and test-philosophy) are migrated from the NatureBlueee/Nature-use-skills repository under MIT, and the README documents a novel-skills PR-check workflow plus a local link script. The index lists 26 entries while the tree holds 18 skill directories; the eight extra listings (playwright-mcp, six novel-* sub-skills and chrome-mcp-remote) carry install counts but no counterpart directory in the current tree.

## Installation

Install the whole repository:

```bash
npx skills add xiaojiongqian/skills-hub
```

Common variants: `npx skills add xiaojiongqian/skills-hub -g` for a global install, `npx skills add xiaojiongqian/skills-hub --skill auto-dev` for a single skill, and `npx skills add xiaojiongqian/skills-hub --list` to preview what the CLI detects. Update installed skills with `npx skills check` then `npx skills update`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| patent-search-cn-us | 212 | Prior-art search and novelty check guidance for CNIPA, USPTO, Google Patents and WIPO. |
| jina-web-fetch | 57 | Fetch webpage text, falling back to the jina.ai proxy when direct access fails. |
| git-pr-merge | 14 | Review, validate and merge a GitHub PR end-to-end with gh and git. |
| gh-fix-ci | 11 | Inspect failing GitHub Actions checks, then plan and implement a fix. |
| firebase-gcp-debug | 10 | Debug Firebase and Google Cloud issues with the firebase and gcloud CLIs. |
| auto-dev | 10 | Autonomous development and debugging in the current worktree with git safety. |
| system-architect | 9 | System architecture thinking from first principles: design, protocols, technology choices. |
| git-sync-dev-submodules | 9 | Fast local dev sync for Git worktrees onto origin/dev. |
| gh-address-comments | 9 | Address review and issue comments on the open GitHub PR via gh. |
| design-eye | 8 | A design-aesthetics operating system for frontend UI and visual direction. |
| test-philosophy | 7 | Testing philosophy and verification design strategy. |
| playwright-mcp | 7 | Listed on skills.sh with no directory in the current skills/ tree. |
| eng-lead | 7 | Engineering leadership from architecture design to runnable code. |
| playwright | 5 | One-shot or reproducible browser automation from the terminal. |
| playwright-interactive | 5 | Persistent Playwright session for iterative web and Electron debugging. |
| novel-orchestrator-main | 4 | End-to-end novel and serial-story creation with continuity and state management. |

The remaining 10 indexed listings range from 1 to 3 installs.

## Why This Matters for Hermes Agents

skills-hub is a broad grab bag, but the quality is in the individual skills rather than the curation. The GitHub cluster (git-pr-merge, gh-fix-ci, gh-address-comments, git-sync-dev-submodules, gh-issue-autodev) covers the PR and CI loop end-to-end, and the auto-dev skill wraps the whole edit-test-fix cycle with explicit git safety rules that block pushes to dev/main by default.

The browser and writing skills show real range: playwright and playwright-interactive split one-shot and persistent sessions cleanly, and novel-orchestrator-main ships a full state-management system for serial fiction with schemas, templates and a continuity auditor. For a Hermes agent, the practical value is a standard skills/ layout that the skills CLI auto-discovers, plus an update loop (npx skills check and update) that keeps installed copies current.

## Usage

| You say | What happens |
|---|---|
| "go auto-dev" | auto-dev edits, tests and debugs in the current worktree while blocking dev/main pushes. |
| "Help me design the UI for this page" | design-eye drives frontend and visual-direction decisions. |
| "Why did this PR's CI fail?" | gh-fix-ci pulls the failing Actions logs and plans a fix after approval. |
| "Merge this PR" | git-pr-merge reviews, validates and merges, or comments and stops on blockers. |
| "Fetch this page that blocks scrapers" | jina-web-fetch tries direct HTTP, then falls back to the jina.ai proxy. |
| "Run a smoke test on this deploy" | smoke-test (manual /smoke-test trigger) runs the documented browser checks. |
| "Continue the next chapter of my novel" | novel-orchestrator-main advances the story and writes state back. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/xiaojiongqian/skills-hub/main/skills/auto-dev/SKILL.md | head -12
```

Confirm the layout at `skills/<name>/SKILL.md` on the `main` branch. To see what the CLI will install, run `npx skills add xiaojiongqian/skills-hub --list` before committing to a full install.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| patent-search-cn-us | Pass | Pass | Warn |
| jina-web-fetch | Pass | Pass | Warn |
| git-pr-merge | Warn | Pass | Warn |
| gh-fix-ci | Pass | Pass | Warn |
| firebase-gcp-debug | Pass | Pass | Pass |
| auto-dev | Pass | Warn | Pass |
| system-architect | Pass | Pass | Pass |
| git-sync-dev-submodules | Pass | Pass | Pass |
| gh-address-comments | Pass | Pass | Warn |
| design-eye | Pass | Pass | Pass |
| test-philosophy | Pass | Pass | Pass |
| playwright-mcp | Pass | Pass | Warn |
| eng-lead | Pass | Pass | Pass |
| playwright | Fail | Warn | Warn |
| playwright-interactive | Pass | Pass | Pass |
| novel-orchestrator-main | Pass | Pass | Pass |
| gh-issue-autodev | Pass | Warn | Warn |
| smoke-test | Fail | Pass | Warn |
| find-skills | Warn | Warn | Warn |
| novel-scene-dramatizer | Pass | Pass | Pass |

The sample covers 20 of 26 indexed listings. It carries 2 Fails (playwright and smoke-test, both on the Gen Agent Trust Hub) and 16 Warns spread across the three scanners, with find-skills carrying Warn on all three. The GitHub and browser skills run gh, git and Playwright against real accounts and sites, so review their scripts before granting access.

## Limitations

- Snapshot data, verified 2026-12-20: 398 combined installs across 26 indexed listings; 3 GitHub stars; MIT license; last pushed 2026-05-07. Counts drift over time.
- The index outruns the tree: playwright-mcp, six novel-* sub-skills and chrome-mcp-remote carry install counts but no directory in the current skills/ tree.
- Four skills are migrated from NatureBlueee/Nature-use-skills under MIT; treat them as third-party-derived content.
- The security sample covers 20 of 26 listings; the other six have no sampled verdicts.
- playwright and smoke-test carry Gen Agent Trust Hub Fails.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [System Design Skills - Reasoning-Driven Architecture](/hermes/skills/catalog/system-design-skills-setup)
- [Agent Architect - Agent System Design Setup](/hermes/skills/catalog/agent-architect-setup)
- [ATXP CLI - Web Agent OAuth and Payments Setup](/hermes/skills/catalog/atxp-cli-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `npx skills add xiaojiongqian/skills-hub --list` first to see what the CLI detects before a full install.
- Use `--skill <name>` to install only what you need, since the index lists more skills than the tree holds.
- Prefer symlink installs (the default) so updates flow through a single canonical copy; use `--copy` for isolated copies.
- Keep `npx skills check` and `npx skills update` in your maintenance loop to stay current with the repo.
- Use playwright for one-shot runs and playwright-interactive only when your agent has a persistent JavaScript REPL.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
