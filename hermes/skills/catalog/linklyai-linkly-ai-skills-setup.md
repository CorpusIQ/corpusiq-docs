---
title: "Linkly AI Skills - Local Document Search Setup"
description: "linklyai/linkly-ai-skills: 0.3K combined installs across 2 listings; search, browse and read your local documents from any AI coding agent."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/linklyai-linkly-ai-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "document search", "local search", "knowledge base", "mcp"]
---

# Linkly AI Skills - Setup Guide

**Source:** [linklyai/linkly-ai-skills](https://www.skills.sh/linklyai/linkly-ai-skills) via skills.sh - 0.3K combined installs across 2 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 76 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-21, a skill under `skills/linkly-ai/SKILL.md` with an identical copy at the repo root, 25 files.
**Category:** Local document search and retrieval (agent access to indexed local files and cloud libraries)
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 3 Fail.

linklyai/linkly-ai-skills is the official Agent Skill for Linkly AI, a desktop app that indexes the folders you choose and gives AI agents tools to search, outline and read those files. It lets Claude Code, Codex, OpenClaw and other agents search and read the documents on your computer, with the index staying local and every local feature free without an account.

The skill supports two access modes: CLI commands when the agent has a terminal, and MCP tools through the local server or the mcp.linkly.ai cloud gateway, which also serves linked cloud libraries. It can also save short Markdown notes back to your library and publish a file as a web page with Linkly AI Pages.

## Installation

Install the skill, then download the Linkly AI desktop app and add a folder:

```bash
npx skills add LinklyAI/linkly-ai-skills
```

Agents with a terminal also need the CLI. macOS and Linux install it with `curl -sSL https://updater.linkly.ai/cli/install.sh | sh`, or `brew tap LinklyAI/tap` then `brew install linkly`; Windows uses `irm https://updater.linkly.ai/cli/install.ps1 | iex`; a Rust path is `cargo install linkly-ai-cli`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| linkly-ai | 297 | Search, browse, read and take notes across the user's indexed documents, local files and linked cloud libraries. |
| linkly-ai-skills | 6 | The root-level mirror of the same skill (an identical SKILL.md copy) for installs that read the repository root. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Agents read plain text well but must find and convert PDFs, Office files, scans and recordings themselves. Linkly AI has already indexed them, so search covers meaning as well as keywords and the agent reads an outline first, then the sections it needs, instead of filling the context window with whole documents.

The same index serves every agent through MCP, the CLI or this skill, which means a Hermes agent does not need its own bespoke document pipeline: it inherits one that is already maintained and versioned. The guide that documents the tools ships with the tools themselves, so it always matches the version the user runs.

The skill also reaches cloud libraries and can save notes back, so retrieval and capture go through one interface rather than a patchwork of scripts. The index stays on your computer and local features are free without an account, which matters for agents that should not push private documents to a third party.

## Usage

| You say | What happens |
|---|---|
| "Search my documents for last quarter's report and summarize it" | Runs a relevance-ranked search over the indexed files and returns the sections that match. |
| "Find files about this topic in my WeChat library" | Matches fuzzy or cross-language container names against indexed file paths. |
| "Read the outline of this long PDF" | Browses the document outline so the agent reads structure before content. |
| "Save this as a note" | Writes a short Markdown note back to your library. |
| "Publish this file as a web page" | Uses Linkly AI Pages to share the file as a page. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/LinklyAI/linkly-ai-skills/main/skills/linkly-ai/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/LinklyAI/linkly-ai-skills/main/SKILL.md | head -20
```

After installing, run `linkly skills status` to confirm the installed version against the latest published one, and `linkly doctor` to diagnose any setup issues.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| linkly-ai | Fail | Warn | Fail |
| linkly-ai-skills | Fail | Warn | Pass |

The sample covers both indexed listings: 1 Pass, 2 Warn, 3 Fail. Both skills Fail Gen Agent Trust Hub, and linkly-ai also Fails Snyk, so treat this as community code pending your own review before production use; the README notes the index stays local and local features are free without an account.

## Limitations

- Snapshot data, verified 2026-12-23: 303 combined installs across 2 indexed listings; 76 GitHub stars; Apache-2.0; last pushed 2026-12-21. Counts drift over time.
- Both skills Fail the Gen Agent Trust Hub scanner, and linkly-ai also Fails Snyk; re-check the skills.sh security pages before production use.
- The skill needs the Linkly AI desktop app, and CLI mode also needs the Linkly AI CLI; MCP mode needs the local server or the cloud gateway.
- The two listings are the same skill: linkly-ai-skills is the root-level mirror, not a separate capability.
- Cloud libraries and Pages publish through Linkly AI's services, so review their handling before pointing the skill at sensitive folders.

## Related

- [Agent Slack Skills - Slack Automation CLI for AI Agents](/hermes/skills/catalog/agent-slack-skills-setup)
- [Coding Agent Session Search (cass) - Setup Guide](/hermes/skills/catalog/coding-agent-session-search-setup)
- [ax - Agent Experience Layer Skills Setup](/hermes/skills/catalog/necmttn-ax-setup)
- [Surreal Skills - SurrealDB 3 Agent Skill Setup](/hermes/skills/catalog/24601-surreal-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the desktop app and add a folder before asking the agent to search, or the skill will guide setup instead of searching.
- Prefer CLI mode when the agent has a terminal; it is the recommended path when both modes are available.
- Ask for an outline before reading a long document so it does not fill the context window.
- Run `linkly doctor` first when search returns nothing; it usually points at an index or connection issue.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
