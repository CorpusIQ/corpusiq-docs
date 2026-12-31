---
title: "Kastalien Thoughtbox - Claude Code Workspace Setup"
description: "kastalien-research/thoughtbox-dot-claude: 0.7K combined installs across 11 listings; reusable .claude skills, commands, hooks and memory system."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kastalien-research-thoughtbox-dot-claude-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "mcp", "document skills"]
---

# Kastalien Thoughtbox - Setup Guide

**Source:** [kastalien-research/thoughtbox-dot-claude](https://www.skills.sh/kastalien-research/thoughtbox-dot-claude) via skills.sh - 0.7K combined installs across 11 indexed listings; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 9 stars, no LICENSE file, `main` branch, last pushed 2026-01-12, skills under `.claude/skills/` (document skills plus MCP, Effect-TS, Zod and template folders), 350 files.
**Category:** Claude Code workspace configuration (skills, slash commands, hooks, plugins, a learning memory system)
**Quality Tier:** 🟠 Orange. 11 of 11 sampled skills, 3 scanners each: 21 Pass, 6 Warn, 3 Fail.

kastalien-research/thoughtbox-dot-claude is a reusable `.claude/` configuration folder for Claude Code CLI, bundling skills, slash commands, lifecycle hooks, plugins, sub-agents and a learning memory system. The 11 indexed skills.sh listings are the skill folders under `.claude/skills/`: Zod 4 and Effect-TS guides, MCP server and client builders, a skill creator, a template, the bundled Anthropic document skills (docx, xlsx, pptx, pdf) and a Docker Patterns skill.

The README's install route is a manual clone-and-copy into a project. It states MIT in its License section, but the repository carries no LICENSE file. The listings mix publisher-authored skills with bundled Anthropic document skills.

## Installation

The README carries no npx skills command. Its quick start clones the repository and copies the `.claude/` folder into a project:

```bash
git clone https://github.com/Kastalien-Research/thoughtbox-dot-claude.git
cp -r thoughtbox-dot-claude/.claude/ /path/to/your/project/
```

The skills.sh listing command for this repository is:

```bash
npx skills add kastalien-research/thoughtbox-dot-claude
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| zod4 | 291 | Zod 4 schema validation: migrating from Zod 3, learning 4.x idioms and building new validation schemas. |
| effect-ts | 289 | Effect-TS functional TypeScript, especially for building MCP servers. |
| Docker Patterns | 21 | Docker multi-stage builds, security and optimization, per the README's skills table. |
| mcp-client-builder | 19 | Production MCP clients in TypeScript or Python: connection lifecycle, transports, orchestration and error handling. |
| skill-creator | 16 | Creating or updating skills with specialized knowledge, workflows or tool integrations. |
| template-skill | 13 | A starter template whose description is a placeholder to be replaced. |
| mcp-builder | 13 | High-quality MCP servers in Python (FastMCP) or Node/TypeScript (MCP SDK). |
| docx | 3 | Create, edit and analyze .docx documents with tracked changes, comments and formatting preserved. |
| xlsx | 2 | Create, edit and analyze spreadsheets with formulas, formatting and visualization. |
| pptx | 2 | Create, edit and analyze presentations with layouts, comments and speaker notes. |
| pdf | 2 | Extract text and tables, create PDFs, merge/split documents and fill forms. |

No indexed listings fall below the table cutoff; all 11 appear above.

## Why This Matters for Hermes Agents

A Claude Code workspace is more than a prompt: hooks that gate git operations, commands that structure debugging, and a memory system that keeps learnings ready at hand all change what the agent actually does. This repository packages that whole stack in one copyable folder, so a Hermes agent inheriting it gets a vetted workflow instead of a blank config.

The skill layer is the indexed surface, and it is deliberately reusable: the MCP builder and client builder skills teach the protocol from both the server and client sides, while the Zod 4 and Effect-TS guides pin current library idioms. The bundled Anthropic document skills give agents real docx/xlsx/pptx/pdf handling rather than hand-rolled XML.

The hooks include guards against force pushes and rm -rf, which matters for an agent that runs shell commands autonomously.

## Usage

| You say | What happens |
|---|---|
| "Add a new skill to my workspace" | Loads skill-creator and walks through a new skill with validation scripts. |
| "Build an MCP server for my API" | Loads mcp-builder and returns a FastMCP or MCP SDK server skeleton. |
| "Write a client that talks to an MCP server" | Loads mcp-client-builder and handles the connection lifecycle. |
| "Migrate my schemas to Zod 4" | Loads zod4 and applies the breaking-change and migration checklists. |
| "Generate a docx report from this data" | Loads the docx document skill and produces the document with formatting. |
| "Make my commits safer" | Uses the hooks (pre_tool_use and git-validator) to block dangerous git operations. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/kastalien-research/thoughtbox-dot-claude/main/.claude/skills/effect-ts/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/kastalien-research/thoughtbox-dot-claude/main/.claude/skills/zod4/SKILL.md | head -8
```

After copying the folder, check the skill is present under `.claude/skills/` and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| zod4 | Fail | Pass | Pass |
| effect-ts | Pass | Pass | Pass |
| Docker Patterns | not parsed | not parsed | not parsed |
| mcp-client-builder | Pass | Pass | Warn |
| skill-creator | Pass | Pass | Pass |
| template-skill | Pass | Pass | Pass |
| mcp-builder | Pass | Pass | Fail |
| docx | Pass | Pass | Warn |
| xlsx | Pass | Warn | Pass |
| pptx | Warn | Pass | Warn |
| pdf | Warn | Pass | Fail |

Of the 11 sampled skills, 10 carry parsed verdicts with 21 Pass, 6 Warn and 3 Fail. The Fail cells land on zod4 (Gen Agent Trust Hub), mcp-builder (Snyk) and pdf (Snyk). The Docker Patterns listing was not parsed by any scanner, so treat it as unreviewed.

## Limitations

- Snapshot data, verified 2026-12-30: 671 combined installs across 11 indexed listings; 9 GitHub stars; no LICENSE file; last pushed 2026-01-12. Counts drift over time.
- The README's License section states MIT, but the repository carries no LICENSE file.
- The Docker Patterns listing returned not parsed from all three scanners, so it has no sampled verdict.
- The repository has not been pushed since 2026-01-12, so the skills may lag current library versions (for example Zod 4).
- The install route is a full-folder copy, so you inherit hooks, commands and a memory system, not just the skills.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)
- [claude-mem - Persistent Memory for Coding Agents Setup](/hermes/skills/catalog/claude-mem-setup)
- [MemPalace - Local-First AI Memory for Agents](/hermes/skills/catalog/mempalace-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Copy only the skills and hooks folders you want rather than the entire .claude tree if you do not need the memory system.
- Review the hooks before enabling them; they can block force pushes and rm -rf, which changes agent behavior.
- Start MCP work from mcp-builder and mcp-client-builder as a pair; they cover both sides of the protocol.
- Read the Docker Patterns skill's SKILL.md in the docker folder before relying on it, since no scanner parsed it.
- Treat the bundled Anthropic document skills as upstream content rather than publisher-authored code.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
