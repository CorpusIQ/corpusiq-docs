---
title: "Vox Collage B-roll - Paper Collage Explainer Setup"
description: "megatroll222/vox-collage-broll: 0.1K combined installs across 1 listing; turns a spoken line into a paper-collage explainer video with MaxFusion MCP."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/megatroll222-vox-collage-broll-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "video generation", "explainer video", "claude code"]
---

# Vox Collage B-roll - Setup Guide

**Source:** [megatroll222/vox-collage-broll](https://www.skills.sh/megatroll222/vox-collage-broll) via skills.sh - 0.1K combined installs across 1 indexed listing; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 353 stars, NOASSERTION on GitHub (README states MIT), `main` branch, last pushed 2026-07-17, skill at the repository root (SKILL.md) with example GIFs and MP4s, 9 files.
**Category:** Video generation (paper-collage explainer videos from a spoken line via Claude Code and MaxFusion MCP)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

vox-collage-broll is a Claude Code skill that turns a single spoken sentence into a premium editorial paper-collage explainer video: 9:16, 5 seconds, halftone cut-outs assembling piece by piece on a bold color field, optionally with a fitted voiceover. It is an English adaptation of gbro-collage-broll by pyang5166, rebuilt for Claude Code with the MaxFusion MCP server and a voiceover-fitting stage added.

The skill enforces a three-gate approval flow (metaphors first, stills second, video last), a locked visual language with color semantics, assemble-from-empty motion, and self-QA with a repair playbook. You approve at each gate, so nothing burns generation cost on an unapproved idea.

## Installation

The README carries no `npx skills add` command. It installs the skill by dropping SKILL.md into the skills directory and connecting the MaxFusion MCP server:

```bash
mkdir -p ~/.claude/skills/collage-broll-explainers
curl -o ~/.claude/skills/collage-broll-explainers/SKILL.md \
  https://raw.githubusercontent.com/MegaTroll222/VOX-COLLAGE-BROLL/main/SKILL.md
```

```bash
claude mcp add --transport http maxfusion https://mcp.maxfusion.ai/mcp
```

The first MCP call asks you to authenticate with your MaxFusion account. The skills.sh listing command is `npx skills add megatroll222/vox-collage-broll`, which the README does not document.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| collage-broll-explainers | 121 | Turn a spoken line into a 9:16 paper-collage explainer video with a three-gate approval flow, assemble-from-empty animation and self-QA, optionally with a fitted voiceover. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A good explainer visual is one sharp idea, not a slideshow, and the difference between an approved still and a wasted render is the gate in between. This skill encodes both: it proposes visual metaphors and waits, generates the still and waits again, then animates the scene assembling itself from an empty color field.

The locked visual language is the part builders can reuse. Flat paper fields, black-and-white halftone cut-outs, colored cardstock accents and color semantics are a system, not a per-video guess, so a Hermes agent produces a consistent look across a series instead of inventing one each time.

Self-QA closes the loop: contact sheets, first-frame purity checks, end-frame comparisons and an anti-fake-lettering rule set catch the failure modes that actually happen, and a repair playbook tells the agent how to fix them.

## Usage

| You say | What happens |
|---|---|
| "Make a collage b-roll for 'Nobody misses washing dishes by hand'" | Proposes visual metaphors, waits for approval, then animates the scene assembling from an empty field. |
| "Turn this line into a paper-collage clip" | Runs the three-gate flow: metaphor, still, then assemble-from-empty animation. |
| "Add a fitted voiceover to this collage" | Picks a voice, generates the line, trims silence and fits it into the 4 to 5 second window. |
| "Check this collage clip frame by frame" | Runs self-QA: contact sheets, first-frame purity, end-frame comparison and a repair playbook. |
| "Make a collage explainer without MaxFusion" | Falls back to your own Google AI Studio and ElevenLabs keys for stills, video and voiceover. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/MegaTroll222/VOX-COLLAGE-BROLL/main/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md for the approval protocol.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| collage-broll-explainers | Warn | Pass | Pass |

The single sampled listing warns on Gen Agent Trust Hub and passes Socket and Snyk (2 Pass, 1 Warn, 0 Fail).

## Limitations

- Snapshot data, verified 2027-01-01: 121 combined installs across 1 indexed listing; 353 GitHub stars; NOASSERTION; last pushed 2026-07-17. Counts drift over time.
- The skills.sh source is lowercase megatroll222/vox-collage-broll while the GitHub repository is MegaTroll222/VOX-COLLAGE-BROLL, so install and raw URLs use different casing.
- It requires the MaxFusion MCP server (or your own Google AI Studio and ElevenLabs keys) and local ffmpeg; a sandboxed agent can run the gates but skips frame prep and self-QA.
- GitHub reports NOASSERTION while the README states MIT.
- It is an English adaptation of gbro-collage-broll by pyang5166, who designed the visual language, gates and QA playbook.

## Related

- [Take One - One-Line Video Studio Skill Setup](/hermes/skills/catalog/talsiach-take-one-setup)
- [BB Video - Code-Made Explainer and Promo Skill Setup](/hermes/skills/catalog/bubblebrainbb-bb-video-setup)
- [DaVinci Resolve Skills - Video Editing Skill Suite](/hermes/skills/catalog/davinci-resolve-skills-setup)
- [OpusClip Skills - Video Clipping Suite Setup](/hermes/skills/catalog/opus-pro-opus-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Approve the metaphor before stills and the still before video; the two gates prevent wasted generation cost.
- Keep ffmpeg and the MaxFusion MCP connected; frame prep, QA and voiceover fitting run locally.
- If you skip MaxFusion, swap the maxfusion tool calls for Google AI Studio and ElevenLabs scripts; everything else stays the same.
- The skill locks the video model to a single choice and never offers alternatives.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
