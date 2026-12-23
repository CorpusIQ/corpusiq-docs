---
title: "Coroboros Agent Skills - Claude Code Suite Setup"
description: "coroboros/agent-skills: 1.1K combined installs across 24 listings; workflow, coding, design, media and writing skills for Claude Code agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/coroboros-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "markitdown", "design"]
---

# Coroboros Agent Skills - Setup Guide

**Source:** [coroboros/agent-skills](https://www.skills.sh/coroboros/agent-skills) via skills.sh - 1.1K combined installs across 24 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 5 stars, MIT license, `main` branch, last pushed 2026-12-23, skills under `skills/` grouped by plugin, 589 files.
**Category:** Claude Code skills / agent workflow (coding, design, media, writing, Claude Code meta)
**Quality Tier:** 🟡 Yellow. 20 of 24 sampled skills, 3 scanners each: 51 Pass, 9 Warn, 0 Fail.

Coroboros Agent Skills is a Claude Code-first skill collection spanning workflow, coding, design, media, productivity, and writing. Skills are grouped into plugins, and the README documents each plugin's usage, flags, and behavior.

The collection is tested per skill and scanned by Cisco's `skill-scanner`. The top listings are markitdown (document-to-Markdown conversion) and code-ultrareview (a thorough pre-commit review), with a design cluster (award-design, design-system, frontend-dev) and a media cluster (audio-loop, video-loop, suno-produce) below them.

## Installation

Install via skills.sh:

```bash
npx skills add coroboros/agent-skills
npx skills add coroboros/agent-skills --skill <name>
```

Requirements are bash, python3 (3.10+, stdlib only, no pip install needed), and a filesystem. Some skills wrap external CLIs, each declared in its SKILL.md.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| markitdown | 420 | Extract document text as Markdown with Microsoft's MarkItDown CLI. |
| code-ultrareview | 324 | Review a code or instruction diff across correctness, tests, style, intent and performance. |
| award-design | 45 | Art direction for award-level landing pages, portfolios, product and marketing sites. |
| humanize-en | 27 | Remove AI writing tells from English prose while preserving meaning and structure. |
| write-clear-readme | 25 | Author, restructure, audit or polish a project README for clarity and scannability. |
| design-system | 25 | Govern DESIGN.md tokens during UI edits, or audit, diff, export and initialize a design system. |
| claude-md | 24 | Create, audit or update CLAUDE.md and .claude/rules/ instructions for Claude Code. |
| agent-creator | 23 | Create or update Claude Code subagent definitions in .claude/agents/. |
| video-loop | 23 | Prepare a background video loop for a website with optional crossfade and encoding. |
| apex | 23 | Complete substantial changes through analysis, planning, implementation and verification. |
| forge | 22 | Research a consequential decision and prepare an implementation plan before code. |
| brand-voice | 21 | Create, refresh, compare and validate BRAND-VOICE.md from web, Notion or prose. |
| audio-loop | 20 | Prepare an audio bed for website looping with normalization and FLAC encoding. |
| suno-produce | 18 | Create and revise Suno v5.5 prompt artifacts from a song, track or album brief. |
| scaffold | 17 | Create a new Next.js or Astro project on the bundled Cloudflare Workers stack. |
| oneshot | 17 | Implement a small, focused change with direct exploration and scoped edits. |

The remaining 8 indexed listings range from 1 to 16 installs.

## Why This Matters for Hermes Agents

The design cluster is the standout: award-design owns visual direction, design-system governs tokens, and frontend-dev implements, with explicit ownership boundaries between them. That separation prevents the common failure where one skill both designs and reviews the same work.

code-ultrareview is a genuine pre-commit gate: it validates tool observations and reviewer claims in context, preserves unresolved findings, and blocks a verdict when a required analyzer is missing. A Hermes agent can use it to raise the bar on anything it merges.

markitdown is the utility that pays for itself immediately, converting documents and YouTube transcripts to Markdown so the rest of the pipeline can consume them.

## Usage

| You say | What happens |
|---|---|
| "Convert this PDF to Markdown" | Loads markitdown and extracts the text with the MarkItDown CLI. |
| "Thoroughly review this diff before I commit" | Loads code-ultrareview and reports across correctness, tests, style and performance. |
| "Build an award-level landing page" | Loads award-design for direction, then frontend-dev implements the committed chunks. |
| "Strip the AI tells from this text" | Loads humanize-en and rewrites the prose without filler or hedging. |
| "Scaffold a new Next.js project" | Loads scaffold and creates the project on the bundled Cloudflare Workers stack. |
| "Plan this decision before I code" | Loads forge and produces a Decision or an apex-ready Spec. |
| "Make a loop-ready background video" | Loads video-loop and encodes the clip with optional crossfade and a poster. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/coroboros/agent-skills/main/skills/markitdown/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/coroboros/agent-skills/main/skills/code-ultrareview/SKILL.md | head -12
```

After installing, read each skill's frontmatter `description` to confirm the trigger wording, and check its Requirements section for external CLIs like yt-dlp or Suno.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| markitdown | Pass | Pass | Warn |
| code-ultrareview | Pass | Warn | Warn |
| award-design | Pass | Pass | Pass |
| humanize-en | Pass | Pass | Pass |
| write-clear-readme | Pass | Pass | Pass |
| design-system | Pass | Pass | Pass |
| claude-md | Pass | Pass | Pass |
| agent-creator | Pass | Pass | Pass |
| video-loop | Pass | Pass | Pass |
| apex | Pass | Pass | Warn |
| forge | Pass | Pass | Warn |
| brand-voice | Pass | Pass | Pass |
| audio-loop | Pass | Pass | Pass |
| suno-produce | Pass | Pass | Pass |
| scaffold | Pass | Pass | Pass |
| oneshot | Pass | Pass | Warn |
| notion | Pass | Pass | Warn |
| ultrapex | Pass | Pass | Pass |
| download-media | Warn | Pass | Warn |
| frontend-dev | Pass | Pass | Pass |

The sample covers 20 of 24 indexed listings. No skill carries a Fail; nine carry Warns spread across Gen Agent Trust Hub, Socket, and Snyk (download-media is the only one with a Gen Agent Trust Hub Warn). These are prompt-and-workflow skills, so the risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 1,124 combined installs across 24 indexed listings; 5 GitHub stars; MIT license; last pushed 2026-12-23. Counts drift over time.
- Skills are grouped into plugins, so a single `npx skills add` pulls the whole collection rather than one skill.
- Some skills wrap external CLIs (yt-dlp, Suno, Notion MCP); each dependency is declared in its SKILL.md and installs separately.
- markitdown's image OCR and audio transcription require optional verified backends plus data-transfer permissions.
- Companion skills live in their own tool's repo and install from there, not from this repository.

## Related

- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)
- [Creative Writing Skills - Fiction Agent Suite Setup](/hermes/skills/catalog/creative-writing-skills-setup)
- [GSD Core - Spec-Driven Development Workflow Skills](/hermes/skills/catalog/gsd-core-setup)
- [Manifest Dev - Spec-Driven Agent Workflow Setup](/hermes/skills/catalog/manifest-dev-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use markitdown to convert files to Markdown and code-ultrareview for a pre-commit thorough review.
- Reach for /oneshot for small fixes, /apex for structured implementation, and /forge for planning-only decisions.
- Let award-design own visual direction and frontend-dev own everyday UI and dashboards.
- Apply humanize-en to strip AI writing tells from English prose before shipping.
- Use scaffold for a fresh Next.js or Astro project on the bundled Cloudflare Workers stack.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
