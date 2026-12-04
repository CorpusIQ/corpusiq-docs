---
title: "Open Agent Hub - Multi-Assistant Skill Library Setup"
description: "guanyang/open-agent-hub: 26,983 combined installs across 96 indexed listings, a zero-dependency CLI for AI coding assistants."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/open-agent-hub-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "skill library", "coding assistants", "zero-dependency"]
---

# Open Agent Hub - Setup Guide

**Source:** [guanyang/open-agent-hub](https://www.skills.sh/guanyang/open-agent-hub) via skills.sh - 26,983 combined installs across 96 indexed listings; first seen 2026-12-04 (Dec 4, 2026 morning sweep)

**GitHub:** [guanyang/open-agent-hub](https://github.com/guanyang/open-agent-hub), 1,015 stars, MIT license, branch main, last pushed 2026-12-04, not archived. 118 SKILL.md files in the tree, 117 under `skills/<name>/` and one template copy under `template/`.

**Category:** Developer Tooling - a CLI that links skills, agents, and slash commands into an assistant workspace.

**Quality Tier:** 🟠 Orange. 10 of 96 skills sampled: 24 Pass, 4 Warn, 2 Fail verdicts across the three scanners. Gen Agent Trust Hub returned a Fail on filesystem-context, Snyk returned a Fail on planning-with-files, and Warns came from Snyk on ui-ux-pro-max plus all three scanners on pptx.

open-agent-hub is a lightweight, zero-dependency CLI tool that manages and activates capabilities for AI coding assistants such as Claude Code, Cursor, Trae, Codex, and Gemini CLI. A single command links Skills (modular prompting), Agents (expert workflow roles), and Commands (slash commands) into a project workspace or a global system configuration. The tree ships 117 skills under `skills/` plus a template copy, and skills.sh indexes 96 of them with 26,983 combined installs.

The skills span file-backed context, file-based planning, memory systems, context compression, UI/UX and frontend design, office document handling (pptx, xlsx, docx, pdf), and workflow roles. What makes it credible is the local-first `oah` CLI: it links files via symlinks into target directories such as `.claude/` or `.codex/`, needs no external runtime, and can sync upstream skill sources with `oah sync`.

## Installation

```bash
# Add all skills from this repository (skills.sh form)
npx skills add guanyang/open-agent-hub

# Add one skill; the README pins the CLI version with @latest
npx skills@latest add guanyang/open-agent-hub --skill remotion

# Or clone and link the built-in zero-dependency CLI (oah)
git clone https://github.com/guanyang/open-agent-hub.git ~/open-agent-hub
cd ~/open-agent-hub
npm link
oah list
oah enable --target=all
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| filesystem-context | 612 | File-backed context: durable scratchpads, tool-output offloading, cross-agent handoff files. |
| planning-with-files | 556 | Persistent planning via task_plan.md, findings.md, and progress.md for multi-step work. |
| ui-ux-pro-max | 513 | UI/UX design intelligence across 10 stacks, with style, palette, and font libraries. |
| frontend-design | 459 | Distinctive, intentional visual design for new UI and redesigns. |
| memory-systems | 418 | Persistent semantic memory, entity tracking, and memory consolidation. |
| context-compression | 388 | Structured summarization and durable handoff summaries for long sessions. |
| pptx | 378 | Create, read, and edit .pptx and .potx slide decks. |
| canvas-design | 353 | Visual art in .png and .pdf documents using design philosophy. |
| web-design-guidelines | 349 | Review UI code against Web Interface Guidelines and accessibility checks. |
| systematic-debugging | 346 | Root-cause debugging before proposing fixes. |

This table lists the 10 skills skills.sh sampled for security, which are also the highest-installed. The remaining 86 indexed skills cover office formats (docx, pdf), Remotion video, Baoyu image and publishing tooling, and workflow roles.

## Why This Matters for Hermes Agents

For a Hermes agent this is a drop-in capability layer. `npx skills add guanyang/open-agent-hub` pulls in file-backed context (filesystem-context), persistent planning (planning-with-files), and memory systems that give long sessions a durable place to park decisions and handoffs. The context-compression skill fits the Hermes session-compaction lane, replacing ad-hoc summaries with structured handoffs that preserve files, risks, and next actions. planning-with-files removes the guess of where a multi-step plan lives, keeping task_plan.md, findings.md, and progress.md on disk where the next turn can recover them. The `oah` CLI links these into `.claude/`, `.codex/`, or a custom directory, so a Hermes agent can activate exactly the skills a workspace needs without a dependency install. Because every skill is a plain Markdown SKILL.md with YAML frontmatter, the agent can read the contract directly before acting, which keeps answers grounded. Verification is cheap: list the linked directory and curl a raw SKILL.md at the pinned branch.

## Usage

| You say | What happens |
|---|---|
| "Plan this 8-step migration and keep the plan on disk" | planning-with-files creates task_plan.md, findings.md, and progress.md and recovers them next turn. |
| "Compress this long session into a handoff" | context-compression writes a structured summary of decisions, files, risks, and next actions. |
| "Add all open-agent-hub skills to this project" | `npx skills add guanyang/open-agent-hub` installs the full skill set into the workspace. |
| "Make a pitch deck" | pptx opens, builds, or edits a .pptx slide deck. |
| "Review my UI for accessibility" | web-design-guidelines checks the UI against Web Interface Guidelines. |
| "Split file scratchpads from semantic memory" | memory-systems and filesystem-context divide durable memory from file-backed scratchpads. |

## Verification

```bash
# Confirm a skill landed
ls ~/.claude/skills/filesystem-context/SKILL.md

# Or, with the oah CLI, list linked capabilities and status
oah list
oah status

# Fetch the raw SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/guanyang/open-agent-hub/main/skills/filesystem-context/SKILL.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| filesystem-context | Fail | Pass | Pass |
| planning-with-files | Pass | Pass | Fail |
| ui-ux-pro-max | Pass | Pass | Warn |
| frontend-design | Pass | Pass | Pass |
| memory-systems | Pass | Pass | Pass |
| context-compression | Pass | Pass | Pass |
| pptx | Warn | Warn | Warn |
| canvas-design | Pass | Pass | Pass |
| web-design-guidelines | Pass | Pass | Pass |
| systematic-debugging | Pass | Pass | Pass |

Of the 30 sampled cells, 24 are Pass, 4 are Warn, and 2 are Fail, so review filesystem-context and planning-with-files before enabling them.

## Limitations

- Snapshot data, verified 2026-12-04: 26,983 combined installs across 96 indexed listings; 1,015 GitHub stars; MIT license; last pushed 2026-12-04. Counts drift over time.
- The tree ships 118 SKILL.md files but only 96 are indexed on skills.sh, and the README describes "83+ skills", so the exact count varies by how you count.
- The `oah` CLI requires Node and npm (`npm link`); the zero-dependency claim applies to the CLI itself, not the host toolchain.
- Some skills vendor their own scripts and dependencies: brainstorming ships a node_modules tree under scripts/, and the baoyu-* skills ship TypeScript scripts with bun.lock files. Inspect before enabling.
- Two of the ten sampled skills carry a Fail verdict (filesystem-context, planning-with-files), so vet those before production use.

## Related

- [Planning With Files - Agent Planning Methodology Setup](/hermes/skills/catalog/planning-with-files-setup) - the standalone planning-with-files skill this hub re-distributes.
- [Awesome Hermes Agent Ecosystem - Comprehensive Ecosystem](/hermes/skills/catalog/awesome-hermes-agent-ecosystem-setup) - the broader Hermes skills ecosystem this hub plugs into.
- [Superpowers - Agentic Skills Framework & Development](/hermes/skills/catalog/superpowers-setup) - the Superpowers methodology whose skills ship inside this hub.
- [Skills Catalog](/hermes/skills/catalog)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the whole library first with `npx skills add guanyang/open-agent-hub`, then enable per-project with `oah enable` instead of adding skills one by one.
- Cheapest verification is `oah list` followed by an `ls` of the linked skill directory.
- Expect `oah status` to report nothing linked until you run `oah enable`; linking is opt-in per target.
- Keep the clone in a fixed home path (`~/open-agent-hub`) so `npm link` resolves globally for every project.
- Re-run `oah sync` before a big job to pull the latest upstream skill sources into the local hub.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
