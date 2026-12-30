---
title: "Sugatoray Aiskills - Curated Agent Skills Setup"
description: "sugatoray/aiskills: 1.1K combined installs across 21 listings; curated agent skills for project memory, code review, diagrams, docs and Stata."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sugatoray-aiskills-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "project memory", "code review", "diagrams", "stata"]
---

# Sugatoray Aiskills - Setup Guide

**Source:** [sugatoray/aiskills](https://www.skills.sh/sugatoray/aiskills) via skills.sh - 1.1K combined installs across 21 indexed listings; first seen Dec 30, 2026 (morning sweep)
**GitHub:** 9 stars, MIT license, `master` branch, last pushed 2026-12-08, skills nested by category under `skills/<category>/<skill>/SKILL.md` with flat copies under `.agents/skills/` and `.claude/skills/`, 1,239 files.
**Category:** Curated agent skills (git-native project memory, code review, diagrams, docs, image styles, newsletters, Stata and video)
**Quality Tier:** 🟡 Yellow. 20 of 21 sampled skills, 3 scanners each: 49 Pass, 11 Warn, 0 Fail.

sugatoray/aiskills is a curated collection of agent skills whose flagship is Scrolls, a git-native project-memory system: a small set of markdown files that record what a project decided and did, surviving across sessions and agents. The 21 indexed listings span 1,090 combined installs, and the Scrolls family dominates, with the five top commands (setup, update, hide, unhide and help) at 157 to 159 installs each.

Around Scrolls sit skills for code review, library documentation, network diagrams, image styles, newsletters, personas, Stata recipes and promo video. The repository ships three install paths: the skills CLI, an npm package, and a Claude Code plugin marketplace, with skills laid out both nested by category under `skills/` and as flat copies under `.agents/skills/` and `.claude/skills/` for other agent harnesses.

## Installation

Install the skills CLI route first, which copies editable skill files into your project:

```bash
npx skills add sugatoray/aiskills
npx skills add sugatoray/aiskills --global
```

The GitHub README recommends the `--global` (user-level) form. Two alternates ship alongside it: an npm package (`npm install -g @sugatoray-ai/aiskills`, then `aiskills install --group scrolls --global --agent claude-code`), and a Claude Code plugin (`/plugin marketplace add sugatoray/aiskills`, then `/plugin install scrolls-skills@sugatoray`). The plugin installs the family as a read-only bundle, so installing it and the skills CLI leaves every skill installed twice: pick one.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| scrolls-hide | 159 | Convert a visible docs/scrolls working-memory folder to dotfile-hidden .scrolls, rewriting path references so nothing breaks. |
| scrolls-update | 157 | Refresh the scrolls project memory (STARTER, SPEC, HANDOFF and more) to reflect what happened this session, following per-file rules. |
| scrolls-unhide | 157 | Convert a hidden .scrolls folder back to visible scrolls, rewriting references; the opposite of scrolls-hide. |
| scrolls-setup | 157 | Set up a minimal docs/.scrolls project-memory system with the core memory files plus SCROLLS.md, CLAUDE.md and AGENTS.md pointers. |
| scrolls-help | 157 | Show an example-driven reference for the whole scrolls family, their shared flags and common usage examples. |
| stata-recipes | 28 | Turn a plain-language data or statistics task into correct, runnable Stata code (a .do file), with recipes for ARDL, panel and time-series models. |
| create-lib-docs | 28 | Write verified user documentation for a library, CLI or framework as Markdown pages plus SVG diagrams and llms.txt for AI agents. |
| scrolls-restore | 27 | Restore a scrolls project-memory system from git history, recovering the memory files and pointer stubs without rolling back anything else. |
| scrolls-remove | 27 | Remove a scrolls project-memory system from a git repo, deleting the folder, SCROLLS.md and pointer stubs in one undoable commit. |
| prodigy | 27 | Act as a top performer in a role and produce a five-part playbook: problem framing, delivery approach, pitfalls, principles and a learning plan. |
| network-flow | 27 | Create interactive network and architecture diagrams with moving packets, orthogonal connections and scenario playback, delivered as one HTML file. |
| create-issues-update-pr | 27 | File GitHub issues for work on a branch or PR, grouping related issues under a parent epic, then update the PR title and description. |
| dynamic-promo-video | 25 | Build a short narrated promo or intro video from HTML scenes, zoom and tilt, voiceover and music for a library, app or product. |
| commentdrop | 23 | Add simulated social-media comment overlays to a still image in the floating comment-drop style used in video editing. |
| artwallbg | 23 | Create a vivid illustrated image of a subject in front of a huge spray-painted wall. |
| scrolls-explainer | 22 | Show, copy or rebuild an interactive page that animates what each scrolls command does to the project memory, with keyboard navigation. |

The remaining 5 indexed listings range from 1 to 7 installs.

## Why This Matters for Hermes Agents

The standout here is Scrolls, a git-native project-memory system: a small set of markdown files that record what a project decided and did, surviving across sessions and agents. For a Hermes agent that does not hold long-term memory on its own, a scrolls folder gives each new session a persistent SPEC, PLAN and HANDOFF to resume from instead of re-deriving context.

Beyond memory, the suite covers the loop around it: run-code-review enforces a senior-engineer bar with severity-ranked findings, create-lib-docs writes AI-readable documentation including llms.txt, and network-flow turns architecture into interactive diagrams an agent can actually deliver. The image-style and video skills round it out for visual output.

Because the skills CLI copies editable files into your project, every skill is yours to tune, and the scrolls commands themselves are shell and PowerShell scripts you can inspect before trusting them.

## Usage

| You say | What happens |
|---|---|
| "Set up persistent memory for my project" | Loads scrolls-setup and creates docs/.scrolls with the core memory files plus SCROLLS.md, CLAUDE.md and AGENTS.md pointers. |
| "Record what we just did" | Loads scrolls-update and refreshes the scrolls memory files per their update rules. |
| "Review this PR before I merge" | Loads run-code-review and returns a verdict plus severity-ranked findings with file and line. |
| "Make a diagram of our RAG pipeline" | Loads network-flow and delivers an interactive HTML diagram with moving packets. |
| "Write docs like FastAPI for my CLI" | Loads create-lib-docs and produces Markdown pages, SVG diagrams and llms.txt. |
| "Hide my project memory folder" | Loads scrolls-hide and converts docs/scrolls to .scrolls, rewriting references. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/sugatoray/aiskills/master/skills/scrolls/scrolls-setup/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/sugatoray/aiskills/master/skills/diagrams/network-flow/SKILL.md | head -8
```

After installing, confirm the skill appears in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| scrolls-hide | Pass | Pass | Pass |
| scrolls-update | Pass | Pass | Warn |
| scrolls-unhide | Pass | Pass | Pass |
| scrolls-setup | Pass | Pass | Warn |
| scrolls-help | Pass | Pass | Pass |
| stata-recipes | Pass | Pass | Pass |
| create-lib-docs | Pass | Pass | Pass |
| scrolls-restore | Pass | Pass | Warn |
| scrolls-remove | Pass | Pass | Warn |
| prodigy | Pass | Pass | Pass |
| network-flow | Pass | Pass | Pass |
| create-issues-update-pr | Pass | Pass | Warn |
| dynamic-promo-video | Pass | Pass | Warn |
| commentdrop | Pass | Pass | Warn |
| artwallbg | Pass | Pass | Warn |
| scrolls-explainer | Pass | Pass | Pass |
| run-code-review | Pass | Warn | Warn |
| scrolls-compact | Pass | Pass | Pass |
| meeting-agenda | Pass | Pass | Pass |
| agent-sessions-insight | Pass | Pass | Warn |

The sample covers 20 of 21 indexed listings, with 49 Pass, 11 Warn and 0 Fail across the three scanners. The 11 Warn cells are Snyk flags on nine skills plus run-code-review, which carries both a Socket and a Snyk Warn; no skill registers a Fail. The one listing without a verdict (newsletter-ai) was not sampled, so check its skills.sh security page before relying on it.

## Limitations

- Snapshot data, verified 2026-12-30: 1,090 combined installs across 21 indexed listings; 9 GitHub stars; MIT; last pushed 2026-12-08. Counts drift over time.
- Only 20 of the 21 indexed listings carry a sampled security verdict; newsletter-ai is unreviewed here.
- Skills live under three parallel layouts (skills/, .agents/skills/ and .claude/skills/), which can look duplicated; the skills CLI copies editable files while the plugin bundle is read-only.
- The repository uses the `master` branch, so keep `master` in any raw file URL.
- At 1,239 files the repository is large; the Scrolls skills alone carry many reference and asset files.

## Related

- [Mike Tromba Skills - Agent Skills Collection Setup](/hermes/skills/catalog/miketromba-skills-setup)
- [Shihyuho Skills - Curated Agent Skills Setup](/hermes/skills/catalog/shihyuho-skills-setup)
- [All Agent Skills - Deven Khatri Skill Collection Setup](/hermes/skills/catalog/devenkhatri-all-agent-skills-repo-setup)
- [Dylanfeltus Skills - Research and Design Library Setup](/hermes/skills/catalog/dylanfeltus-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with --skill <name>; the whole family at once makes a long list.
- Run scrolls-setup once, then scrolls-update after every session to keep the project memory current.
- Pick one install path (CLI or plugin); installing both leaves every skill twice.
- Approve the run-code-review verdict before merging; it reports and does not change files unless asked.
- Use the .agents/skills/ copies for non-Claude harnesses that expect a flat skills directory.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
