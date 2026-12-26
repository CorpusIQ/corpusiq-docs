---
title: "EasyPlatform - Enterprise Framework Agent Skills Setup"
description: "duc01226/easyplatform: 7.2K combined installs across 96 listings; agent skills for document conversion, planning, review, testing and UI design."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/duc01226-easyplatform-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "document conversion", "planning", "code review", "ui design"]
---

# EasyPlatform - Setup Guide

**Source:** [duc01226/easyplatform](https://www.skills.sh/duc01226/easyplatform) via skills.sh - 7.2K combined installs across 96 indexed listings; first seen Dec 26, 2026 (morning sweep)
**GitHub:** 13 stars, MIT license, `main` branch, last pushed 2026-10-20, skills authored under `.claude/skills/` with a generated `.agents/skills/` mirror, 3,662 files.
**Category:** Agent skill suite for enterprise application development (document conversion, planning, review, testing, UI design)
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 47 Pass, 10 Warn, 3 Fail.

duc01226/easyplatform is the Easy.Platform Framework, an enterprise application foundation built on a .NET 9 backend and an Angular 19 frontend with Clean Architecture, CQRS, Domain-Driven Design and event-driven patterns. The repository bundles a large agent-skill tree for Claude Code and Codex, with canonical sources in `.claude/skills/` and host mirrors regenerated into `.agents/skills/`.

The skills.sh index lists 96 skill listings for the repo, but many indexed names no longer match the current tree. Four listings cover document conversion (pdf-to-markdown, markdown-to-pdf, markdown-to-docx and docx-to-markdown), which map to the current pdf-convert and docx-convert skills, and the planning, review and UI skills still carry descriptions. The other indexed names have no matching directory in the current tree.

## Installation

The repo README and its skills dependency guide carry no `npx skills add` command; skills are authored in the framework tree and invoked in place. The skills.sh listing command is:

```bash
npx skills add duc01226/easyplatform
```

...but the README carries none. Inside the repo, skills load by name: `/skill-name` in Claude Code, `$skill-name` in Codex. Dependency setup is per-skill and read from each `SKILL.md` plus `.agents/skills/INSTALLATION.md`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pdf-to-markdown | 1,011 | Convert text PDFs to Markdown (scanned pages are reported rather than OCR'd). |
| markdown-to-pdf | 693 | Convert Markdown to a styled PDF. |
| markdown-to-docx | 649 | Convert Markdown to Word DOCX. |
| docx-to-markdown | 404 | Convert Word DOCX to Markdown with GFM and math rendering. |
| product-owner | 110 | No matching directory in the current tree. |
| ui-ux-pro-max | 95 | No matching directory in the current tree. |
| code-simplifier | 70 | Simplify code for clarity and maintainability without changing behavior. |
| claude-code | 70 | No matching directory in the current tree. |
| arch-security-review | 67 | No matching directory in the current tree. |
| design-spec | 66 | Produce UI/UX specs for views, flows, states and accessibility; wireframe mode converts sketches. |
| web-design-guidelines | 64 | Review UI code for accessibility, responsiveness, performance and UX best practices. |
| sequential-thinking | 63 | No matching directory in the current tree. |
| webapp-testing | 60 | No matching directory in the current tree. |
| code-review | 60 | No matching directory in the current tree. |
| plan | 59 | Plan implementation, with review, validate, execute, ci and cro modes. |
| problem-solving | 58 | No matching directory in the current tree. |
| git-conflict-resolve | 58 | Resolve git merge, cherry-pick, rebase or stash-apply conflicts with backup and analysis. |

The remaining 79 indexed listings range from 37 to 57 installs.

## Why This Matters for Hermes Agents

Document conversion is a recurring, fiddly task in agent workflows: PDF, Markdown and DOCX each have their own quirks, and a wrong conversion silently drops tables, math or styling. The conversion listings here package the direction as a named operation with explicit input and output, so a Hermes agent converts deliberately instead of improvising a parser per request.

The planning, review and UI skills encode review-first discipline: plan carries review, validate and execute modes, web-design-guidelines checks WCAG accessibility and Core Web Vitals, and git-conflict-resolve backs up state before touching it. Those guardrails matter for builders running agents over real repositories, where a destructive step needs a recovery path.

The suite is opinionated about process (tracked steps, declared modes, evidence on every step), which fits long-running agent jobs that need to show what was done. The notable caveat is drift: a large share of the indexed names no longer exist in the current tree, so treat the index as a historical catalog rather than a current manifest.

## Usage

| You say | What happens |
|---|---|
| "Convert this PDF to Markdown" | Loads pdf-to-markdown and converts a text PDF to Markdown, reporting scanned pages instead of guessing. |
| "Turn this Markdown into a PDF" | Loads markdown-to-pdf and renders a styled PDF from Markdown. |
| "Extract the text from this Word doc" | Loads docx-to-markdown and converts DOCX to Markdown with GFM and math rendering. |
| "Simplify this function without changing what it does" | Loads code-simplifier and rewrites the code for clarity and maintainability. |
| "Write UI/UX specs for this feature" | Loads design-spec and produces specs for views, flows, states and accessibility. |
| "Review this UI code for accessibility" | Loads web-design-guidelines and checks accessibility, responsiveness and performance. |

## Verification

Confirm the two conversion entry points exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/duc01226/easyplatform/main/.agents/skills/pdf-convert/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/duc01226/easyplatform/main/.agents/skills/plan/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its `SKILL.md` frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pdf-to-markdown | Pass | Pass | Pass |
| markdown-to-pdf | Warn | Pass | Pass |
| markdown-to-docx | Pass | Pass | Pass |
| docx-to-markdown | Pass | Pass | Pass |
| product-owner | Pass | Pass | Pass |
| ui-ux-pro-max | Pass | Pass | Warn |
| code-simplifier | Pass | Pass | Pass |
| claude-code | Pass | Warn | Warn |
| arch-security-review | Pass | Pass | Fail |
| design-spec | Pass | Pass | Warn |
| web-design-guidelines | Pass | Pass | Pass |
| sequential-thinking | Pass | Pass | Fail |
| webapp-testing | Warn | Pass | Pass |
| code-review | Pass | Pass | Pass |
| plan | Pass | Pass | Warn |
| problem-solving | Pass | Pass | Pass |
| git-conflict-resolve | Pass | Pass | Pass |
| research | Pass | Warn | Warn |
| kanban | Pass | Pass | Pass |
| docs-seeker | Fail | Pass | Warn |

The sample covers 20 of 96 indexed listings, with 47 Pass, 10 Warn and 3 Fail across the three scanners. The three Fail cells land in arch-security-review and sequential-thinking (Snyk) and docs-seeker (Gen Agent Trust Hub). The other 76 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-26: 7,196 combined installs across 96 indexed listings; 13 GitHub stars; MIT; last pushed 2026-10-20. Counts drift over time.
- Only 20 of the 96 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The install index outruns the tree: 8 of the 17 listings above have no matching skill directory in the current tree, so their Use For cells are intentionally left unstated.
- The four conversion listings map to two current skills (pdf-convert and docx-convert), not four separate directories.
- The README targets the framework's own app (dotnet run, npm install, docker-compose), not skill installation.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [ClaudeKit Skills - Full Stack Agent Toolkit](/hermes/skills/catalog/claudekit-skills-setup)
- [AI Native Camp 2 - Builder Skills Collection](/hermes/skills/catalog/ai-native-camp-skills-setup)
- [Tech Lead Skills - Idea to Reviewed Code Setup](/hermes/skills/catalog/snowfluke-tech-lead-skills-setup)
[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the conversion direction you need; each direction has its own `package.json` and dependencies.
- Treat the index as historical: check the current `.agents/skills/` tree before assuming a listed name still exists.
- Run `python3 .claude/scripts/scan_skills.py` after adding the repo to refresh the installed-skill catalog.
- Validate structure with `node .claude/skills/skill-creator/scripts/validate-skills.cjs` after edits.
- Author in `.claude/skills/` and let the host regenerate the `.agents/skills/` mirror rather than editing both.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
