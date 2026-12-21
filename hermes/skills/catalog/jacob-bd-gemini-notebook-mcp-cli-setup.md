---
title: "Gemini Notebook MCP CLI - Programmatic Access Setup"
description: "jacob-bd/gemini-notebook-mcp-cli: 0.4K combined installs across 1 listing; CLI, MCP server and agent skill for Gemini Notebook."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jacob-bd-gemini-notebook-mcp-cli-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "gemini notebook", "mcp", "cli", "research"]
---

# Gemini Notebook MCP CLI - Setup Guide

**Source:** [jacob-bd/gemini-notebook-mcp-cli](https://www.skills.sh/jacob-bd/gemini-notebook-mcp-cli) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 6,760 stars, MIT license, `main` branch, last pushed 2026-12-21, skill at `src/notebooklm_tools/data/SKILL.md` (406 files).
**Category:** Research / notebook automation
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

This project gives programmatic access to Google's Gemini Notebook (formerly NotebookLM) through three surfaces: the `nlm` CLI, the `notebooklm-mcp` MCP server, and a bundled agent skill. You can create and manage notebooks, add sources from URLs, YouTube, files and Google Drive, run Web and Drive research, chat with cited answers, and generate every Studio format, from audio overviews to comics and interactive sites.

The single indexed skill, nlm-skill, teaches an agent how to drive all of it well. The package ships 55 MCP tools and a setup wizard that connects Claude Code, Cursor, Codex, Gemini CLI and other tools automatically, including skill installs for Hermes and OpenClaw.

## Installation

Install from PyPI; one package provides both the CLI and the MCP server:

```bash
uv tool install notebooklm-mcp-cli
```

Then sign in and connect your AI tools:

```bash
nlm login
nlm setup
```

The setup wizard finds installed AI tools and wires them up with no config edits. To install the skill into a specific tool:

```bash
nlm skill install cline
```

Other installers are documented: `pip install notebooklm-mcp-cli`, `pipx install notebooklm-mcp-cli`, and uvx for run-without-install.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| nlm-skill | 378 | Guide agents through Gemini Notebook via the nlm CLI and MCP server: notebooks, sources, research, cited chat and Studio artifacts. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

NotebookLM has no official API, so this project fills that gap with a CLI and MCP layer over the internal web APIs. For an agent, that turns a browser-only product into a scriptable research and content pipeline: ingest sources, run cited chat, and generate audio, video, slides and reports on demand.

The skill is the part that matters for agent builders: it teaches the model the workflow for notebooks, sources, research and Studio artifacts rather than leaving it to discover commands from a huge CLI surface.

The project is transparent about its foundations: the APIs are undocumented, need cookie extraction, and may not align with Google's terms. That honesty, plus a large test suite and a 6,760-star community, makes it a strong reference for scraping-adjacent tooling done carefully.

## Usage

| You say | What happens |
|---|---|
| "List all my notebooks" | Calls notebook_list over MCP or `nlm notebook list` in the CLI. |
| "Start web research on enterprise AI ROI" | Runs a research task and imports the top sources into a notebook. |
| "Create a podcast overview of this notebook" | Generates an audio overview and returns the artifact. |
| "Add this YouTube video to the notebook" | Adds the video as a source. |
| "Summarize the sources in this notebook" | Runs cited chat over the notebook's sources. |
| "Make an infographic from these sources" | Generates the Studio infographic and downloads it. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jacob-bd/gemini-notebook-mcp-cli/main/src/notebooklm_tools/data/SKILL.md | head -12
```

After install, run `nlm login --check` to confirm authentication, then `nlm doctor` to validate the setup. The skill package lives at `src/notebooklm_tools/data/SKILL.md` rather than a top-level `skills/` directory.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| nlm-skill | Pass | Pass | Fail |

The sample covers 1 of 1 indexed listings. The skill passes the Gen Agent Trust Hub and Socket but carries a Snyk Fail. It works by extracting Google cookies and calling undocumented internal APIs, and the README advises personal or experimental use; review the authentication and storage paths before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 378 combined installs across 1 indexed listing; 6,760 GitHub stars; MIT license; last pushed 2026-12-21. Counts drift over time.
- The last-pushed date reads 2026-12-21, one day after the snapshot date; likely a timezone artifact and carried as-is.
- The underlying APIs are undocumented, require cookie extraction from your browser, and may not align with Google's terms of service.
- The MCP server exposes 55 tools; the README warns to disable it when not in use to preserve agent context.
- Gemini Notebook Enterprise support is experimental; the documented host is notebook.cloud.google.com with a project-qualified global deployment.

## Related

- [belt CLI - Cloud Platform Control for Agents](/hermes/skills/catalog/belt-cli-setup)
- [Prismic Skills - Headless CMS Agent Skill Setup](/hermes/skills/catalog/prismicio-skills-setup)
- [mcp2cli - MCP, OpenAPI and GraphQL CLI Setup](/hermes/skills/catalog/knowsuchagency-mcp2cli-setup)
- [Sosumi AI - Apple Docs as Markdown Skill](/hermes/skills/catalog/sosumi-ai-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `nlm setup` rather than hand-editing config; it detects tools, backs up files and refuses to write while Claude Desktop is open.
- Protect your saved login with `nlm auth storage set protected` on personal machines; headless servers can stay on plain files.
- Set up `nlm auth refresh` on a scheduler so unattended sessions never lapse when Google's short-lived cookies age out.
- Toggle the MCP off when not using Gemini Notebook to keep the 55-tool surface out of the context window.
- Run `nlm usage` to check remaining plan compute before a heavy Studio generation.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
