---
title: "Claude Skills Marketplace - Community Agent Skills Setup"
description: "beshkenadze/claude-skills-marketplace: 0.6K combined installs across 33 listings; community Agent Skills for development, iOS, and accessibility."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/beshkenadze-claude-skills-marketplace-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "ios", "developer tools"]
---

# Claude Skills Marketplace - Setup Guide

**Source:** [beshkenadze/claude-skills-marketplace](https://www.skills.sh/beshkenadze/claude-skills-marketplace) via skills.sh - 0.6K combined installs across 33 indexed listings; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 4 stars, no LICENSE file, `main` branch, last pushed 2026-07-05, one skill per folder under `skills/<category>/<skill>/SKILL.md` across development, enterprise, document, utility, meta and creative categories, 73 files.
**Category:** Agent Skill marketplace (development, iOS, accessibility, document, utility and meta skills)
**Quality Tier:** 🟠 Orange. 20 of 33 sampled skills, 3 scanners each: 49 Pass, 9 Warn, 2 Fail.

claude-skills-marketplace is a community marketplace of Claude Agent Skills by beshkenadze, organized packages of instructions, scripts and resources that extend Claude's capabilities. It groups skills into development, enterprise, document, utility, meta and creative categories, and ships templates plus docs for authoring new skills.

The repo doubles as a reference for the Agent Skills format itself: it documents progressive disclosure, the SKILL.md metadata fields, and best practices for writing skills, alongside a set of ready-to-use iOS, Gitea, Python and accessibility skills.

## Installation

The skills.sh listing command is:

```bash
npx skills add beshkenadze/claude-skills-marketplace
```

The README carries no skills CLI command; it documents manual install instead. Place a skill directory in `~/.claude/skills/` for personal use across all projects, or in `.claude/skills/` for a single project.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| gitea-tea | 265 | Manage a Gitea instance from the terminal via the tea CLI. |
| zenstack | 28 | Define ZenStack access policies and use the enhanced Prisma ORM with ZModel schemas, auth() and tRPC. |
| wget-reader | 23 | Fetch and read remote data from URLs when an agent needs to download content. |
| swiftui-developer | 20 | Write SwiftUI apps for iOS and macOS, manage state and build Apple platform UIs. |
| ios-design-review | 18 | Review iOS code for Apple HIG compliance, accessibility and design implementation. |
| gitea-wiki | 17 | Create, update and manage Gitea wiki pages from an agent. |
| ios-hig-reference | 15 | Reference Apple Human Interface Guidelines rules and best practices. |
| safe-rm | 14 | Replace rm -rf with a guarded delete that refuses protected system, config and project paths. |
| research-guide | 14 | Research best practices, guides and libraries with documentation and recommendations. |
| skill-creator | 13 | Create new Claude Agent Skills from a template with metadata and structure. |
| meeting-notes | 13 | Turn meeting transcripts into organized notes with action items, decisions and key points. |
| ios-swiftui-generator | 13 | Generate SwiftUI components that follow Apple HIG. |
| ios-design-workflow | 13 | Run the full iOS design workflow from idea to implementation. |
| code-reviewer | 13 | Review code for quality, security and best practices. |
| python-uv | 12 | Manage Python with uv instead of pip or virtualenv. |
| biome | 12 | Lint and format TypeScript and React with Biome. |

The remaining 17 indexed listings range from 2 to 11 installs.

## Why This Matters for Hermes Agents

This marketplace is most useful to builders as a working library of small, single-purpose skills in the exact shape Hermes consumes: a SKILL.md plus optional scripts and reference files, invoked on demand. The iOS cluster alone gives an agent a design reviewer, a SwiftUI generator, a developer and an HIG reference, so a Hermes agent can both write and self-check Apple platform code from one install.

The developer tools cover real friction points: safe-rm guards against destructive deletes, python-uv and biome replace pip/virtualenv and ESLint/Prettier, and gitea-tea plus gitea-wiki give an agent a terminal path to self-hosted Git. The meta cluster (skill-creator, verify-known-issues) is a loop that authors and then sanity-checks skills, which matters for anyone maintaining a fleet of agents.

The trade-off is review depth: the sample carries 9 Warn and 2 Fail cells, and 13 of 33 listings have no sampled verdict at all, so treat installs here as community code to audit rather than a curated vendor catalog.

## Usage

| You say | What happens |
|---|---|
| "Review my SwiftUI code against Apple HIG" | Loads ios-design-review and checks the code for HIG compliance and accessibility. |
| "Generate a login form in SwiftUI" | Loads ios-swiftui-generator and scaffolds HIG-compliant components. |
| "Clean up my Python environment" | Loads python-uv to manage the environment with uv instead of pip. |
| "Set up linting for my React project" | Loads biome to replace ESLint and Prettier with a single fast linter. |
| "Turn this meeting recording into notes" | Loads meeting-notes and structures action items, decisions and key points. |
| "Make a new skill for my team" | Loads skill-creator and authors a SKILL.md from the template. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/beshkenadze/claude-skills-marketplace/main/skills/development/gitea-tea/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/beshkenadze/claude-skills-marketplace/main/skills/utility/safe-rm/SKILL.md | head -8
```

After installing, confirm the skill directory is present under the agent skills folder and read the SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| gitea-tea | Warn | Pass | Warn |
| zenstack | Pass | Pass | Warn |
| wget-reader | Pass | Pass | Warn |
| swiftui-developer | Pass | Pass | Pass |
| ios-design-review | Pass | Pass | Pass |
| gitea-wiki | Pass | Pass | Warn |
| ios-hig-reference | Pass | Pass | Pass |
| safe-rm | Pass | Pass | Pass |
| research-guide | Pass | Pass | Warn |
| skill-creator | Pass | Pass | Pass |
| meeting-notes | Pass | Pass | Pass |
| ios-swiftui-generator | Pass | Pass | Pass |
| ios-design-workflow | Pass | Pass | Warn |
| code-reviewer | Pass | Pass | Pass |
| python-uv | Pass | Pass | Fail |
| biome | Pass | Pass | Warn |
| verify-known-issues | Pass | Pass | Warn |
| skill-with-scripts | Fail | Pass | Pass |
| markdown-formatter | Pass | Pass | Pass |
| json-schema | Pass | Pass | Pass |

The sample covers 20 of 33 indexed listings, with 49 Pass, 9 Warn and 2 Fail across the three scanners. The two Fail cells land in python-uv (Snyk) and skill-with-scripts (Gen Agent Trust Hub). The other 13 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-25: 639 combined installs across 33 indexed listings; 4 GitHub stars; no LICENSE file; last pushed 2026-07-05. Counts drift over time.
- Only 20 of the 33 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- No LICENSE file in the repo, so treat the code as unlicensed until you confirm terms with the author.
- The README documents manual install into `~/.claude/skills/` or `.claude/skills/`; it does not describe a skills CLI or plugin install path.
- Some skills ship scripts (safe-rm.sh, worktree.sh, wiki-helper.sh); review them before running.

## Related

- [CC Polymath - Atomic Skills Discovery Setup Guide](/hermes/skills/catalog/rand-cc-polymath-setup)
- [AISkillStore Marketplace - Agent Skills Setup Guide](/hermes/skills/catalog/aiskillstore-marketplace-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)
- [dev-agent-skills - Git, GitHub and Skill Authoring Setup](/hermes/skills/catalog/fvadicamo-dev-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time by copying its folder into `~/.claude/skills/`; a short skill list routes more reliably.
- Pair ios-swiftui-generator with ios-design-review so generated components get an HIG check in the same run.
- Use skill-creator plus verify-known-issues as a feedback loop when authoring your own skills.
- Review the safe-rm script before relying on it for protected-path deletion.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
