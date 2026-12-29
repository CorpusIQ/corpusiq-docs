---
title: "Umputun CC Thingz - Claude Code Plugin Toolbox Setup"
description: "umputun/cc-thingz: 0.6K combined installs across 17 listings; a Claude Code plugin marketplace of hooks, skills and commands for planning and review."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/umputun-cc-thingz-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "code review", "planning", "release"]
---

# Umputun CC Thingz - Setup Guide

**Source:** [umputun/cc-thingz](https://www.skills.sh/umputun/cc-thingz) via skills.sh - 0.6K combined installs across 17 indexed listings; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 506 stars, MIT license, `master` branch, last pushed 2026-12-24, plugins each carrying skills under `plugins/<plugin>/skills/<skill>/SKILL.md`, 92 files.
**Category:** Claude Code plugins (planning, review, release, thinking, workflow, brainstorming)
**Quality Tier:** 🟠 Orange. 17 of 17 sampled skills, 3 scanners each: 48 Pass, 2 Warn, 1 Fail.

umputun/cc-thingz is an opinionated Claude Code toolbox: hooks, skills and commands organized as a marketplace of independent plugins. The 17 indexed listings span planning, review, release tools, thinking tools and workflow helpers, plus a skill-eval hook that forces skill evaluation before every response.

The repository is a personal toolbox the author actually uses, some pieces multiple times a day. It installs as a Claude Code plugin marketplace, and each plugin can also be copied by hand into a Claude Code config directory.

## Installation

The README installs via Claude Code plugin slash commands; it carries no `npx skills add` line. The skills.sh listing command is:

```bash
npx skills add umputun/cc-thingz
```

Add the marketplace, then install the plugins you want:

```text
/plugin marketplace add umputun/cc-thingz
/plugin install brainstorm@umputun-cc-thingz
/plugin install review@umputun-cc-thingz
/plugin install planning@umputun-cc-thingz
/plugin install release-tools@umputun-cc-thingz
/plugin install thinking-tools@umputun-cc-thingz
/plugin install skill-eval@umputun-cc-thingz
/plugin install workflow@umputun-cc-thingz
```

Test a plugin locally with `claude --plugin-dir plugins/brainstorm`, or copy the folders into your Claude Code config directory by hand. Manual installs need the `${CLAUDE_PLUGIN_ROOT}` references inside SKILL.md files pointed at local paths, and a restart of Claude Code for changes to take effect.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| root-cause-investigator | 154 | 5-Why root cause analysis that drills from symptoms to fundamental causes. |
| dialectic | 151 | Prove and counter-prove a statement with parallel agents to eliminate confirmation bias. |
| ask-codex | 108 | Consult OpenAI Codex as a second opinion for investigation, debugging or review. |
| exec | 22 | Execute a plan file task by task with isolated subagents and multi-phase review. |
| brainstorm | 22 | Collaborative dialogue that turns ideas into designs through one-at-a-time questions. |
| git-review | 19 | Interactive git diff annotation review in an editor with a feedback loop. |
| writing-style | 15 | Direct, brief technical writing for tickets, PRs and commit messages, no AI-speak. |
| txt-copy | 13 | Copy generated text to the clipboard. |
| pr | 13 | Comprehensive PR or issue review with architecture, tests and scope creep detection. |
| learn | 13 | Save strategic project knowledge to CLAUDE.md, or CLAUDE.local.md for per-checkout notes. |
| last-tag | 13 | Show commits since the last tag in a formatted table. |
| clarify | 13 | Explain user confusion and decide whether it is a real issue. |
| wrong | 12 | Reset and re-evaluate when the current approach is not working. |
| new | 12 | Create a release with auto versioning, release notes and platform detection. |
| md-copy | 12 | Format the final answer as clean markdown and copy it to the clipboard. |
| backlog | 8 | Maintain a deferred-work backlog in docs/backlog/, one file per item. |

The remaining 1 indexed listing is do (1 install), which has no counterpart in the current plugins tree.

## Why This Matters for Hermes Agents

Claude Code plugins are a natural fit for Hermes agents because the skills and hooks are plain files a workflow can borrow directly. This suite is worth knowing for the patterns, not just the tools: the exec skill runs a plan task by task with isolated subagents and a multi-phase review that always finishes with a reported summary, which mirrors how a careful agent should close out autonomous work.

The review plugin pushes the same discipline: PR review with scope creep detection, and an interactive diff annotation loop that lets a human correct the agent before it re-runs. The thinking tools add adversarial checks, from a parallel-agent dialectic to a 5-Why root cause drill, so conclusions get tested rather than asserted. The skill-eval hook is a small but pointed idea: force the agent to evaluate available skills before answering, instead of defaulting to a generic response.

## Usage

| You say | What happens |
|---|---|
| "Review this PR" | Loads pr, which analyzes architecture, tests and scope creep, then drafts a review comment. |
| "Brainstorm a feature" | Loads brainstorm and runs the four-phase dialogue from understand to next steps. |
| "Execute my plan" | Loads exec and runs the plan task by task with subagents, review and a final summary. |
| "What changed since the last release" | Loads last-tag and shows commits since the tag in a table. |
| "Save what we learned this session" | Loads learn and writes strategic knowledge to CLAUDE.md. |
| "Prove or disprove this claim" | Loads dialectic and runs opposing agents before synthesizing a conclusion. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/umputun/cc-thingz/master/plugins/thinking-tools/skills/root-cause-investigator/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/umputun/cc-thingz/master/plugins/planning/skills/exec/SKILL.md | head -8
```

After installing, check the plugin is present under the Claude Code plugins directory and read its SKILL.md for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| root-cause-investigator | Pass | Pass | Pass |
| dialectic | Pass | Pass | Pass |
| ask-codex | Pass | Pass | Pass |
| exec | Pass | Pass | Warn |
| brainstorm | Pass | Pass | Pass |
| git-review | Pass | Pass | Pass |
| writing-style | Pass | Pass | Pass |
| txt-copy | Pass | Pass | Pass |
| pr | Pass | Pass | Warn |
| learn | Pass | Pass | Pass |
| last-tag | Pass | Pass | Pass |
| clarify | Pass | Pass | Pass |
| wrong | Pass | Pass | Pass |
| new | Pass | Pass | Fail |
| md-copy | Pass | Pass | Pass |
| backlog | Pass | Pass | Pass |
| do | Pass | Pass | Pass |

The sample covers 17 of 17 indexed listings, with 48 Pass, 2 Warn and 1 Fail across the three scanners. The two Warn cells land in exec and pr (Snyk), and the single Fail cell lands in new (Snyk). All 17 listings were sampled, so the security picture is complete for this snapshot.

## Limitations

- Snapshot data, verified 2026-12-29: 601 combined installs across 17 indexed listings; 506 GitHub stars; MIT; last pushed 2026-12-24. Counts drift over time.
- The default branch is `master`, not `main`; the raw URLs in this guide use `master`.
- Install commands use the `/plugin` marketplace flow; the skills.sh listing command is not present in the README.
- One indexed listing, do, has no matching directory in the current plugins tree.
- Manual installs require editing `${CLAUDE_PLUGIN_ROOT}` references inside SKILL.md files to local paths, and a Claude Code restart.
- The pr skill needs the `gh` CLI, and git-review needs an editor overlay such as agterm, tmux or kitty.

## Related

- [Hyfdev Skills - Adversarial Review and Dev Workflows Setup](/hermes/skills/catalog/hyfdev-skills-setup)
- [Ruben Agent Skills - Git and Session Workflow Setup](/hermes/skills/catalog/rubenflamshepherd-ruben-agent-skills-setup)
- [Git Workflow Skill - Git Best Practices Agent Skill Setup](/hermes/skills/catalog/lufox-digital-git-workflow-skill-setup)
- [Claude Code Thinking Skills - Mental Models Setup](/hermes/skills/catalog/cc-thinking-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the plugins a job needs; the full marketplace is several independent pieces.
- Update via `/plugin` Marketplaces, then Update marketplace; the Installed update path uses a cache that can go stale.
- Enable auto-update on the marketplace to refresh the catalog each session.
- Set `PLANNING_DISABLE_REVDIFF=1` before a remote session so the plan review overlay does not block on a host terminal you cannot see.
- Restart Claude Code after manual installs for changes to take effect.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
