---
title: "Shihyuho Skills - Curated Agent Skills Setup"
description: "shihyuho/skills: 0.5K combined installs across 41 listings; a curated collection of agent skills for code review, planning and git workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/shihyuho-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "code review", "planning", "git workflows"]
---

# Shihyuho Skills - Setup Guide

**Source:** [shihyuho/skills](https://www.skills.sh/shihyuho/skills) via skills.sh - 0.5K combined installs across 41 indexed listings; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-12-21, active skills under `skills/<name>/SKILL.md` (14 folders) plus retired skills under `deprecated/<name>/SKILL.md` (9 folders), 168 files.
**Category:** Agent skill authoring, code review, planning and git workflows
**Quality Tier:** 🟠 Orange. 20 of 41 sampled skills, 3 scanners each: 54 Pass, 5 Warn, 1 Fail.

Shihyu Ho publishes a curated collection of agent skills for code review, scope-first planning and git workflows. The active skills ship as a single Claude Code plugin, with Codex and Skills CLI installers alongside. Many skills grew out of the superpowers workflow pattern, and the repo's `docs/` folder carries the design rationale behind each one.

The install index outruns the current tree: skills.sh indexes 41 listings, but the current tree holds 14 active skills plus 9 deprecated ones. Several high-install listings (lessons-learned, ultrabrain, grill-diff and others) have no matching folder in the current tree; their SKILL.md files survive only in git history, so their Use For cells below were recovered from historical commits rather than the live tree.

## Installation

Everything ships as a single plugin. In Claude Code:

```
/plugin marketplace add shihyuho/skills
/plugin install skills@shihyuho-skills
```

In Codex:

```bash
codex plugin marketplace add shihyuho/skills
codex plugin add skills@shihyuho-skills
```

Or with the skills CLI:

```bash
npx skills add shihyuho/skills -g
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| lessons-learned | 107 | Recall reusable lessons before work and capture corrections during and after, keeping project memory in docs/lessons. |
| fanfuaji | 60 | Convert Chinese text between simplified and traditional, regional variants, and Pinyin or Bopomofo phonetics. |
| writing-agents-md | 40 | Create, update, prune or review AGENTS.md and CLAUDE.md, routing each rule to the smallest scope where it still applies. |
| executing-plans-preflight | 37 | Before implementation, auto-detect and fix git state issues such as branch, dirty files and remote sync. |
| agent-install-guide | 34 | Write installation guides other agents can reliably execute, with deterministic, idempotent and verifiable steps. |
| harvest | 27 | Capture project memory from planning files into Obsidian-compatible second-brain notes in docs/notes. |
| skill-design | 26 | Design and refactor agent skills with concise, high-signal instructions and explicit trigger metadata. |
| tldr | 23 | Produce a TL;DR of a given target. |
| e04 | 23 | Decode Chinese typed as Zhuyin keystrokes on an English keyboard into the Chinese the user meant. |
| sdkman | 20 | Run Java, Maven, Gradle and other SDKMAN-managed tools in the environment the project declares. |
| promote-claude-settings | 19 | Promote entries from project-local .claude/settings.local.json into the global settings. |
| cover-branches | 19 | Find branch coverage gaps in changed code and fix them by writing missing tests. |
| ultrabrain | 18 | Drive a personal LLM-maintained wiki at ~/.ultrabrain that compounds knowledge across sessions. |
| grill-diff | 17 | Grill a diff: specialists evaluate findings internally and surface only high-value ones. |
| workflow-orchestration | 12 | Coordinate non-trivial implementation work or modify AGENTS.md and CLAUDE.md. |
| scope-it | 12 | Settle the work's scope from wherever it stands, then stop before implementation. |

The remaining 25 indexed listings range from 1 to 4 installs.

## Why This Matters for Hermes Agents

This collection packages code review and planning discipline as small skills a Hermes agent can pick per job. scope-it settles scope before any code is written, grill-diff grills a diff so only high-value findings reach the user, and cover-branches checks whether changed code is actually covered by tests.

The authoring skills matter for builders who ship their own skills: skill-design and writing-agents-md encode the rules for high-signal skill instructions and correctly scoped AGENTS.md files, and skill-review applies corrections automatically with `--fix`. Those lessons compound into better Hermes skills downstream.

The drift between the install index and the tree is worth noting before you build on any of these skills: several popular listings no longer ship in the current repo, so pin to a working copy rather than assuming the index reflects what installs today.

## Usage

| You say | What happens |
|---|---|
| "Review my skill against the writing guidelines" | Loads skill-review and applies warranted corrections with --fix. |
| "Scope this feature before I build" | Loads scope-it and settles scope, stopping before implementation. |
| "Convert this doc to Taiwan traditional Chinese" | Loads fanfuaji and converts the terminology. |
| "Run my Maven build" | Loads sdkman and applies the project's .sdkmanrc. |
| "Write an AGENTS.md for this repo" | Loads writing-agents-md and routes each rule to the right scope. |
| "Grill my diff before I merge" | Loads grill-diff and surfaces only high-value findings. |

## Verification

Confirm two active skills exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/shihyuho/skills/main/skills/sdkman/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/shihyuho/skills/main/skills/scope-it/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| lessons-learned | Pass | Pass | Pass |
| fanfuaji | Pass | Pass | Pass |
| writing-agents-md | Pass | Pass | Pass |
| executing-plans-preflight | Pass | Pass | Pass |
| agent-install-guide | Pass | Pass | Warn |
| harvest | Pass | Pass | Pass |
| skill-design | Pass | Pass | Pass |
| tldr | Pass | Pass | Warn |
| e04 | Pass | Pass | Pass |
| sdkman | Pass | Pass | Pass |
| promote-claude-settings | Pass | Pass | Pass |
| cover-branches | Pass | Pass | Pass |
| ultrabrain | Pass | Pass | Warn |
| grill-diff | Pass | Pass | Warn |
| workflow-orchestration | Pass | Pass | Pass |
| scope-it | Pass | Pass | Pass |
| tutor | Pass | Pass | Fail |
| skill-review | Pass | Pass | Pass |
| roast-me | Pass | Pass | Pass |
| revisit | Pass | Pass | Warn |

The sample covers 20 of 41 indexed listings, with 54 Pass, 5 Warn and 1 Fail across the three scanners. The single Fail cell lands in tutor under Snyk. The other 21 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-24: 547 combined installs across 41 indexed listings; 0 GitHub stars; MIT; last pushed 2026-12-21. Counts drift over time.
- The install index outruns the tree: lessons-learned, fanfuaji, executing-plans-preflight, agent-install-guide, harvest, skill-design, ultrabrain, grill-diff and workflow-orchestration carry install counts but have no matching folders in the current tree; their SKILL.md files survive only in git history.
- Nine skills under deprecated/ still install when named explicitly but are excluded from the plugin's default set.
- The README documents 14 active skills while skills.sh indexes 41 listings, so the catalog size differs by source.
- Only 20 of the 41 indexed listings carry a sampled security verdict; the rest are unreviewed here.

## Related

- [Coroboros Agent Skills - Claude Code Suite Setup](/hermes/skills/catalog/coroboros-agent-skills-setup)
- [Vercel Open Agents - Cloud Agent Skills Setup Guide](/hermes/skills/catalog/vercel-labs-open-agents-setup)
- [Better Web UI - Frontend Design Skills Setup Guide](/hermes/skills/catalog/aladicf-better-web-ui-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the plugin once to get all active skills; deprecated skills need a named install.
- Prefer the Skills CLI with `-g` for global scope.
- Run skill-review with `--fix` after writing a skill to apply corrections automatically.
- Ask for the result, not the skill name, so the agent routes to the right skill.
- Treat the `docs/` folder as the living rationale; SKILL.md files carry runtime rules only.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
