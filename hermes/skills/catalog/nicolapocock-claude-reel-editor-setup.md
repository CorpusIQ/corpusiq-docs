---
title: "Claude Reel Editor - Branded Reel Cutdown Setup"
description: "nicolapocock/claude-reel-editor: 1.1K combined installs. Turn a raw talking-head clip into a branded reel with review before render, on HyperFrames."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nicolapocock-claude-reel-editor-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "reels", "hyperframes"]
---

# Claude Reel Editor - Setup Guide

**Source:** [nicolapocock/claude-reel-editor](https://www.skills.sh/nicolapocock/claude-reel-editor) via skills.sh - 1.1K combined installs across 1 indexed listing; first seen Dec 18, 2026 (morning sweep)
**GitHub:** [nicolapocock/claude-reel-editor](https://github.com/nicolapocock/claude-reel-editor) (52 stars; MIT; pushed 2026-11-01; branch main; one skill in `skills/reel-editor/SKILL.md` with references/, review/ and 17 scripts, 40 files total)
**Category:** Video Editing / Short-Form Content
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skill, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

nicolapocock publishes a single skill that turns a raw talking-head clip into a finished short-form reel in the creator's own brand. The author describes it as a personal tool that is improving with use: it cleans up audio, cuts filler words, and produces captions and graphics that match the spoken content, with an optional CapCut draft for people who want to tweak captions and sound themselves.

The workflow is review-first. Nothing renders until the user approves it on a private reel-review page hosted on the creator's claude.ai account, where cuts, graphics, caption wording and the colour grade can be checked before the final render. It is built on HyperFrames for graphics and captions, and the author marks it early status with an honest list of what it cannot do yet.

## Installation

```bash
npx skills add heygen-com/hyperframes
npx skills add nicolapocock/claude-reel-editor
```

Then run the doctor check the README documents to confirm ffmpeg, node and the HyperFrames skills are present:

```bash
bash ~/.claude/skills/reel-editor/scripts/doctor.sh
```

Optional CapCut route, one-time connector add:

```bash
claude mcp add --transport http --scope user capcut_creation https://www.capcut.com/api/external_mcp
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| reel-editor | 1,079 | Turn a raw talking-head clip into a branded short-form reel with review before render |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Short-form editing is a loop of look, tweak, re-render, and an agent that only runs the render step produces reels nobody approves. This skill front-loads a review page where the user scrubs the rough cut, taps filler words to restore or cut, keeps or drops each graphic, and fixes caption wording before any full render, so the expensive step runs exactly once on an approved cut.

The second gain is brand persistence. The first run asks five minutes of brand questions and saves the answers to `~/reels/brand.md` and `brand.json`, so every subsequent edit matches the creator's colours, fonts, caption style and call to action without re-explaining them.

The third is a clear cost boundary. Transcription runs locally with whisper by default, rendering happens on the user's own laptop, and the only optional spend is an ElevenLabs key for tighter caption timing, which is billed separately.

## Usage

| You say | What happens |
|---|---|
| "Edit this into a reel" | The skill cuts the clip, cleans audio and builds a rough cut for review |
| "Set up my brand" | It runs the brand interview and saves the brand files |
| "Make a cover" | It opens the thumbnail studio to produce a reel cover |
| "Send it to CapCut" | It builds an editable CapCut draft for captions and sound |

## Verification

Read the skill definition before installing, then run its own doctor check. The URLs below returned HTTP 200 when checked with curl on Dec 18, 2026:

```bash
curl -sL https://raw.githubusercontent.com/nicolapocock/claude-reel-editor/main/skills/reel-editor/SKILL.md
curl -sL https://raw.githubusercontent.com/nicolapocock/claude-reel-editor/main/README.md
```

The README's health check:

```bash
bash ~/.claude/skills/reel-editor/scripts/doctor.sh
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| reel-editor | Pass | Pass | Warn |

Gen Agent Trust Hub and Socket pass; Snyk raises one Warn. The skill's data-flow deserves a read before use: transcription runs locally with whisper by default, but low-resolution previews of the clip, graphics and sound checks upload to a private page on the creator's claude.ai account, and enabling CapCut uploads the finished video and caption files to the user's CapCut account. The README is explicit that nothing renders or uploads until the user approves it.

## Limitations

- Early status and mac-only: the author tested on a Mac, and Windows and Linux are untested, so the scripts assume a mac environment.
- No background music, no multi-camera edits, and CapCut fonts are limited to the connector's small list, so polished music-driven edits still need a post step.
- CapCut availability is regional: the connector is not available in the US yet and the app is not available in India, so the editable draft is optional and the finished MP4 is the fallback everywhere.
- Roughly 10 GB of free disk is required, and a paid Claude plan is needed because the review page uses Claude Code artifacts.
- Snapshot data, verified 2026-12-18: 1,079 combined installs across 1 indexed listing; 52 GitHub stars; MIT; last pushed 2026-11-01. Counts drift over time.

## Related

- [Remotion Ads - Instagram Reels and Carousel Ad Setup](/hermes/skills/catalog/maartenlouis-remotion-ads-setup)
- [Reelary Skills - Local Footage Search for Agents](/hermes/skills/catalog/reelary-skills-setup)
- [Freelance Motion Skills - Brief, Price, Deliver Setup](/hermes/skills/catalog/freelance-motion-skills-setup)
- [Instagram Agent Skill - Thirteen Account Skills](/hermes/skills/catalog/instagram-agent-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the brand interview first and revisit `~/reels/brand.md` and `brand.json` whenever your style changes; every edit after that inherits the saved look.
- Use the review page to fix captions and graphics before saying "final", since graphics are baked into the video and cannot be changed in the CapCut draft afterward.
- Choose 1080x1920 for Instagram reels and reserve 4K for footage actually shot in 4K, because 4K renders much slower and only looks sharper on 4K source.
- Add your own font to the CapCut brand kit first if the connector's font list is too small for your look.
- Let the doctor script be the first command after install; it catches a missing ffmpeg or HyperFrames skill before the first edit fails mid-render.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
