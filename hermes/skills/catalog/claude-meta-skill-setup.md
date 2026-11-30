---
title: "Claude Meta Skill - Skill Authoring Collection Setup"
description: "yyh211/claude-meta-skill: 3.3K combined installs. Eleven reusable Claude Code skills covering news, frontend, prompts, MCP, and skill authoring."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/claude-meta-skill-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "skill authoring", "mcp"]
---

# Claude Meta Skill - Setup Guide

**Source:** [yyh211/claude-meta-skill](https://www.skills.sh/yyh211/claude-meta-skill) via skills.sh - 3.3K combined installs across 11 indexed listings; first seen 2026-11-29 (Nov 29 evening sweep)

**GitHub:** [yyh211/claude-meta-skill](https://github.com/yyh211/claude-meta-skill) - 286 stars, MIT license, branch main, last pushed 2026-05-15; eleven skills at the repo root (each with a SKILL.md, several with references/, templates/, or scripts/), plus an .idea/ directory and generated FastGPT workflow artifacts.

**Category:** Skill Authoring - a curated collection of eleven reusable Claude Code skills

**Quality Tier:** 🟠 Orange - two skills fail an auditor and four more carry Warns, so treat this as a mixed-quality collection

The repository is a curated collection of eleven skills for Claude Code, most installed by copying a folder into .claude/skills/. Only one listing clears 500 installs (daily-ai-news at 2,659); the other ten sit between 38 and 106. The most distinctive entry is create-skill-file, a meta-skill that teaches Claude how to write well-structured SKILL.md files with templates, examples, and a quality checklist. Several skills are bilingual (Chinese and English), and a few are specialized for the Chinese software-copyright and FastGPT ecosystems.

## Installation

The README installs skills by cloning the repository and copying the wanted folder into the project's skills directory:

```bash
git clone https://github.com/yyh211/claude-meta-skill.git
mkdir -p .claude/skills
cp -r Claude-meta-skill/create-skill-file .claude/skills/
```

Each skill installs the same way; swap create-skill-file for the folder you want. The skills.sh page also lists the conventional `npx skills add yyh211/claude-meta-skill` command for Agent Skills-compatible agents.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| daily-ai-news | 2,659 | Aggregate and summarize the latest AI news from multiple sources into concise news summaries with direct links to the original articles. |

The remaining 10 indexed listings range from 38 to 106 installs.

## Why This Matters for Hermes Agents

The collection is worth mining even for teams that run Hermes rather than Claude Code, because create-skill-file is a concrete, reusable recipe for authoring skills: naming, frontmatter, structure, templates, and a bad-example versus good-example pair. mcp-builder distills a four-phase method for building Model Context Protocol servers in Python (FastMCP) or TypeScript (MCP SDK), which transfers directly to any MCP work. planning-with-files documents the Manus-style three-file pattern (task plan, notes, deliverable) as a way to persist working memory to disk, and deep-reading-analyst bundles ten-plus thinking models (SCQA, 5W2H, first principles, six thinking hats) that can be lifted into any analysis workflow.

## Usage

| You say | What happens |
|---|---|
| "Help me write a new skill" | create-skill-file walks through naming, structure, and content with templates and examples. |
| "Optimize my prompt" | prompt-optimize runs a collaborative dialogue to improve the instruction. |
| "What's today's AI news?" | daily-ai-news fetches, filters, and formats recent news from multiple sources. |
| "Build an MCP server for this API" | mcp-builder guides research, tool design, implementation, and testing. |
| "Review my local diff before I open a PR" | local-diff-review grades the changes against a three-dimension checklist. |

## Verification

Fetch the README and two representative SKILL.md files before installing:

```bash
curl -sL https://raw.githubusercontent.com/yyh211/claude-meta-skill/main/README.md
curl -sL https://raw.githubusercontent.com/yyh211/claude-meta-skill/main/create-skill-file/SKILL.md
curl -sL https://raw.githubusercontent.com/yyh211/claude-meta-skill/main/mcp-builder/SKILL.md
```

Confirm the license:

```bash
curl -sL https://raw.githubusercontent.com/yyh211/claude-meta-skill/main/LICENSE
```

The tree holds 95 files across the eleven skill folders plus an .idea/ directory, FastGPT workflow templates, and generated output artifacts.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| daily-ai-news | Fail | Pass | Warn |
| frontend-design | Pass | Pass | Pass |
| prompt-optimize | Pass | Pass | Pass |
| deep-reading-analyst | Pass | Pass | Warn |
| dry-refactoring | Pass | Pass | Pass |
| create-skill-file | Pass | Pass | Pass |
| fastgpt-workflow-generator | Fail | Warn | Fail |
| mcp-builder | Pass | Pass | Warn |
| planning-with-files | Warn | Pass | Warn |
| software-copyright-writer | Pass | Pass | Warn |
| local-diff-review | Pass | Pass | Pass |

Two skills fail at least one auditor: daily-ai-news fails Gen Agent Trust Hub (with a Snyk Warn), and fastgpt-workflow-generator fails both Gen Agent Trust Hub and Snyk (with a Socket Warn). Four more carry Warns: deep-reading-analyst, mcp-builder, and software-copyright-writer each get a Snyk Warn, while planning-with-files gets a Gen Agent Trust Hub Warn plus a Snyk Warn. The other five skills pass all three auditors.

## Limitations

- Snapshot data, verified 2026-11-29: 3,300 combined installs across 11 indexed listings; 286 GitHub stars; MIT license; last pushed 2026-05-15. Counts drift over time.
- Adoption is concentrated in one skill: daily-ai-news holds 2,659 of the 3,300 total installs, and the other ten skills sit between 38 and 106.
- Two skills (daily-ai-news and fastgpt-workflow-generator) fail at least one auditor, so review those folders before use.
- The repository bundles generated FastGPT workflow JSON, an .idea/ IDE directory, and a stray PDF, which add noise to the tree.
- Several skills are written for the Chinese market (software-copyright-writer, parts of local-diff-review), which limits their use elsewhere.

## Related

- [Agent Skill Creator - Skill Generation and Templating Setup](/hermes/skills/catalog/agent-skill-creator-setup)
- [Skill Vetting Setup Guide - CorpusIQ Docs](/hermes/skills/catalog/skill-vetting-setup)
- [Skill From Masters - Domain Expert Methodology Suite Setup](/hermes/skills/catalog/skill-from-masters-setup)
- [Planning With Files - Agent Planning Methodology Setup](/hermes/skills/catalog/planning-with-files-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read create-skill-file before authoring your own skills; its templates and good versus bad examples are the fastest shortcut in the collection.
- Copy only the folders you need; the other entries are unrelated skills and generated artifacts.
- Review fastgpt-workflow-generator and daily-ai-news before production use; both fail at least one auditor.
- Restart your Claude Code session after copying a skill in, since newly added skills are not always picked up live.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
