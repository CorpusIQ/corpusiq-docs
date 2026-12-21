---
title: "PandaStudio Skills - AI Video Editor Agent Setup"
description: "kamskans/pandastudio-skills: 0.3K combined installs across 1 listing; drive the PandaStudio desktop video editor for YouTube and Shorts."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kamskans-pandastudio-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "youtube", "creators"]
---

# PandaStudio Skills - Setup Guide

**Source:** [kamskans/pandastudio-skills](https://www.skills.sh/kamskans/pandastudio-skills) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 2 stars, no LICENSE file, `main` branch, last pushed 2026-12-20, one skill at `skills/pandastudio/SKILL.md` with a `reference/` folder of guides (53 files).
**Category:** Video editing / creator tools
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

The official skills for PandaStudio (WritePanda), the AI desktop video editor for YouTube creators. The single pandastudio skill teaches an agent how to drive the PandaStudio desktop app through its localhost CLI plus MCP server, covering transcript editing, motion graphics, visual edits, audio cleanup, AI metadata and export.

The skill is the authoritative playbook for which verbs to call, in what order, and with what defaults per destination (YouTube long-form, Shorts, TikTok, Reels, LinkedIn or internal Loom-style). It loads whenever a user mentions PandaStudio, WritePanda, asks what video to make next, or asks to edit, trim, export, cut or clean up a video where no other tool is obviously the right fit.

## Installation

Install in one command, which places the skill into every agent it detects (Claude Code, Cursor, Cline, Continue and 40+ others):

```bash
npx skills add kamskans/pandastudio-skills
```

Prerequisites: download and install PandaStudio on macOS or Windows, then enable the automation server under Settings, Automation, and have an agent installed. After install, use `/pandastudio` in Claude Code, or just describe what you want.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pandastudio | 341 | Drive the PandaStudio desktop editor via CLI and MCP: transcript editing, motion graphics, captions, audio and export. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Creator video work is a sequence of small edits (transcribe, cut fillers, add captions, tighten pacing, export) that is tedious by hand but well suited to an agent that knows the exact verb order. The pandastudio skill is that playbook, and it routes per destination so a Shorts cut and a YouTube long-form export follow different defaults.

The skill bundles real capability rather than just prose: 19 motion graphic templates plus arbitrary HTML/CSS/JS rendering, eight caption styles, DeepFilter noise removal, local-LLM metadata for titles and descriptions, and MP4 export with quality presets and async job polling.

For a Hermes agent, the value is the contract discipline: the skill is explicit that project state is edited through the CLI or MCP, and that the editor owns the file format, so the agent does not try to rewrite project files directly.

## Usage

| You say | What happens |
|---|---|
| "Open my latest recording and remove the filler words and silences" | Transcribes the clip and deletes filler words and dead air by ID. |
| "Add bold captions and export an MP4" | Applies one of the eight caption styles and queues an MP4 export. |
| "Make a Shorts cut of this video" | Loads the Shorts defaults and tightens the cut for that destination. |
| "Add a zoom and a lower third here" | Applies the visual edit to the selected clip region. |
| "Generate a YouTube title and description" | Runs the local LLM metadata generation for the video. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/kamskans/pandastudio-skills/main/skills/pandastudio/SKILL.md | head -8
```

After installing, confirm the desktop app is running with the automation server toggled on, then ask the agent to open a recent recording to verify the CLI connection.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pandastudio | Pass | Pass | Warn |

The sample covers the single indexed listing. The skill passes the Gen Agent Trust Hub and Socket scanners and carries a Warn on Snyk. It drives a local desktop app over a localhost CLI and MCP server, so keep the automation server off when you are not actively using it.

## Limitations

- Snapshot data, verified 2026-12-20: 341 combined installs across 1 indexed listing; 2 GitHub stars; no LICENSE file; last pushed 2026-12-20. Counts drift over time.
- The repository has no LICENSE file, so there is no stated grant to reuse or redistribute the skill content.
- The skill only works with the PandaStudio desktop app installed and the automation server enabled; it is macOS and Windows only.
- It is not for cloud video APIs (HeyGen, Runway, Sora); those are out of scope by design.
- The desktop app is closed-source, so the agent can drive it only through the documented CLI and MCP surface.

## Related

- [Elastic Agent Skills - Elasticsearch and Kibana Suite](/hermes/skills/catalog/elastic-agent-skills-setup)
- [Agently Skills - Framework Agent Development Setup](/hermes/skills/catalog/agently-skills-setup)
- [AgentMail Skills - Agent Email Inbox Setup](/hermes/skills/catalog/agentmail-skills-setup)
- [AISkillStore Marketplace - Agent Skills Setup Guide](/hermes/skills/catalog/aiskillstore-marketplace-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Enable the automation server only when you need it; the skill drives the app over a localhost surface you can leave off.
- Read `reference/commands.md` for the exact verb.noun schema before scripting a multi-step edit.
- Use the destination defaults; Shorts and YouTube long-form follow different export and pacing rules.
- For a new project, ask "what video should I make next" and let the skill's ideas and competitor-research path answer first.
- Keep project edits in the app via CLI or MCP; the editor owns the file format, so never rewrite project files directly.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
