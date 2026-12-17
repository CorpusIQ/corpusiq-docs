---
title: "AiHaoJi Skills - AI Video Notes and Transcription Setup"
description: "aihaoji-agent/aihaoji-skills: 0.4K combined installs across 2 listings; AI notes and video transcription skill for the AiHaoJi library."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aihaoji-agent-aihaoji-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "notes", "video transcription", "knowledge management"]
---

# AiHaoJi Skills - Setup Guide

**Source:** [aihaoji-agent/aihaoji-skills](https://www.skills.sh/aihaoji-agent/aihaoji-skills) via skills.sh - 0.4K combined installs across 2 indexed listings; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 5 stars, MIT-0 license, `main` branch, last pushed 2026-12-07, SKILL.md at skills/aihaoji/SKILL.md with references/, scripts/ and an agents/openai.yaml compatibility layer.
**Category:** AI notes, video transcription and knowledge management
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

aihaoji-agent/aihaoji-skills connects an agent to Ai好记 (aihaoji.com), an AI audio/video summary and transcription tool that turns video, audio, courses, podcasts and meetings into searchable, structured notes. The skill parses links from Bilibili, Douyin, Xiaohongshu and Xiaoyuzhou, transcribes local and cloud files, and exports to Notion and Obsidian.

The repo ships one SKILL.md (skills/aihaoji/SKILL.md) whose runtime title is Ai好记; the skills.sh index lists two names for it, aihaoji and Ai好记, the latter being the product-facing alias.

## Installation

```bash
npx skills add AiHaoJi-Agent/aihaoji-skills -g
```

The -g flag installs for the current user across detected compatible agents. On first use the agent walks you through creating a developer key at the Ai好记 open platform (aihaoji.com/skill); the key is stored locally and shared across Codex, Claude Code, Hermes and other agents on the same machine. Keep the API key private.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| aihaoji | 304 | Query, read, export, create, organize and auto-classify notes in the user's Ai好记 library, and submit supported links for transcription and summarization. |
| Ai好记 | 127 | The product-facing name of the same skill: AI audio/video summary, video-to-text and multimodal knowledge management with URL parsing and Notion/Obsidian export. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Long-form video, podcast and course content is hard to turn into durable notes by hand. Ai好记 automates that pipeline (transcription, summarization, mind maps, translation) and this skill gives an agent a chat interface to the resulting library.

For a Hermes builder, the value is a real note-management loop: find by title, keyword, time or source URL, read summaries and full transcripts, export Markdown, and organize notes into notebooks, all through the agent. Link parsing extends it to Bilibili, Douyin, Xiaohongshu and Xiaoyuzhou, with Notion and Obsidian as export targets.

The skill is scoped carefully: it routes to the external note library only when no other storage target is named, and write actions (create, move, auto-classify) show a plan and wait for confirmation before touching the API.

## Usage

| You say | What happens |
|---|---|
| `Show my recent notes.` | Lists the user's most recent Ai好记 notes. |
| `Find the note for this URL: https://www.bilibili.com/video/BV...` | Locates the note by its source URL. |
| `Parse this link into my default notebook: https://...` | Submits the URL for transcription and saves it as a note. |
| `Create a notebook called product research.` | Creates a new notebook after showing the plan. |
| `Export this note as Markdown.` | Returns the note's Markdown for export. |
| `Auto-organize my notes from July 2.` | Reads notes and user records, proposes a classification plan, and moves notes after confirmation. |

## Verification

Probe the skill before installing. The SKILL.md returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/aihaoji-agent/aihaoji-skills/main/skills/aihaoji/SKILL.md | head -12
```

The frontmatter names the skill aihaoji and sets AIHAOJI_API_KEY as the primary environment variable for the OpenClaw harness; the open platform reference lives at skills/aihaoji/references/agent-open-platform.md.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| aihaoji | Pass | Pass | Fail |
| Ai好记 | not parsed | not parsed | not parsed |

The sample covers 2 of 2 indexed listings. aihaoji carries Pass on the Gen Agent Trust Hub and Socket, and Fail on Snyk. The Ai好记 row returns not parsed on all three scanners, so no scanner verdict is available for that listing.

## Limitations

- Snapshot data, verified 2026-12-16: 431 combined installs across 2 indexed listings; 5 GitHub stars; MIT-0 license; last pushed 2026-12-07. Counts drift over time.
- aihaoji carries a Snyk Fail, and the Ai好记 listing is not parsed by any scanner, so its security posture is unknown.
- The README is Chinese and positions Ai好记 as a hosted product; the skill needs an Ai好记 account and developer API key.
- YouTube is not supported for link parsing; files must be uploaded on the web for parsing.
- Two indexed names map to one SKILL.md in the tree; the Ai好记 listing has no separate directory counterpart.

## Related

- [NotebookLM Skill - Archived Notebook Query Setup](/hermes/skills/catalog/notebooklm-skill-setup)
- [YouTube Skills - Transcript API Suite for Agents](/hermes/skills/catalog/youtube-skills-setup)
- [Obsidian Agent Skills - Markdown, Bases and Canvas](/hermes/skills/catalog/obsidian-skills-setup)
- [Marswave Skills - Voice, TTS and Slides Setup](/hermes/skills/catalog/marswaveai-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with -g once; the config is shared across compatible agents on the same machine.
- Keep the API key out of shared config; it is a credential, not a public token.
- For write actions (create, move, auto-classify), the skill shows a plan and waits for confirmation first.
- Paste a supported platform URL (Bilibili, Douyin, Xiaohongshu, Xiaoyuzhou) to parse directly; YouTube needs a manual upload.
- Read references/agent-open-platform.md before relying on specific API fields.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
