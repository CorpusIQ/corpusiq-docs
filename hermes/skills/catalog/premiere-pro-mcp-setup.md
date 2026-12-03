---
title: "Premiere Pro MCP - AI Video Editing for Agents Setup"
description: "hetpatel-11/adobe_premiere_pro_mcp: 1.3K combined installs across 2 indexed listings, an MCP bridge for AI-driven Adobe Premiere Pro video editing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/premiere-pro-mcp-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "adobe premiere", "mcp server"]
---

# Premiere Pro MCP - Setup Guide

**Source:** [hetpatel-11/adobe_premiere_pro_mcp](https://www.skills.sh/hetpatel-11/adobe_premiere_pro_mcp) via skills.sh - 1.3K combined installs across 2 indexed listings; first seen Dec 3, 2026 (Dec 3, 2026 morning sweep)

**GitHub:** [hetpatel-11/Adobe_Premiere_Pro_MCP](https://github.com/hetpatel-11/Adobe_Premiere_Pro_MCP), 976 stars, MIT license, branch main, last pushed 2026-11-28, not archived. The two skills ship as SKILL.md files under skills/ and plugins/premiere-pro-mcp/skills/ (with a claude-plugins/ copy).

**Category:** Video editing - an MCP bridge that operates local Adobe Premiere Pro projects for AI agents

**Quality Tier:** 🟡 Yellow. 2 of 2 skills sampled: 4 Pass, 2 Warn, 0 Fail verdicts across the three scanners.

The Premiere Pro MCP by hetpatel-11 (adobe_premiere_pro_mcp) is a local MCP server that drives Adobe Premiere Pro through a CEP panel bridge. It exposes 283 Premiere tools behind search_tools and invoke_tool, plus context resources and guided prompts, for Codex, Claude Code, Claude Desktop, and other MCP clients.

The server turns agent requests into ExtendScript that a CEP panel runs inside Premiere, covering project setup, media ingest, sequences, timeline editing, transitions, effects, keyframes, captions, audio, exports, and higher-level assembly workflows. Two skills ship with it: premiere-pro-mcp teaches agents to install, verify, and operate the server, and edit-premiere-project covers project inspection and editing.

## Installation

Install the npm package on the same computer as Premiere Pro and your MCP client:

```bash
npm install -g adobe-premiere-pro-mcp
premiere-pro-mcp --install-cep
premiere-pro-mcp --doctor
```

Then restart Premiere Pro, open Window > Extensions > MCP Bridge (CEP), set the bridge directory shown by the installer, and start the bridge.

For Codex, from a clone of the repository:

```bash
codex plugin marketplace add .
codex plugin add premiere-pro-mcp@adobe-premiere-pro-mcp
```

For Claude Code, from a clone of the repository:

```text
/plugin marketplace add .
/plugin install premiere-pro-mcp@adobe-premiere-pro-mcp
```

Or install the included Agent Skill:

```bash
npx skills add hetpatel-11/Adobe_Premiere_Pro_MCP --skill premiere-pro-mcp
```

Requirements: Node.js 20+, Adobe Premiere Pro 2020+, and Premiere Pro, the MCP client, and the package on the same computer.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| premiere-pro-mcp | 1,252 | Install, verify, and operate the Premiere MCP server: connect agents, control Premiere, import media, edit timelines, apply effects, and diagnose bridge issues |
| edit-premiere-project | 70 | Inspect, edit, verify, and export an open Premiere Pro project through the local MCP bridge |

All 2 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

This is a worked example of wrapping a GUI desktop application in MCP so an agent can drive it through structured tools instead of clicks. The server keeps a small always-on tool list (search_tools, get_tool_schema, invoke_tool, verify_premiere_connection, list_sequences) so a host that dumps every MCP schema does not spend its context window on 283 Premiere operations; agents discover the rest on demand. Every mutation is read back rather than trusted blindly, which is the right discipline for a stateful editor where the host can quantize or reject a change. The CEP bridge turns each call into generated ExtendScript written to a temp directory that a panel polls and executes, so the agent's tool surface stays versioned and testable while Premiere stays the source of truth. The verify_premiere_connection read-only check gives every session a predictable, non-destructive start that confirms the bridge, Premiere build, open project, and active sequence before any edit. The two skills split the concern cleanly: one teaches installation and operation, the other teaches inspection and editing.

## Usage

| You say | What happens |
|---|---|
| "Run verify_premiere_connection. Make no changes." | The bridge is confirmed read-only and returns the Premiere build, open project, and active sequence |
| "List all sequences and show me which one is active." | list_sequences reports the project's sequences and the active one |
| "Import these three shots and build a rough product spot." | assemble_product_spot ingests media and builds a directed edit with optional clip plans |
| "Add cross dissolves to every cut on video track 1." | batch_add_transitions applies transitions across the track's cuts |
| "Apply Gaussian Blur to the middle clip." | apply_effect adds the effect component and reads back the new component |
| "Razor the interview sequence at 12.5 seconds across all audio and video tracks." | razor_all_tracks cuts every track at the requested timeline point |
| "Export the active sequence as FCP XML." | export_as_fcp_xml writes the interchange file |

## Verification

After install, confirm the bridge is healthy with the README's own diagnostic:

```bash
premiere-pro-mcp --doctor
```

Then review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/hetpatel-11/Adobe_Premiere_Pro_MCP/main/skills/premiere-pro-mcp/SKILL.md
```

This raw path returns 200 (probed Dec 3, 2026).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-03) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| premiere-pro-mcp | Pass | Pass | Warn |
| edit-premiere-project | Warn | Pass | Pass |

Across the 2 sampled skills there are 4 Pass and 2 Warn cells. premiere-pro-mcp carries a Socket Warn; edit-premiere-project carries a Gen Agent Trust Hub Warn.

## Limitations

- Snapshot data, verified 2026-12-03: 1,322 combined installs across 2 indexed listings; 976 GitHub stars; MIT license; last pushed 2026-11-28. Counts drift over time.
- The CEP bridge is the only supported production bridge; the bundled UXP plugin is an experimental preview and is not installed by the CLI.
- The MCPB bundle for Claude Desktop is unsigned; install it only from the repository's GitHub Releases, and treat the self-signed CEP .zxp as an integrity check, not Adobe Marketplace approval.
- Premiere scripting does not expose every UI operation cleanly; effects cannot be removed through the scripting API in Premiere 26.
- Anonymous usage telemetry is on by default (install id, OS, and package version only); opt out with PREMIERE_MCP_TELEMETRY=0 if needed.

## Related

- [FFmpeg Skill - Local Video Editing for Agents Setup](/hermes/skills/catalog/ffmpeg-skill-setup)
- [DaVinci Resolve Skills - Video Editing Skill Suite](/hermes/skills/catalog/davinci-resolve-skills-setup)
- [Video Shotcraft - Cinematic Product Video Skill Setup](/hermes/skills/catalog/video-shotcraft-setup)
- [Claude Code Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/claude-code-video-toolkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start every session with verify_premiere_connection before mutating anything; it is read-only and confirms the bridge without touching the project.
- Prefer import_media on real footage before editing; the best results come from real source media, real audio, and real brand assets.
- Use search_tools (BM25 query or regex) then invoke_tool for the 283-tool catalog instead of listing every schema.
- Inspect first, make a focused mutation, and read back the affected state before a multi-step edit.
- Set PREMIERE_MCP_TOOLSET=full when Claude Code native tool search should index every tool.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
