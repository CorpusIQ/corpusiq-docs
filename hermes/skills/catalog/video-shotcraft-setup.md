---
title: "Video Shotcraft - Cinematic Product Video Skill Setup"
description: "vincentwei1021/video-shotcraft: 11.9K combined installs. Cinematic, editable product promos with Remotion: shot cards, beat sync and sound design."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/video-shotcraft-setup/"
robots: "index,follow"
last_updated: "2026-12-01"
tags: ["hermes skill", "agent skill", "skill setup", "video", "remotion", "motion design"]
---

# Video Shotcraft - Setup Guide

**Source:** [vincentwei1021/video-shotcraft](https://www.skills.sh/vincentwei1021/video-shotcraft) via skills.sh - 11.9K combined installs across 1 indexed listing; first seen 2026-12-01 (Dec 1 morning sweep)

**GitHub:** [vincentwei1021/video-shotcraft](https://github.com/vincentwei1021/video-shotcraft), 23,968 stars, Apache-2.0, branch main, last pushed 2026-11-29, not archived. The skill is a single SKILL.md at the repo root with references/ (shot cards, pipeline, sound design) and demos/ (Remotion implementations).

**Category:** AI Video Production - cinematic, editable product promos built with Remotion

**Quality Tier:** 🟡 Beta tier. The single sampled skill returned Pass from Gen Agent Trust Hub and Snyk and Warn from Socket (2 Pass, 1 Warn, 0 Fail).

video-shotcraft is a single, self-contained skill for Claude Code and Codex that turns "make a promo for my product" into a finished MP4. The agent captures your real pages, picks shots from a library of 124 recipe cards (150 motion previews), storyboards the film, animates it with Remotion, cuts it to the beat, adds sound design, checks every frame and hands back an editable Remotion project.

It is not a video generator: every frame is drawn by code from your own screenshots and copy, so the result stays sharp, on-brand and fully editable. The repo also ships a Motion Workbench (a CapCut-style browser editor) and an optional JianYing (CapCut CN) export, plus a six-stage production method documented in references/.

## Installation

Built for Claude Code and Codex. The simplest path is to hand the agent the link (from the README):

```
Install this skill for me: https://github.com/Vincentwei1021/video-shotcraft
```

Or via the skills.sh CLI (from the README):

```bash
npx skills add Vincentwei1021/video-shotcraft
```

Or by hand (from the README): clone and symlink into your agent's skills directory:

```bash
git clone https://github.com/Vincentwei1021/video-shotcraft.git
cd video-shotcraft
ln -s "$(pwd)" ~/.claude/skills/video-shotcraft
ln -s "$(pwd)" ~/.codex/skills/video-shotcraft
```

In mainland China the README suggests cloning from the AtomGit mirror (atomgit.com/VincentWei/video-shotcraft.git) if GitHub is slow.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| video-shotcraft | 11,867 | Creating cinematic, editable product promo videos from screenshots and copy with Remotion, beat sync and sound design |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

video-shotcraft packages an entire production method into one skill: capture, visual direction, storyboarding, sound design, beat sync and final QA live in references/, while the 124 shot cards in references/shots/ form a reusable motion vocabulary with a Remotion implementation for each. Because every shot is a React component, the delivered film is editable code rather than a baked render, which is what makes the output genuinely revision-friendly. The Motion Workbench adds a CapCut-style editor for retiming and swapping shots after delivery, and the JianYing export bridges into the Chinese editing ecosystem. For a Hermes agent builder the repo is a reference for structuring a large, asset-heavy single skill: one SKILL.md entry point, references/ for method, demos/ for runnable implementations, and template/ for a validated starting project.

## Usage

| You say | What happens |
|---|---|
| "Use video-shotcraft to make a promo for my product." | The agent introduces the Ink Press template, captures your pages and builds the film |
| "Make a launch film for this repo with the Ink Press template." | Your screenshots, copy and logo are dropped into the validated template |
| "Use the deck-deal-flyin and row-embed shot cards to present this feature." | The agent builds around those named shots from the Gallery |
| "Design a product close-up inspired by spotlight-hero-card." | One shot is adapted to your product |
| "Install this skill for me: https://github.com/Vincentwei1021/video-shotcraft" | The agent installs the skill for Claude Code or Codex |

## Verification

After install, confirm the SKILL.md landed in your agent's skills directory:

```bash
ls ~/.claude/skills/video-shotcraft/SKILL.md
```

Review the skill before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/vincentwei1021/video-shotcraft/main/SKILL.md
```

Rendering needs Node.js and npm (Remotion), ffmpeg/ffprobe (frame checks), uv (BGM beat analysis) and puppeteer (page capture, installed on demand). Remotion downloads its own headless Chrome on first render.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| video-shotcraft | Pass | Warn | Pass |

The single sampled skill returned Pass from Gen Agent Trust Hub and Snyk and Warn from Socket. Audio is sourced from Freesound with CC0/CC BY filtering, and the template ships 5 BGM tracks plus bundled product screenshots that the README says to replace with your own before publishing.

## Limitations

- Snapshot data, verified 2026-12-01: 11,867 combined installs across 1 indexed listing; 23,968 GitHub stars; Apache-2.0; last pushed 2026-11-29. Counts drift over time.
- Remotion has its own license (free for individuals and small teams; companies may need a paid license), separate from this repo's Apache-2.0.
- Freesound audio is under per-file licenses; retain the project manifest and publish required CC BY credits.
- Rendering on headless Linux needs specific flags (--concurrency=1, a chrome-headless-shell binary, and --browser-executable) per the README.
- The JianYing (CapCut CN) export installer is verified on macOS but untested on Windows.
- Install counts are skills.sh metrics and may not reflect actual repository usage.

## Related

- [Remotion Motion Graphics Skill - Agent Video Setup](/hermes/skills/catalog/remotion-motion-graphics-skill-setup)
- [remotion-best-practices - Video Production Setup](/hermes/skills/catalog/remotion-best-practices-setup)
- [OpenMotion - Open-Source Motion Graphics Studio Setup](/hermes/skills/catalog/nexu-io-openmotion-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Copy shot names verbatim from the Gallery; the agent resolves card names against references/shots/.
- Replace the template's bundled product screenshots with your own before publishing, and anonymize any customer or personal data.
- Keep the delivered Remotion project; every shot is a React component you can edit later.
- Let the agent choose among the three modes (template, free creation, co-creation) instead of defaulting to Ink Press.
- Check Remotion's license terms before shipping a promo for a company.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
