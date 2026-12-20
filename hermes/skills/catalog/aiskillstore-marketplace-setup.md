---
title: "AISkillStore Marketplace - Agent Skills Setup Guide"
description: "aiskillstore/marketplace: 6.6K combined installs across 96 listings; security-audited skills for Claude Code and Codex with one-click install."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aiskillstore-marketplace-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "skill marketplace", "claude code", "codex", "skill store"]
---

# AISkillStore Marketplace - Setup Guide

**Source:** [aiskillstore/marketplace](https://www.skills.sh/aiskillstore/marketplace) via skills.sh - 6.6K combined installs across 96 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 514 stars, no LICENSE file, `main` branch, last pushed 2026-12-20, one folder per skill under `skills/` with a `SKILL.md` each (many nested under an author directory), plus `pending/`, `packages/`, `schemas/` and `scripts/` (46,017 files).
**Category:** Skill marketplace / curated catalog
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 37 Pass, 19 Warn, 4 Fail.

AISkillStore Marketplace is the open-source content repository behind Skill Store (skillstore.io), which stores every approved Agent Skill alongside its automated security audit. The 96 indexed listings aggregate skills from many individual authors, so the install counts spread across a long tail of single-purpose skills rather than one big suite.

The catalog is broad. It carries the Anthropic-style office document skills (docx, pptx, xlsx, pdf), design and frontend skills, plugin authoring skills (agent-development, skill-development, hook-development, command-development, plugin-structure), and MCP builder skills. Submissions run through an automated security scan that flags dangerous code patterns, out-of-scope file access, network calls, obfuscation, and credential handling before a maintainer approves them.

## Installation

The repo's README points at the `skillstore` CLI rather than a `npx skills` command; the skills.sh listing command is:

```bash
npx skills add aiskillstore/marketplace
```

The README's own one-command installer works for both Claude Code and Codex:

```bash
npx skillstore add author/skill-name
```

It downloads the skill into the right `skills/` directory for the tool. Claude Code auto-discovers it; for Codex, restart the session. Manual install, ZIP upload, and Claude Web methods are covered in the platform's installation guides, with the scope directories being `~/.agents/skills/`, `.claude/skills/`, `~/.claude/skills/`, and `.codex/skills/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| skill-creator | 1,084 | Creating or updating an Agent Skill with specialized knowledge, workflows or tool integrations. |
| frontend-design | 257 | Building distinctive, production-grade web interfaces without generic AI aesthetics. |
| xlsx | 239 | Creating, editing and analyzing spreadsheets with formulas, formatting and visualization. |
| webapp-testing | 236 | Testing local web apps with Playwright: verify UI, capture screenshots, read browser logs. |
| pptx | 231 | Creating, editing and analyzing .pptx presentations, layouts, comments and speaker notes. |
| docx | 226 | Creating, editing and analyzing Word documents with tracked changes and comments. |
| canvas-design | 204 | Generating original visual art as .png or .pdf posters and static designs. |
| doc-coauthoring | 202 | Structured co-authoring workflow for docs, proposals, specs and decision documents. |
| agent-development | 199 | Authoring Claude Code subagents: structure, system prompts and triggering conditions. |
| skill-development | 197 | Writing and improving skills, running evals and optimizing triggering accuracy. |
| mcp-builder | 196 | Building MCP servers in Python (FastMCP) or Node/TypeScript to integrate external APIs. |
| algorithmic-art | 193 | Generative art with p5.js, seeded randomness and interactive parameter exploration. |
| skill-installer | 191 | Installing Codex skills into $CODEX_HOME/skills from a curated list or a GitHub repo. |
| hook-development | 189 | Writing Claude Code hooks (PreToolUse, PostToolUse, Stop and other events). |
| command-development | 187 | Writing slash commands with YAML frontmatter, dynamic arguments and bash execution. |
| plugin-structure | 185 | Scaffolding Claude Code plugins: layout, manifest and component organization. |

The remaining 80 indexed listings range from 4 to 180 installs.

## Why This Matters for Hermes Agents

For a builder who assembles agent capability from SKILL.md files, this catalog is a one-stop source of small, vetted, single-purpose skills. The top of the install curve is dominated by the skills any new agent needs first: authoring skills, document handling, and the plugin scaffolding skills that teach an agent how to extend itself.

The security-audit angle is what separates this from a random GitHub scrape. Every submission passes an automated scan before publication, and the results are published with each skill, so a builder can read the verdicts before copying a skill into a production agent. That is a genuinely useful pre-install filter.

The install curve is also honest about the shape of the ecosystem: one skill (skill-creator) carries over a thousand installs, a handful sit in the hundreds, and the rest are niche tools with single-digit installs. Picking from the long tail means reading each SKILL.md first, which is exactly what the Verification section below makes cheap.

## Usage

| You say | What happens |
|---|---|
| "Install the docx and pptx skills" | The agent adds the two office-document skills and can build Word docs and slide decks. |
| "Write a skill that reviews my SQL migrations" | skill-creator and skill-development guide the agent through a valid SKILL.md with a description that triggers correctly. |
| "Scaffold a Claude Code plugin for this repo" | plugin-structure, command-development and hook-development walk through manifest, commands and hooks. |
| "Test this local web app end to end" | webapp-testing drives Playwright to verify UI behavior and capture screenshots. |
| "Build an MCP server for our internal API" | mcp-builder scaffolds the server in Python or TypeScript with well-designed tools. |
| "Generate a poster for the launch" | canvas-design produces an original .png or .pdf static design. |

## Verification

Confirm two representative skills exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/aiskillstore/marketplace/main/skills/frontend-design/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/aiskillstore/marketplace/main/skills/agent-development/SKILL.md | head -12
```

After installing, confirm the skill landed in the right scope directory (`.claude/skills/` or `~/.claude/skills/` for Claude Code, `.codex/skills/` for Codex) and that its `SKILL.md` is the one you reviewed.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| skill-creator | Pass | Pass | Pass |
| frontend-design | Warn | Pass | Pass |
| xlsx | Warn | Fail | Pass |
| webapp-testing | Pass | Pass | Warn |
| pptx | Fail | Warn | Warn |
| docx | Pass | Warn | Warn |
| canvas-design | Pass | Pass | Pass |
| doc-coauthoring | Warn | Pass | Pass |
| agent-development | Pass | Pass | Pass |
| skill-development | Pass | Pass | Pass |
| mcp-builder | Warn | Warn | Pass |
| algorithmic-art | Pass | Pass | Pass |
| skill-installer | Warn | Warn | Warn |
| hook-development | Pass | Warn | Pass |
| command-development | Warn | Warn | Pass |
| plugin-structure | Pass | Warn | Pass |
| web-artifacts-builder | Fail | Warn | Pass |
| theme-factory | Pass | Pass | Pass |
| mcp-integration | Fail | Warn | Pass |
| internal-comms | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings. Socket fails only xlsx, Snyk returns no Fails across the sample, and the Gen Agent Trust Hub is the strictest scanner with 3 Fails (pptx, web-artifacts-builder, mcp-integration). The published security passports are report-only: a risk finding does not automatically block a skill from publication.

## Limitations

- Snapshot data, verified 2026-12-19: 6,560 combined installs across 96 indexed listings; 514 GitHub stars; no LICENSE file; last pushed 2026-12-20. Counts drift over time.
- GitHub reports no license at the repo root, and the README describes the marketplace catalog as MIT-licensed while individual skills carry their own licenses; check each skill's own LICENSE file before reuse.
- The catalog aggregates skills from many authors, so quality and maintenance vary widely; the long tail (80 listings below 185 installs) is largely unvetted beyond the automated scan.
- The security audit is report-only and does not block publication, so a Pass-heavy skill still deserves a manual read of its scripts before production use.
- Install counts are spread across the same skill name from multiple authors (for example frontend-design and skill-creator appear under several author directories), so the indexed figure is aggregated, not a single folder.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)
- [Better Web UI - Frontend Design Skills Setup Guide](/hermes/skills/catalog/aladicf-better-web-ui-setup)
- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install via `npx skillstore add author/skill-name` to get the platform's own tooling rather than copying files by hand.
- Read the skill's published security passport on skillstore.io before wiring it into an agent that touches real data.
- For the office-document skills, prefer the well-known Anthropic-authored copies over author forks with the same name.
- Check the individual skill's LICENSE file rather than trusting the catalog-level MIT statement.
- Start with skill-creator and skill-development: they teach the agent to author the rest of the skills itself.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
