---
title: "2ykwang Agent Skills - Commit and PR Workflows Setup"
description: "2ykwang/agent-skills: 0.9K combined installs across 19 listings; commit, PR, docs and review workflow skills for AI coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/2ykwang-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "git workflow", "pull requests", "code review"]
---

# 2ykwang Agent Skills - Setup Guide

**Source:** [2ykwang/agent-skills](https://www.skills.sh/2ykwang/agent-skills) via skills.sh - 0.9K combined installs across 19 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 19 stars, MIT license, `main` branch, last pushed 2026-12-02, each skill is a Claude Code plugin (`plugins/<name>/skills/SKILL.md`) mirrored under a top-level `skills/` dir, 190 files.
**Category:** Developer workflow (git history, commits, pull requests, docs, code review, HTML visualization)
**Quality Tier:** 🟠 Orange. 19 of 19 sampled skills, 3 scanners each: 46 Pass, 10 Warn, 1 Fail.

2ykwang/agent-skills is a collection of task-scoped skills for AI coding agents, centered on commit and pull request hygiene plus documentation and review. The indexed listings cover tracing git history, splitting and fixing up commits, drafting PRs, generating HTML code review reports, QA lists and visualizations, and triaging Django tickets. Each skill is packaged as a Claude Code plugin and mirrored as a plain skill folder.

The suite is notable for its read-only discipline: several skills explicitly never open or push a PR, and they state what they are not for, so an agent picks the right tool instead of overreaching. Five indexed listings (github-review-pr, github-review-issue, github-review-check-duplicate, github-create-issue and django-triage) carry install counts but have no matching folder in the current repository tree.

## Installation

The GitHub README documents two install paths. Install the whole suite, or one skill by name:

```bash
npx skills add 2ykwang/agent-skills
npx skills add 2ykwang/agent-skills --skill code-history
```

As a Claude Code plugin marketplace:

```bash
claude plugin marketplace add 2ykwang/agent-skills
claude plugin install code-history@2ykwang-agent-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| html-visual | 538 | Generate an interactive single-file HTML visualization, from mockups and ERDs to flowcharts, dashboards, timelines and mindmaps. |
| write-pr | 94 | Draft a pull request title and body from the branch diff and commit history, following the project's PR template. |
| ralph-loop-template | 71 | Generate an iterable checklist prompt file for Ralph Loop from a plan file or the conversation, and output the ready /ralph-loop command. |
| docs | 30 | Write and maintain project documentation under docs/generated, with create, update and staleness-check commands. |
| code-history | 27 | Trace the git history of a function, pattern or file to find when and why it changed and the intent behind each edit. |
| django-ticket-triage | 23 | Analyze a Django Trac ticket and produce a triage recommendation with duplicate search, related PRs and affected source. |
| quick-pr | 19 | Split a minor unrelated change into its own worktree and open a PR without interrupting the current flow. |
| decision-board | 18 | Render an interactive HTML board to pick among comparable options side by side and return the picks as JSON. |
| code-review-report | 15 | Turn code changes into a single-file HTML review report pairing the diff with design decisions, tradeoffs and review points. |
| github-review-pr | 13 | Listed by skills.sh but absent from the current repository tree and README. |
| github-review-issue | 11 | Listed by skills.sh but absent from the current repository tree and README. |
| github-review-check-duplicate | 11 | Listed by skills.sh but absent from the current repository tree and README. |
| github-create-issue | 10 | Listed by skills.sh but absent from the current repository tree and README. |
| create-qa-list | 10 | Turn code, specs or a PR into a QA test-case list a non-developer can run, exported as CSV or an HTML report. |
| commit-split | 10 | Split a pile of uncommitted changes into context-scoped commits, down to hunks within a single file. |

The remaining 4 indexed listings range from 2 to 8 installs.

## Why This Matters for Hermes Agents

Clean commit history and a well-formed PR are where agent work gets judged, yet they are easy to get wrong: a mixed-topic diff, a fixup that lands in the wrong commit, or a PR body that ignores the template. This suite gives a Hermes agent small, well-scoped skills for each of those steps, so it can split changes by context, fold review fixes into the right commit, and draft a PR that matches the project's conventions. The code-history and review-report skills add the evidence a reviewer needs, while html-visual and decision-board render choices visually instead of describing them. The skills are explicit about what they will not do, which keeps an agent from rewriting committed history or opening PRs unprompted.

## Usage

| You say | What happens |
|---|---|
| "Split these changes into clean commits" | Loads commit-split and groups the diff into context-scoped commits, down to hunks. |
| "Fold this fix into the original commit" | Loads commit-fixup and absorbs the edit into the right commit via fixup and autosquash. |
| "Write the PR title and description" | Loads write-pr and drafts ready-to-paste PR text from the diff and commit history. |
| "When was this function added and why?" | Loads code-history and traces the change to the commit or PR that introduced it. |
| "Make a review report for my changes" | Loads code-review-report and writes a single-file HTML report with the diff plus context. |
| "Turn this spec into QA test cases" | Loads create-qa-list and exports a runnable test-case list as CSV or HTML. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/2ykwang/agent-skills/main/skills/html-visual/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/2ykwang/agent-skills/main/skills/write-pr/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| html-visual | Pass | Pass | Pass |
| write-pr | Pass | Pass | Pass |
| ralph-loop-template | Pass | Pass | Pass |
| docs | Pass | Pass | Pass |
| code-history | Pass | Pass | Warn |
| django-ticket-triage | Pass | Pass | Warn |
| quick-pr | Pass | Pass | Pass |
| decision-board | Pass | Warn | Warn |
| code-review-report | Pass | Pass | Pass |
| github-review-pr | Pass | Pass | Warn |
| github-review-issue | Pass | Pass | Warn |
| github-review-check-duplicate | Pass | Pass | Warn |
| github-create-issue | Pass | Pass | Pass |
| create-qa-list | Pass | Pass | Warn |
| commit-split | Pass | Pass | Pass |
| instruction-eval | Pass | Pass | Warn |
| commit-fixup | Pass | Pass | Pass |
| worth-building | Pass | Pass | Pass |
| django-triage | Pass | Fail | Warn |

The sample covers all 19 indexed listings, with 46 Pass, 10 Warn and 1 Fail across the three scanners. The single Fail lands on django-triage in the Gen Agent Trust Hub, and the 10 Warn cells sit mostly in Socket and Snyk. Re-check the skills.sh security pages before relying on any of these in production.

## Limitations

- Snapshot data, verified 2026-12-29: 924 combined installs across 19 indexed listings; 19 GitHub stars; MIT; last pushed 2026-12-02. Counts drift over time.
- Five indexed listings (github-review-pr, github-review-issue, github-review-check-duplicate, github-create-issue, django-triage) have no counterpart in the current repository tree, so their install counts outrun the tree.
- quick-pr requires Claude Code, and instruction-eval spawns `claude -p` subprocesses to run its before-and-after arms.
- A few skills (html-visual, decision-board, create-qa-list, instruction-eval) generate HTML and run scripts, so review their assets before trusting them.

## Related

- [PR Lens - Visual Code Understanding Skill Setup](/hermes/skills/catalog/coldteadotai-pr-lens-setup)
- [Jackchuka Skills - GitHub Chores and Daily Loop Setup](/hermes/skills/catalog/jackchuka-skills-setup)
- [Adrian Browning Agent Skills - PR Review and TDD Setup](/hermes/skills/catalog/adrianbrowning-agent-skills-setup)
- [Dot Agent Skills - Coding Agent Workflow Setup](/hermes/skills/catalog/siviter-xyz-dot-agent-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; a short skill list routes more reliably.
- Ask for the result, not the skill name, and let the agent pick the right workflow skill.
- Pair commit-split with write-pr so a clean diff becomes a clean PR body.
- Read a skill's "not for" clause before invoking it, since several skills decline to rewrite history or push.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
