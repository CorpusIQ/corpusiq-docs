---
title: "skills4sh - Practical Developer Agent Skills Setup"
description: "t4sh/skills4sh: 1.4K combined installs across 8 listings; practical developer skills for project memory, design and verification."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/t4sh-skills4sh-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "developer workflow", "project memory", "skill authoring"]
---

# skills4sh - Setup Guide

**Source:** [t4sh/skills4sh](https://www.skills.sh/t4sh/skills4sh) via skills.sh - 1.4K combined installs across 8 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 5 stars, MIT license, `main` branch, last pushed 2026-12-21, skills under `skills/<name>/SKILL.md` with per-skill `agents/`, `references/` and `assets/` folders plus a `.security/` manifest per skill (192 files).
**Category:** Developer workflow / skill authoring
**Quality Tier:** 🟠 Orange. 8 of 8 sampled skills, 3 scanners each: 16 Pass, 6 Warn, 2 Fail.

skills4sh is a small, opinionated suite of practical skills for developers and their agents: preserve project understanding across sessions, archive Discord media, screenshot local dev sites, build Eleventy sites, and author and audit agent skills. The flagship skill, init-rulebook, keeps one personal rulebook that every agent loads.

The repo is unusual for how much release and security discipline it carries: pre-commit hooks, CodeQL, gitleaks, Dependabot pins, branch protection drift checks, per-skill `.security/` manifests, and a pinned guardskills scanner. Two indexed listings, figma-to-code and code-to-figma, were retired from the tree (see .agent-memory/decisions/retire-figma-skills.md) but still carry install counts on skills.sh.

## Installation

```bash
npx skills@latest add t4sh/skills4sh --skill agent-memory --copy
```

Replace `agent-memory` with any skill name. To browse without installing, or to install everything:

```bash
npx skills@latest add t4sh/skills4sh --list
npx skills@latest add t4sh/skills4sh --skill '*' --copy
```

For a global install targeting a specific host:

```bash
npx skills@latest add t4sh/skills4sh --skill agent-memory -g -a codex --copy
```

Supported `--agent` values include `claude-code`, `codex`, `cursor`, `github-copilot`, `grok`, `openclaw` and `universal`. Use `#ref` for branch installs, for example `'t4sh/skills4sh#fix/my-change'`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| agent-memory | 219 | Persist and recall project decisions in reviewable .agent-memory/ markdown shared through Git. |
| discord-harvest | 206 | Archive Discord attachments, images and shared links from bot access, a data package or manual saves. |
| localhost-screenshots | 201 | Screenshot and visually compare pages of a locally running dev site at verified viewport sizes. |
| eleventy-nunjucks | 192 | Build, debug and review Eleventy v3 sites and Nunjucks templates. |
| skill-architect | 172 | Create, audit and refactor portable agent skills (SKILL.md) with clear triggers and verification. |
| figma-to-code | 156 | Retired Figma design skill; no counterpart in the current tree (see repo .agent-memory/decisions/retire-figma-skills.md). |
| code-to-figma | 139 | Retired Figma design skill; no counterpart in the current tree (see repo .agent-memory/decisions/retire-figma-skills.md). |
| init-rulebook | 86 | Load and manage a personal agent rulebook from ~/.agents or a chosen folder, reloaded after compaction. |

No indexed listings fall below the threshold; all 8 appear above.

## Why This Matters for Hermes Agents

init-rulebook solves a real, recurring problem: agent setup accretes a CLAUDE.md here, a Cursor rule there, and "never push without asking" pasted into each. It replaces that with one AGENTS.md index and rule files, always-on, task-conditional or action-gated, reloaded after context compaction so long sessions keep following current rules. That pattern is directly reusable by anyone managing a Hermes profile.

agent-memory is the complement: project decisions, rationale and handoffs live as reviewable markdown in the repo, so a solo developer can resume a project and a team can onboard a colleague. The two skills deliberately separate memory scope from skill-install scope, which is a distinction most agent setups blur.

skill-architect is worth reading for this catalog's own purposes: it codifies how to keep a skill's entry point concise, move detail into references, and separate mechanical validation from behavior that needs a real trial.

## Usage

| You say | What happens |
|---|---|
| "Save why we chose this approach in project memory" | Uses agent-memory to record the decision in .agent-memory/ markdown. |
| "Set up my personal agent rulebook" | Uses init-rulebook to create ~/.agents/AGENTS.md and the startup pointer. |
| "Archive the images from this Discord export" | Uses discord-harvest to save attachments and links locally. |
| "Screenshot my local site at desktop and mobile sizes" | Uses localhost-screenshots to capture and compare viewports. |
| "Debug the layout chain in this Eleventy site" | Uses eleventy-nunjucks to trace templates, filters and the data cascade. |
| "Review this skill: would an agent know when to load it?" | Uses skill-architect to audit triggers, steps and verification. |
| "Give me a handoff for this checkout" | Uses agent-memory to list working files, the last check and the next action. |

## Verification

Confirm the skills exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/t4sh/skills4sh/main/skills/agent-memory/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/t4sh/skills4sh/main/skills/skill-architect/SKILL.md | head -12
```

After installing, run `init-rulebook: status` in a fresh session to confirm the rulebook loads, and check that the skill folders landed in your host's skills directory (`.agents/skills/` for Codex and most hosts).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| agent-memory | Pass | Pass | Fail |
| discord-harvest | Pass | Pass | Warn |
| localhost-screenshots | Pass | Pass | Warn |
| eleventy-nunjucks | Pass | Pass | Fail |
| skill-architect | Pass | Pass | Warn |
| figma-to-code | Pass | Pass | Warn |
| code-to-figma | Warn | Pass | Pass |
| init-rulebook | Pass | Pass | Warn |

The sample covers all 8 indexed listings. Two skills carry a Snyk Fail (agent-memory and eleventy-nunjucks), five carry a Snyk Warn, and code-to-figma carries a Gen Agent Trust Hub Warn. The repo mitigates this with its own security pipeline: CodeQL, gitleaks, Dependabot pins and per-skill .security/ manifests.

## Limitations

- Snapshot data, verified 2026-12-21: 1,371 combined installs across 8 indexed listings; 5 GitHub stars; MIT license; last pushed 2026-12-21. Counts drift over time.
- figma-to-code and code-to-figma carry install counts but have no matching directories in the current tree; the repo retired the Figma skills (see .agent-memory/decisions/retire-figma-skills.md).
- The npm package and custom installer are retired; use the skills CLI or manual copy from a release, and note that a default-branch install follows current development rather than a tagged release.
- Installing a skill does not provision its dependencies; localhost-screenshots needs a running site and browser tooling, and agent-memory works only where you commit .agent-memory/ to Git.
- agent-memory and eleventy-nunjucks carry a Snyk Fail, so read the skills.sh pages and the repo's SECURITY.md before production use.

## Related

- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [GodotPrompter - Godot 4.x Agent Skills Framework](/hermes/skills/catalog/jame581-godotprompter-setup)
- [ngrok Agent Skills - Tunnels, Traffic and Webhooks](/hermes/skills/catalog/ngrok-skills-setup)
- [Simota Agent Skills - 90-Agent Suite Setup Guide](/hermes/skills/catalog/simota-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with init-rulebook: it is the one skill the rest of the suite treats as foundational, and its six modes are stable since 1.0.0.
- Use --copy when installing so each installation stays independent of the source folder.
- Install agent-memory per project, not globally; a global install makes the workflow reusable but does not create one shared memory across projects.
- For reproducibility, install from a signed release tag instead of the default branch when you need a fixed source.
- Read SECURITY.md before trusting the Snyk-failed skills; it documents expected findings for the pinned guardskills scan.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
