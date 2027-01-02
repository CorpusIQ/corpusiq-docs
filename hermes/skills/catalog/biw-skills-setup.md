---
title: "Biw Skills - Coding Agent Workflow Setup"
description: "biw/skills: 3.8K combined installs across 9 listings; developer workflow skills for PR review, logging, SEO, Cloudflare previews and profiling."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/biw-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "pr review", "logging", "seo", "electron"]
---

# Biw Skills - Setup Guide

**Source:** [biw/skills](https://www.skills.sh/biw/skills) via skills.sh - 3.8K combined installs across 9 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 2 stars, MIT license, `main` branch, last pushed 2026-12-17, one skill per top-level folder (`skills/<skill>/SKILL.md` with references, an `agents/openai.yaml` and scripts), 85 files.
**Category:** Developer workflow automation (PR review, logging, SEO audits, Cloudflare previews, Electron profiling, Conductor setup)
**Quality Tier:** 🟡 Yellow. 9 of 9 sampled skills, 3 scanners each: 21 Pass, 3 Warn, 0 Fail.

biw/skills is a personal collection of installable skills for coding agents. Nine skills are indexed on skills.sh; the repository tree also carries several skills the index does not list (git-worktree, cli-first-lookup, cloudflare-cost-review, jelly-splash-level-design and local-browser). The indexed set focuses on pull-request review automation, durable logging, SEO audits, Cloudflare preview infrastructure and Electron performance profiling.

The two most-installed skills anchor a review workflow: conductor-setup configures a Conductor workspace, while review-fix-address-bots integrates a PR base, runs persistent read-only reviewers, fixes and re-reviews findings, then closes GitHub review-bot feedback loops. The README also documents a git-worktree skill for isolated task worktrees in Codex and Claude Code, though that skill is not part of the indexed listings.

## Installation

Install every indexed skill with the skills CLI:

```bash
npx skills add biw/skills
```

The README carries no per-skill flag, but it documents a global install for its git-worktree skill (not an indexed listing) so the skill is available in both Codex and Claude Code:

```sh
npx skills add . --skill git-worktree --agent codex claude-code --global --yes
```

In Codex the Conductor skill is invoked as `$conductor-setup`; in Claude Code a skill is triggered by its folder name, such as `/git-worktree`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| conductor-setup | 1,212 | Configure .conductor/settings.toml, migrate legacy conductor.json, and set up local/cloud Conductor workspace scripts, env vars, files and caches. |
| review-fix-address-bots | 1,195 | Integrate the PR base, run persistent read-only reviewers, fix and re-review findings, validate, address review bots and compare model quality. |
| detailed-pr-description | 800 | Assess test coverage or draft/update GitHub PR descriptions with context, risks, follow-up work, code references and validation results. |
| better-logging | 498 | Design durable, queryable operation outcome events for HTTP, IPC, tRPC, jobs, startup flows and queues. |
| address-review-bots | 57 | Close GitHub PR review-bot feedback loops for Claude, Devin and similar AI reviewers after a push. |
| setup-cloudflare-pr-previews | 24 | Set up, audit or repair Cloudflare Workers PR previews with aliased URLs, branch-isolated D1 databases, migrations, binding injection and PR-close cleanup. |
| electron-flamegraph | 22 | Profile Electron main-process CPU usage, generate launch commands, analyze .cpuprofile files and identify fixes. |
| audit-improve-seo | 18 | Audit and improve technical and on-page SEO, including metadata, structured data, sitemaps, robots, canonicals and social images. |
| conductor-workspaces | 1 | No counterpart in the current repository tree; the listing is not described in the README or the skill index. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

Most coding agents stop at writing the code, but the work after the push is where pull requests actually merge: reviewers post feedback, descriptions need context, and nothing ships without a clean review loop. This suite packages that tail as small, task-scoped skills, so a Hermes agent can run persistent reviewers, fix the findings and re-review before handoff instead of leaving a bot thread open.

The non-review skills cover the same pattern of closing a loop a bare model leaves open: better-logging makes failures and latency queryable instead of guessable, electron-flamegraph turns a slow main process into a .cpuprofile with named fixes, and setup-cloudflare-pr-previews turns preview environments into a repeatable, cleaned-up workflow.

For builders, the suite is honest about its scope. It is one author's personal set, MIT licensed and small (2 stars, 85 files), and one listing (conductor-workspaces) has no source in the current tree, so treat that entry as unresolved rather than an advertised capability.

## Usage

| You say | What happens |
|---|---|
| "Set up Conductor for this repo" | Loads conductor-setup and configures .conductor/settings.toml, migrating legacy conductor.json and wiring local/cloud workspaces. |
| "Review and fix my open PR" | Loads review-fix-address-bots and runs persistent read-only reviewers, then fixes and re-reviews the findings. |
| "Write a review-ready PR description" | Loads detailed-pr-description and drafts the description with risks, follow-up work and focused code references. |
| "Add queryable logging to this flow" | Loads better-logging and designs operation outcome events for the flow's HTTP, IPC or queue paths. |
| "Set up Cloudflare PR previews" | Loads setup-cloudflare-pr-previews and wires aliased URLs, branch-isolated D1 databases and PR-close cleanup. |
| "Why is my Electron app's main process slow" | Loads electron-flamegraph and profiles .cpuprofile files to identify actionable fixes. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/biw/skills/main/skills/conductor-setup/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/biw/skills/main/skills/review-fix-address-bots/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| conductor-setup | Pass | Pass | Pass |
| review-fix-address-bots | Pass | Pass | Warn |
| detailed-pr-description | Pass | Pass | Pass |
| better-logging | Pass | Pass | Pass |
| address-review-bots | Pass | Pass | Warn |
| setup-cloudflare-pr-previews | Pass | Pass | Pass |
| electron-flamegraph | Pass | Pass | Warn |
| audit-improve-seo | Pass | Pass | Pass |
| conductor-workspaces | not parsed | not parsed | not parsed |

The sample covers all 9 indexed listings with 21 Pass, 3 Warn and 0 Fail across the three scanners. The three Warn cells land in review-fix-address-bots, address-review-bots and electron-flamegraph (Socket). conductor-workspaces returned no parsed verdict, so its security posture is unknown here.

## Limitations

- Snapshot data, verified 2027-01-01: 3,827 combined installs across 9 indexed listings; 2 GitHub stars; MIT; last pushed 2026-12-17. Counts drift over time.
- conductor-workspaces carries an install count but has no directory in the current repository tree, so it cannot be reviewed from source here.
- The repository tree holds five skills the index does not list: git-worktree, cli-first-lookup, cloudflare-cost-review, jelly-splash-level-design and local-browser.
- Only 9 of the repository's 13 skill directories are indexed on skills.sh, while the README documents 13 available skills.
- conductor-workspaces returned "not parsed" for all three security scanners.

## Related

- [Adrian Browning Agent Skills - PR Review and TDD Setup](/hermes/skills/catalog/adrianbrowning-agent-skills-setup)
- [Wkentaro Agent Skills - GitHub and Review Workflow Setup](/hermes/skills/catalog/wkentaro-agent-skills-setup)
- [Cadence - PR Review and Issue Triage Setup](/hermes/skills/catalog/cadence-setup)
- [Review Loop Skill - Continuous Code Review Discipline](/hermes/skills/catalog/review-loop-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills a job needs; the nine indexed skills span unrelated domains, so a full install makes a long, mixed-purpose skill list.
- Pair review-fix-address-bots with detailed-pr-description so a fixed PR also ships a review-ready description.
- conductor-setup is the highest-install skill and the entry point for Conductor workspace configuration.
- The repo ships a skill template at templates/skill and a validate-skills workflow, useful if you adapt these skills.
- Do not rely on conductor-workspaces until it reappears in the repository source.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
