---
title: "SkillBox - Utility Agent Skills Setup"
description: "antjanus/skillbox: 1.0K combined installs across 21 listings; utility skills for React, design, research and release automation."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/antjanus-skillbox-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "react", "design", "research", "release"]
---

# SkillBox - Setup Guide

**Source:** [antjanus/skillbox](https://www.skills.sh/antjanus/skillbox) via skills.sh - 1.0K combined installs across 21 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 2 stars, no LICENSE file, `main` branch, last pushed 2026-12-11, skills at `skills/<name>/SKILL.md` with 16 directories in the current tree (115 files).
**Category:** Utility skills / developer workflow
**Quality Tier:** 🟡 Yellow. 20 of 21 sampled skills, 3 scanners each: 54 Pass, 6 Warn, 0 Fail.

SkillBox is a curated collection of utility skills for Claude Code and other agents, published by Ant Janus. It bundles 21 skills for React component structure, color and typography systems, UI/UX design, deep research, semantic-release automation, terminal and localhost capture, session and roadmap tracking, and skill authoring itself. Every skill ships an activation eval set, and the collection is designed to auto-activate from triggers rather than require configuration.

The collection is notable for eating its own dog food: generate-skill builds new SKILL.md files to the collection's own quality standard, and rate-skill grades them, so the authoring loop is self-referential. The README frames the collection as 16 documented skills while the skills.sh index lists 21, a drift worth knowing before you count.

## Installation

```bash
npx skills add antjanus/skillbox
npx skills add antjanus/skillbox@track-session
npx skills add antjanus/skillbox -g
npx skills list
```

For manual install, clone the repo and symlink `skills/*` into `~/.claude/skills/`. The skills CLI auto-detects the agent and installs to the correct location.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| generate-skill | 91 | Interactive SKILL.md builder with eight phases and a required eval set. |
| rate-skill | 90 | Grade a SKILL.md A-F with weighted scores and paste-ready patches. |
| track-session | 89 | Track, save, resume and recover long-running sessions in SESSION_PROGRESS.md. |
| ideal-react-component | 83 | Seven-section React component layout plus hooks antipatterns. |
| setup-semantic-release | 80 | Automated versioning via conventional commits, commitlint and semantic-release. |
| screenshot-local | 80 | Screenshot local dev servers and HTML with shot-scraper. |
| track-roadmap | 71 | Plan, update, audit and resume a project ROADMAP.md. |
| record-tui | 67 | Record terminal demos as GIFs or MP4s with VHS. |
| color-system | 56 | Curated light and dark palettes plus WCAG/APCA contrast guidance. |
| code-review | 54 | Multi-agent code review of local changes; an earlier name of the review-changes workflow, absent from the current tree. |
| deep-research | 50 | Multi-source web research with cited synthesis. |
| typography | 39 | Type systems, scales, rhythm and a readability floor. |
| local-first-app | 37 | Local-first single-user app feature set backed by SQLite. |
| track-qa | 33 | Deprecated manual-QA checklist skill; retired portfolio-wide, use hands-on verification instead. |
| git-worktree | 32 | Work on multiple branches at once with git worktrees; absent from the current tree. |
| ui-ux-design | 21 | Interaction states, accessibility contracts, IA, hierarchy and design tokens. |

The remaining 5 indexed listings range from 1 to 13 installs.

## Why This Matters for Hermes Agents

SkillBox's value is breadth with a quality bar: each skill ships an activation eval set, so the collection is tested for whether it actually triggers, not just whether it reads well. The self-referential authoring pair (generate-skill and rate-skill) means the quality standard is encoded in the collection itself, which is the strongest signal that the guidance is maintained. For a Hermes agent, the React, color, typography and design skills are a coherent frontend stack that activates from natural language, and the track-session and track-roadmap pair covers the exact long-running, resumable work a Hermes session needs. The drift between the 16 documented skills and the 21 indexed listings is a reminder to verify what a repo actually ships before relying on its install count.

## Usage

| You say | What happens |
|---|---|
| "Create a skill for my team's release checklist" | Uses generate-skill to build a SKILL.md with an eval set. |
| "Rate this skill I wrote" | Uses rate-skill to grade it A-F with weighted scores and patches. |
| "Save my progress before I close this" | Uses track-session to checkpoint SESSION_PROGRESS.md. |
| "Review my changes before I commit" | Uses review-changes for a multi-agent local code review. |
| "Set up automated versioning" | Uses setup-semantic-release for conventional commits and releases. |
| "Screenshot my localhost app" | Uses screenshot-local to capture the dev server with shot-scraper. |
| "Research the tradeoffs of X vs Y" | Uses deep-research for multi-source cited synthesis. |

## Verification

Confirm the skills exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/antjanus/skillbox/main/skills/track-session/SKILL.md | head -12
```

After installing, run `npx skills list` to confirm the skills landed in the expected directory.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| generate-skill | Pass | Pass | Pass |
| rate-skill | Pass | Pass | Pass |
| track-session | Warn | Pass | Pass |
| ideal-react-component | Pass | Pass | Pass |
| setup-semantic-release | Pass | Pass | Warn |
| screenshot-local | Pass | Pass | Warn |
| track-roadmap | Pass | Pass | Pass |
| record-tui | Pass | Pass | Warn |
| color-system | Pass | Pass | Pass |
| code-review | Pass | Pass | Pass |
| deep-research | Pass | Pass | Warn |
| typography | Pass | Pass | Pass |
| local-first-app | Pass | Pass | Pass |
| track-qa | Pass | Pass | Pass |
| git-worktree | Pass | Pass | Warn |
| ui-ux-design | Pass | Pass | Pass |
| discuss | Pass | Pass | Pass |
| ai-features | Pass | Pass | Pass |
| reflect | Pass | Pass | Pass |
| remember | Pass | Pass | Pass |

The sample covers 20 of 21 indexed listings; review-changes is not in the verdict set. track-session carries a Warn on the Gen Agent Trust Hub, and five listings carry a Snyk Warn, with no Fail across the sample. The skills run local dev tools (shot-scraper, VHS, semantic-release) and web fetches, so review any skill that touches a shell or the network before production use.

## Limitations

- Snapshot data, verified 2026-12-19: 1,008 combined installs across 21 indexed listings; 2 GitHub stars; no LICENSE file; last pushed 2026-12-11. Counts drift over time.
- The README states MIT licensing while GitHub reports no LICENSE file, so treat the repo as source-available rather than clearly permissively licensed.
- The index outruns the tree: code-review, track-qa, git-worktree, reflect and remember have install counts and verdicts but no directories in the current tree; they resolve at earlier commits.
- track-qa is deprecated, and remember points to /track-session resume instead; do not build new workflows on them.
- The README documents 16 skills while the index lists 21, so the two sources disagree on the current roster.

## Related

- [Liuchiawei Agent Skills - Frontend and 3D Craft Setup](/hermes/skills/catalog/liuchiawei-agent-skills-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [Pete K Agent Skills - UI Development and Tuning Setup](/hermes/skills/catalog/petekp-agent-skills-setup)
- [CC Polymath - Atomic Skills Discovery Setup Guide](/hermes/skills/catalog/rand-cc-polymath-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let skills auto-activate from triggers; invoke explicitly with /skill-name only when you want a specific behavior.
- Combine track-roadmap with track-session to plan the milestone and checkpoint the current task.
- Run `npx skills check` periodically to see whether installed skills have updates.
- Read a skill's Gotchas section before relying on it; that is the highest-value content an agent cannot infer.
- For new skills, follow the collection's own standard: trigger-rich description, a Do Not Use clause, and an EVAL.md eval set.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
