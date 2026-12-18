---
title: "Ghost Editor - AI Video Editing for Agents Setup"
description: "kurbaitaev/ghost-editor: 0.9K combined installs across 2 listings; open-source AI video editor turning raw takes into 21-style reels."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kurbaitaev-ghost-editor-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "content production", "short-form video"]
---

# Ghost Editor - Setup Guide

**Source:** [kurbaitaev/ghost-editor](https://www.skills.sh/kurbaitaev/ghost-editor) via skills.sh - 0.9K combined installs across 2 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 1,430 stars, MIT license, `main` branch, last pushed 2026-12-17, skill at the repo root `SKILL.md` plus `skills/zernio/SKILL.md` (409 files).
**Category:** AI video editing / content production
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

ghost-editor is an open-source AI video editor for Claude Code: a raw talking-head take goes in and a finished reel comes out, rendered locally on a Mac. It edits in 21 named styles (Clean OS, Seoul list, RESULT, stan style, Explainer, POV montage, Kinetic doc, Whiteboard, Step Deck, Product page, Tactile paper, Caption News, News Package, Telestrator, Halftone Dossier, Swiss Grid, Data Story, Hologram HUD, Paper collage, Solomon, Face RESULT) plus one-word presets.

The companion zernio-publish skill posts or schedules finished reels on Instagram, TikTok or YouTube Shorts through the Zernio MCP, with a hard preview-and-approve step before any upload. Editing works without Zernio; publishing is the only part that needs an account.

## Installation

The README installs by clone, not by package (it carries no `npx skills` line):

```text
Install the ghost-editor skill: clone https://github.com/kurbaitaev/ghost-editor into ~/.claude/skills/ghost-editor (in Codex, also link it into ~/.codex/skills/ghost-editor) and follow its docs/INSTALL.md.
```

To update (your own edits stay):

```bash
git -C ~/.claude/skills/ghost-editor pull --ff-only && bash ~/.claude/skills/ghost-editor/scripts/link_skills.sh
```

The skills.sh listing command (the README carries none) is:

```bash
npx skills add kurbaitaev/ghost-editor
```

The install sets up ffmpeg, Node, Python, Whisper and OpenCV (about 4 GB of disk) and downloads the music library. It needs a Mac with Apple silicon and a paid Claude Code plan; Windows is a community port not run since v0.3.0, and Linux and Intel Macs are untested.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ghost-editor | 849 | Editing talking-head takes into finished reels in 21 styles, rendered locally on a Mac. |
| zernio-publish | 4 | Posting or scheduling finished reels on Instagram, TikTok or YouTube Shorts via Zernio. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Local AI video editing is a strong fit for agent skills because the pipeline (transcribe, cut, caption, grade, render) is a long chain of deterministic steps a coding agent can execute, but only if the procedure is written down. ghost-editor is that procedure: it ships the skill, the 21 styles, the recipes and the scripts together, so the agent runs the raw-to-ready loop on the user's own machine without uploading footage anywhere.

Two design choices stand out. The skill keeps each style as an editable recipe directory (SYSTEM.md, catalog.json and a build script), which is the source of truth an agent can extend to make a new style. And the publish skill enforces a hard stop: it previews the file, accounts, caption and time, then uploads only after an explicit yes. That approval gate is a pattern worth copying for any skill that triggers irreversible external writes.

The trade-offs are concrete: it needs Apple silicon, about 4 GB of disk and a paid Claude Code plan, and a Gemini API key is only needed for the optional B-roll check.

## Usage

| You say | What happens |
|---|---|
| "Edit ~/Downloads/my-video.mov into a reel in Clean OS" | Runs the ghost-editor pipeline and renders the take in Clean OS style. |
| "Make my video look like this reel: ~/Downloads/reel-i-love.mp4" | Studies the reference reel and edits yours the same way. |
| "Cut these POV clips into a reel" | Cuts smart-glasses or GoPro clips into a story. |
| "Post my finished reel to Instagram and TikTok tomorrow at 10 AM" | Runs a Zernio dry run, shows the preview, and waits for your yes before posting. |
| "Make a kinetic doc from this talk" | Produces a black-and-white archive documentary with one red accent. |
| "Make a Seoul list from my voice-over" | Builds a voice-over list over fast B-roll and white collage pages. |

## Verification

Confirm both skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/kurbaitaev/ghost-editor/main/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/kurbaitaev/ghost-editor/main/skills/zernio/SKILL.md | head -12
```

After installing, follow `docs/INSTALL.md` to set up the toolchain, then start a new session before the first edit.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ghost-editor | not parsed | not parsed | not parsed |
| zernio-publish | Pass | Pass | Fail |

The sample covers 2 of 2 indexed listings. ghost-editor carries no parsed verdicts on any scanner (not parsed), and zernio-publish carries Pass on the Gen Agent Trust Hub and Socket plus a Snyk Fail. The ghost-editor pipeline runs many local scripts and downloads models, music and fonts during install, so review the scripts before first run; the zernio-publish Snyk Fail sits on a skill that uploads files to a third-party service.

## Limitations

- Snapshot data, verified 2026-12-18: 853 combined installs across 2 indexed listings; 1,430 GitHub stars; MIT license; last pushed 2026-12-17. Counts drift over time.
- Requires a paid Claude Code plan and a Mac with Apple silicon; Windows is a community port not run since v0.3.0, and Linux and Intel Macs are untested.
- ghost-editor has no parsed skills.sh security verdicts on any scanner; treat it as community code and review its scripts before first run.
- The install is a clone-based local setup (git pull plus a link script to update), not a package install; editing works without Zernio while publishing needs a Zernio account.
- The 21 styles are the current version's count; older listings may show 7.

## Related

- [CapCut CLI - Agent-Driven Video Editing Setup](/hermes/skills/catalog/capcut-cli-setup)
- [RunComfy Agent Skills](/hermes/skills/catalog/runcomfy-agent-skills-setup)
- [Video Use - Edit Videos With Coding Agents](/hermes/skills/catalog/video-use-setup)
- [FFmpeg Skill - Local Video Editing for Agents Setup](/hermes/skills/catalog/ffmpeg-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Give the agent a concrete style name or a reference reel; both are supported inputs.
- The Zernio publish skill always previews first and uploads only after an explicit yes; keep that gate.
- A 60-second reel takes roughly 15 to 25 minutes of machine time on an M3, so batch edits accordingly.
- Keep a Gemini API key only if you want the B-roll check; without it that check is skipped.
- Follow docs/INSTALL.md for the full setup, which installs ffmpeg, Node, Python, Whisper and OpenCV.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
