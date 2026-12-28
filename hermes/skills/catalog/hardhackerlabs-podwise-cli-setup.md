---
title: "Podwise CLI - Podcast Insights Setup"
description: "hardhackerlabs/podwise-cli: 0.3K combined installs across 1 listing; a CLI and agent skill for podcast transcripts, summaries and AI insights."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/hardhackerlabs-podwise-cli-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "podcast", "transcription", "mcp"]
---

# Podwise CLI - Setup Guide

**Source:** [hardhackerlabs/podwise-cli](https://www.skills.sh/hardhackerlabs/podwise-cli) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 424 stars, MIT license, `main` branch, last pushed 2026-12-21, one skill at `skills/SKILL.md` with `references/` and `workflows/` subdirectories, 77 files.
**Category:** Podcast research and insights (transcripts, summaries, Q&A, mind maps, search and listening workflows)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

hardhackerlabs/podwise-cli is a CLI client for podwise.ai that turns podcast episodes into AI-powered insights, built for agents and skills runtimes. It fetches structured podcast insights (transcripts, summaries, outlines, Q&A and mind maps) without a browser or a human in the loop.

The indexed listing is a single podwise skill that routes intent to eight workflows (catch-up, weekly recap, episode notes, topic research, episode debate, language learning, discover and refine taste) or runs the CLI directly. The same capabilities are also exposed as an MCP server, with a hosted endpoint at mcp.podwise.ai.

## Installation

Install the CLI first, then authorize it, then add the skill. Homebrew:

```bash
brew install hardhackerlabs/podwise-tap/podwise
```

Or the install script:

```bash
curl -sL https://raw.githubusercontent.com/hardhackerlabs/podwise-cli/main/install.sh | sh
```

Authorize in your browser and verify the key:

```bash
podwise auth
podwise config show
```

Then add the skill:

```bash
npx skills add hardhackerlabs/podwise-cli
```

The CLI and API key must be set before the skill will work.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| podwise | 323 | Search and monitor podcasts, ask questions and extract insights from transcripts, and turn episode URLs, YouTube videos or local audio into summaries, chapters, Q&A, mind maps and highlights. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Podcasts are hours of audio an agent cannot read directly; this suite turns them into structured text an agent can search, summarize and reason over. The skill routes intent to workflows, so a Hermes agent gets the right steps (a weekly recap, a topic deep-dive, language cards) without hand-rolling them. The MCP server exposes the same tools for non-CLI agents, so the suite works across Gemini CLI, Claude Desktop and Cursor. Because the CLI is agent-first, results come back as structured artifacts rather than a browser session.

## Usage

| You say | What happens |
|---|---|
| "What did I miss this week?" | Routes to the catch-up or weekly-recap workflow and lists new episodes with highlights. |
| "Summarize this episode" | Processes the episode URL and returns a summary, transcript, chapters and Q&A. |
| "Research a topic across my podcasts" | Routes to topic-research and compiles insights from multiple episodes. |
| "Make flashcards from this episode" | Routes to language-learning and generates Anki cards from the transcript. |
| "Recommend new podcasts for me" | Routes to discover and suggests shows based on your taste profile. |
| "Ask a question from these transcripts" | Runs the ask command and answers from podcast transcript content. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/hardhackerlabs/podwise-cli/main/skills/SKILL.md | head -20
```

The skill references the CLI and installation docs, so verify `podwise --help` runs and `podwise config show` prints a key after setup.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| podwise | Pass | Warn | Warn |

The single sampled listing carries 1 Pass and 2 Warn across the three scanners, with the Warn cells on Socket and Snyk. The CLI stores its API key at ~/.config/podwise/config.toml, so keep that file private and review the install script before piping it to sh.

## Limitations

- Snapshot data, verified 2026-12-28: 323 combined installs across 1 indexed listing; 424 GitHub stars; MIT; last pushed 2026-12-21. Counts drift over time.
- The skill needs the CLI installed and an API key set before any workflow runs.
- podwise.ai is a paid service; the CLI is the client, and processing happens on Podwise's side.
- The install script is piped straight to sh; download and review it before running if you prefer.

## Related

- [Arcmira MCP - YouTube Research for Agents](/hermes/skills/catalog/arcmira-mcp-setup)
- [Cangjie Skill - Content Distillation Setup Guide](/hermes/skills/catalog/kangarooking-cangjie-skill-setup)
- [Youtuber Skills - YouTube Creator Workflow Setup](/hermes/skills/catalog/ravsau-youtuber-skills-setup)
- [AiHaoJi Skills - AI Video Notes and Transcription Setup](/hermes/skills/catalog/aihaoji-agent-aihaoji-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `podwise --help` and load the skill's references/cli.md before running any command.
- Run the refine-taste workflow first so later outputs are personalized.
- For a single self-contained operation, run the CLI directly instead of loading a workflow.
- Prefer the hosted MCP endpoint at mcp.podwise.ai when you want no local process.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
