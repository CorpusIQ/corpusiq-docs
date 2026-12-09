---
title: "Ecliptic AI Skills - Beat-Synced Video Editing Setup"
description: "ecliptic-ai/skills: 1.6K combined installs across 3 indexed listings; two plugins that cut video to music with Gemini and FFmpeg."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ecliptic-ai-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "ffmpeg", "beat sync"]
---

# Ecliptic AI Skills - Setup Guide

**Source:** [ecliptic-ai/skills](https://www.skills.sh/ecliptic-ai/skills) via skills.sh - 1.6K combined installs across 3 indexed listings; first seen December 8, 2026 (Dec 8 evening sweep)

**GitHub:** [ecliptic-ai/skills](https://github.com/ecliptic-ai/skills), 1 star, MIT license, branch main, last pushed 2026-12-05, not archived. Two plugins: Cadence at plugins/cadence/ (an MCP server that measures beats with librosa, loads an edit plan, adjusts clips on a timeline and renders) and Ecliptic at plugins/ecliptic/ (shell scripts that get a JSON cut list from Gemini, edit it and render with FFmpeg). Skills live at plugins/cadence/skills/make-montage/SKILL.md and plugins/ecliptic/skills/beat-sync-video-editing/SKILL.md.

**Category:** Beat-synced video editing plugins for Claude Code and Codex.

**Quality Tier:** 🟠 Orange. 7 Pass, 1 Warn, 1 Fail across 3 sampled skills; beat-sync-video-editing carries a Snyk Fail and agent-native-mcp-architecture carries a Snyk Warn.

ecliptic-ai/skills packages two plugins for making beat-synced video edits inside Codex and Claude Code: Cadence and Ecliptic. Give either one a video and a music track; Gemini analyzes the footage, the agent adjusts the cuts, and FFmpeg renders the edit. Cadence calls MCP tools to measure beats with librosa, load an edit plan, adjust clips on a timeline and render; Ecliptic runs shell scripts to get a JSON cut list from Gemini, edits that file directly and renders it with FFmpeg.

The indexed beat-sync-video-editing skill (1,582 installs) carries the EditPlan format, FFmpeg filter_complex construction and beat-sync editing workflows; make-montage (43 installs) orchestrates Cadence's MCP tools into a beat-synced montage from a video and audio file. A third listing, agent-native-mcp-architecture (1 install), has no counterpart in the current repo tree.

## Installation

Install the instructions with skills.sh (the plugin marketplace below bundles the Cadence MCP server or the Ecliptic scripts):

```bash
npx skills add https://github.com/ecliptic-ai/skills
npx skills add https://github.com/ecliptic-ai/skills --skill beat-sync-video-editing
npx skills add https://github.com/ecliptic-ai/skills --skill make-montage
```

For Codex, register the marketplace, then install either or both plugins:

```bash
codex plugin marketplace add ecliptic-ai/skills
codex plugin add cadence@skills
codex plugin add ecliptic@skills
```

For Claude Code:

```text
/plugin marketplace add ecliptic-ai/skills
/plugin install cadence@skills
/plugin install ecliptic@skills
```

Start the agent with GEMINI_API_KEY exported and set GEMINI_MODEL to choose a model. In a new thread, select the cadence:make-montage or ecliptic:beat-sync-video-editing skill and give it the video path, music path and the edit you want.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| beat-sync-video-editing | 1,582 | Cut video to a music track with the EditPlan format, FFmpeg filter_complex construction and timed beat-synced cuts. |

The remaining 2 indexed listings range from 1 to 43 installs: make-montage (43), which orchestrates Cadence's MCP tools into a beat-synced montage, and agent-native-mcp-architecture (1), which has no counterpart in the current repo tree.

## Why This Matters for Hermes Agents

Beat-synced editing is a strong agent-workflow example because the intermediate artifacts are plain and reviewable: an EditPlan and an FFmpeg filter_complex expression, both of which an agent can inspect, adjust and re-render deterministically. The repo also demonstrates two plugin architectures side by side: Cadence wraps a local MCP server, while Ecliptic runs shell scripts that exchange a JSON cut list with Gemini and hand it to FFmpeg. For a builder, that split is a useful reference for choosing between a schema-heavy MCP approach and a thin script-plus-external-model approach. The Gemini dependency is the main operational consideration: every edit needs GEMINI_API_KEY and a model choice, so cost and latency are per-edit rather than per-install. With only 1 star and a push three days before this snapshot, treat the plugins as a pattern to learn from more than a hardened dependency.

## Usage

| You say | What happens |
|---|---|
| Edit this footage to the song's beat | beat-sync-video-editing builds an EditPlan and constructs FFmpeg filter_complex for timed cuts. |
| Make a 30-second montage with quick cuts | make-montage orchestrates Cadence's MCP tools to measure beats and render a montage. |
| Sync the cuts to the beat of this track | The skill maps beat positions to cut points using librosa-driven measurements. |
| Build FFmpeg filters for this video | It applies the ffmpeg-filters.md reference to construct the filter_complex. |
| Register the plugins in this workspace | The Codex or Claude Code marketplace commands add cadence@skills and ecliptic@skills. |
| Give me a JSON cut list for this song | Ecliptic's Gemini scripts return a JSON cut list you can edit before rendering. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/ecliptic-ai/skills/main/plugins/ecliptic/skills/beat-sync-video-editing/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/ecliptic-ai/skills/main/plugins/cadence/skills/make-montage/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/ecliptic-ai/skills
```

The beat-sync-video-editing SKILL.md, the make-montage SKILL.md and the skills.sh source page all resolve (all three paths return 200).

## Security

skills.sh verdicts for sampled skills (verified December 8, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| beat-sync-video-editing | Pass | Pass | Fail |
| make-montage | Pass | Pass | Pass |
| agent-native-mcp-architecture | Pass | Pass | Warn |

beat-sync-video-editing carries a Snyk Fail and agent-native-mcp-architecture a Snyk Warn. All 3 of 3 listings were sampled.

## Limitations

- Snapshot data, verified December 8, 2026: 1,626 combined installs across 3 indexed listings; 1 GitHub star; MIT license; last pushed 2026-12-05. Counts drift over time.
- agent-native-mcp-architecture (1 install) is indexed but has no counterpart directory in the current repo tree.
- Every edit requires a GEMINI_API_KEY; the plugins do not render without Gemini generating the cut list.
- make-montage depends on Cadence's MCP server, while beat-sync-video-editing uses Ecliptic's shell-script path; the two plugins are separate installs.
- The repo is young and lightly tested: 1 star and a push three days before this snapshot.

## Related

- [FFmpeg Skill - Local Video Editing for Agents Setup](/hermes/skills/catalog/ffmpeg-skill-setup)
- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)
- [CapCut CLI - Agent-Driven Video Editing Setup](/hermes/skills/catalog/capcut-cli-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer the plugin marketplace (Codex or Claude Code) when you want the bundled Cadence MCP server or Ecliptic scripts; the npx skills path installs only the instructions.
- Export GEMINI_API_KEY before starting the agent, and set GEMINI_MODEL to pin the model per session.
- Use --skill beat-sync-video-editing to install just the Ecliptic workflow, or --skill make-montage for the Cadence MCP path.
- Treat the two plugins as separate concerns: Cadence is an MCP server, Ecliptic is a shell-script workflow.
- Read the beat-sync-video-editing references (edit-plan-schema.md and ffmpeg-filters.md) before your first edit.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
