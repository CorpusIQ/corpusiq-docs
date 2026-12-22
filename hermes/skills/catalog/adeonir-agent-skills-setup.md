---
title: "Adeonir Agent Skills - Coding Agent Suite Setup"
description: "adeonir/agent-skills: 2.0K combined installs across 57 listings; skills for AI coding agents across spec, git, docs, design and note workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/adeonir-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "spec-driven development", "code review", "notes", "workflow"]
---

# Adeonir Agent Skills - Setup Guide

**Source:** [adeonir/agent-skills](https://www.skills.sh/adeonir/agent-skills) via skills.sh - 2.0K combined installs across 57 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 9 stars, no LICENSE file (the README states MIT), `main` branch, last pushed 2026-12-20, 33 skills in `skills/engineering/`, `skills/product/` and `skills/productivity/` (299 files).
**Category:** Software engineering / product workflow agent skills
**Quality Tier:** 🟠 Orange. 20 of 57 sampled skills, 3 scanners each: 43 Pass, 12 Warn, 5 Fail.

Adeonir Agent Skills is a personal collection of skills for AI coding agents, built on the open Agent Skills standard. Each skill packages a `SKILL.md` with YAML frontmatter that tells the agent when to activate, markdown that tells it what to do, and supporting references and scripts that load on demand to keep context small.

The suite spans engineering, product and productivity work. Engineering covers spec-driven development, git-helpers, code review, debugging, TDD and task splitting. Product covers brainstorm, brief, copywriting, craft-ui, design-md-builder, epic-tracker, research, storytelling and write-docs. Productivity covers notes, handoff, wrap-up, rule-creator, anti-slop and plain-spoken. The README's flow diagram connects them into one path from idea to shipped pull request.

The install index and the tree have drifted: 57 listings are indexed, but the tree holds 33 current skills. Several high-install listings (docs-writer, design-builder, brainstorming, notes, design-brief, project-index, session-notes) are legacy names that map onto current or removed skills; the guide grounds each against the skill's own description.

## Installation

Install the whole collection with the Skills CLI:

```bash
npx skills add adeonir/agent-skills
```

Or install a single skill:

```bash
npx skills add adeonir/agent-skills/<skill-name>
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| spec-driven | 289 | Spec-driven feature work with traceable acceptance criteria, design, tasks and user acceptance testing. |
| git-helpers | 213 | Conventional commits, pull request creation and pull request merging. |
| docs-writer | 172 | Product and technical documents through guided discovery: project PRDs, feature PRDs, design docs, positioning docs and ADRs. |
| debug-tools | 120 | Evidence-led debugging from investigation to a verified fix, including slowdowns and leaks. |
| design-builder | 109 | Greenfield design pipeline: explore a visual direction, then author and refine the visual identity in DESIGN.md. |
| epic-tracker | 97 | Roadmap and delivery artifacts (epics, tasks, spikes, bugs) tracked in Linear or GitHub. |
| wrap-up | 67 | End-of-session persistence of the session's work to Obsidian as session and daily notes. |
| project-index | 65 | Generates an .agents/ directory with project overview and deep codebase analysis for AI agents. |
| brainstorming | 60 | Structured idea exploration from vague to a direction, or pressure-testing an existing idea or plan. |
| handoff | 59 | Conversation handoff scoped to the current project, for resuming work in a later session. |
| notes | 48 | Obsidian notes for projects, challenges, achievements, transcriptions, companies and job applications. |
| rule-creator | 47 | Writes standing agent rules at project or user level, from a convention or an existing rule. |
| copywriting | 45 | Copy for brand, editorial, product, UX, conversion and informational surfaces. |
| session-notes | 41 | Obsidian notes for projects, technical challenges, brag documents, meeting transcriptions and company tracking via MCPVault. |
| review-lens | 40 | Confidence-scored code review in quick and deep modes, checked against the spec. |
| design-brief | 39 | Visual identity development and validation through the DESIGN.md schema and CLI. |

The remaining 41 indexed listings range from 1 to 38 installs.

## Why This Matters for Hermes Agents

The value here is the connected workflow, not any single skill. The README maps a feature from brainstorm and brief through research, write-docs, epic-tracker, design-md-builder, craft-ui, copywriting, spec-driven, review-lens and git-helpers, with dotted arrows for optional handoffs. An agent that adopts the flow inherits the handoff points instead of re-deriving them per task.

The engineering core is worth the install on its own. spec-driven keeps acceptance criteria traceable from spec to delivery, and review-lens scores findings and checks the change against its spec, which closes the loop that most coding agents leave open.

The productivity layer (handoff, wrap-up, take-notes, session-retro) encodes memory hygiene: checkpoint mid-task, persist end-of-session notes to Obsidian, and propose environment changes from what went wrong. For agents that run long multi-session projects, that is the difference between resuming and restarting.

## Usage

| You say | What happens |
|---|---|
| "Plan this feature and implement it" | Runs spec-driven to specify, design, task and implement with acceptance criteria traceability. |
| "Commit this and open a PR" | Runs git-helpers for conventional commits, pull request creation and merging. |
| "Review this diff against the spec" | Runs review-lens in quick or deep mode with confidence-scored findings. |
| "Write the PRD for this product" | Runs write-docs (indexed as docs-writer) to produce the project or feature PRD. |
| "Save my session notes to Obsidian" | Runs wrap-up to persist session and daily notes, or take-notes for project and challenge notes. |
| "Stress-test this idea before we build" | Runs brainstorming to explore a blank space or pressure-test an existing plan. |
| "Add a standing rule to the project" | Runs rule-creator to write a project or user level rule, or split an oversized memory file. |

## Verification

Confirm the two highest-install skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/adeonir/agent-skills/main/skills/engineering/spec-driven/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/adeonir/agent-skills/main/skills/engineering/git-helpers/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| spec-driven | Pass | Pass | Warn |
| git-helpers | Pass | Pass | Fail |
| docs-writer | Pass | Pass | Warn |
| debug-tools | Pass | Pass | Warn |
| design-builder | Pass | Pass | Warn |
| epic-tracker | Pass | Pass | Warn |
| wrap-up | Pass | Pass | Fail |
| project-index | Pass | Pass | Fail |
| brainstorming | Pass | Pass | Pass |
| handoff | Pass | Pass | Fail |
| notes | Pass | Pass | Warn |
| rule-creator | Pass | Pass | Warn |
| copywriting | Pass | Pass | Warn |
| session-notes | Pass | Pass | Pass |
| review-lens | Pass | Pass | Warn |
| design-brief | Pass | Pass | Warn |
| craft-ui | Pass | Pass | Fail |
| product-naming | Pass | Pass | Warn |
| brainstorm | Pass | Pass | Pass |
| skill-reliability | Pass | Pass | Warn |

The sample covers 20 of 57 listings: every row passes the Gen Agent Trust Hub and Socket, 12 rows carry a Snyk Warn and five (git-helpers, wrap-up, project-index, handoff, craft-ui) carry a Snyk Fail. The skills run git, python3 and bun through Bash, so review the scripts before unattended use.

## Limitations

- Snapshot data, verified 2026-12-22: 1,965 combined installs across 57 indexed listings; 9 GitHub stars; no LICENSE file (README states MIT); last pushed 2026-12-20. Counts drift over time.
- The install index lists 57 names while the tree holds 33 skills; docs-writer, design-builder, brainstorming, notes, design-brief, project-index and session-notes are legacy names with no matching directory in the current tree.
- Several skills declare Claude Code conventions (allowed-tools, argument-hint, OpenAPI agent files), which other SKILL.md-capable agents may read but not enforce.
- git-helpers requires the GitHub MCP server or gh, and the Obsidian skills require the Obsidian app and CLI running.
- The GitHub license field is empty (no LICENSE file) while the README states MIT; treat licensing as unresolved before redistributing.

## Related

- [GSD Core - Spec-Driven Development Workflow Skills](/hermes/skills/catalog/gsd-core-setup)
- [rar-skills (robsonrung) - Agent Engineering Skills Setup](/hermes/skills/catalog/rar-skills-setup)
- [Matt Pocock Skills - Engineering Workflows Setup](/hermes/skills/catalog/timschoch-mattpocock-skills-setup)
- [Anti-Slop - AI Copywriting Quality Skill](/hermes/skills/catalog/anti-slop-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Adopt the README flow wholesale rather than a single skill; the handoff order is where most of the value sits.
- Treat the indexed legacy names as pointers to current skills: docs-writer to write-docs, notes to take-notes, design-builder and design-brief to the DESIGN.md pipeline.
- Keep skill references on disk and let them load on demand; the frontmatter is designed to minimize context.
- Run git-helpers only after review-lens findings are resolved, matching the README's arrow order.
- For a first install, grab spec-driven, git-helpers and wrap-up; they cover the start, middle and end of most coding sessions.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
