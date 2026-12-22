---
title: "Tella Agent Skills - Video Editing Suite Setup"
description: "tellahq/skills: 2.1K combined installs across 22 listings; Tella video editing and motion graphics skills for AI agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tellahq-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "motion graphics", "screencast"]
---

# Tella Agent Skills - Setup Guide

**Source:** [tellahq/skills](https://www.skills.sh/tellahq/skills) via skills.sh - 2.1K combined installs across 22 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 4 stars, MIT license, `main` branch, last pushed 2026-12-19, 22 skills under `skills/<name>/SKILL.md` with an `agents/openai.yaml` per skill (57 files).
**Category:** Video editing / motion graphics
**Quality Tier:** 🟠 Orange. 20 of 22 sampled skills, 3 scanners each: 53 Pass, 5 Warn, 2 Fail.

Tella Agent Skills is a suite from Tella (tella.com) for editing and visually verifying Tella videos through the Tella MCP server. The 22 skills cover the full editing pipeline: cutting mistakes, laying out clips, screen callouts, titles, motion graphics, transitions, camera moves, and turning recordings into Shorts, launch videos and changelog videos.

The skills are distributed as one repository that also serves as the Tella plugin for Claude Code, Cursor and Google Antigravity. Every plugin bundles the skills with one remote MCP server at api.tella.com/mcp, so there are no local servers or hooks. One skill, tella-audio-sync, ships a Python script kept as text that the agent writes out and runs locally to fix lip sync; every other skill is instructions only.

## Installation

```bash
npx skills add tellahq/skills
```

The same repository is the Tella plugin for several hosts. In Claude Code:

```text
/plugin install tella --marketplace tellahq/skills
```

For Cursor, install from the Cursor Marketplace or copy the repo into `~/.cursor/plugins/local/tella`. For Google Antigravity, install from GitHub:

```bash
agy plugin install https://github.com/tellahq/skills
```

Each host asks you to sign in to Tella in your browser the first time a Tella tool runs; no API key is stored locally.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| tella | 135 | Analyze, edit and visually verify Tella videos: trims, layouts, overlays, zooms, captions, export. |
| tella-auto-cut | 117 | Tighten a Tella video in one pass: cut mistakes, filler words and pauses, then clean the seams. |
| tella-auto-layouts | 115 | Lay out a clip automatically with timed layout changes where they help the viewer. |
| tella-remove-mistakes | 113 | Remove recording mistakes (false starts, retakes, repeated phrases) from the transcript. |
| tella-explainer-graphics | 100 | Turn an explanation into a diagram that builds itself as the speaker talks. |
| tella-title-cards | 99 | Design a matching set of title graphics: opening title, chapter cards, name tags, end card. |
| tella-screen-callouts | 99 | Point at things in a screen recording with callouts, labels and numbered steps. |
| tella-data-callouts | 98 | Show spoken numbers as animated stats, bars, percentages and count-ups. |
| tella-motion-design | 97 | Shared rules for motion graphics: one look per video, graphics timed to speech. |
| tella-kinetic-type | 97 | Add kinetic typography: animated text that lands on the spoken word. |
| tella-camera-moves | 96 | Move the camera with purpose: zooms, punch-ins, pans and focus pulls. |
| tella-short | 95 | Turn a video into a vertical Short, Reel or TikTok with captions and a hook. |
| tella-transitions | 91 | Choose and build transitions that fit each cut, checked for flash frames. |
| tella-ui-interactions | 89 | Recipes for animating product UI: presses, toggles, tabs, loading, counters. |
| tella-ui-parallax | 88 | Turn a real screenshot into a parallax shot by stacking masked depth layers. |
| tella-ui-redraw | 87 | Redraw real product screens natively as live shapes that stay sharp at any zoom. |
| tella-plan-video | 87 | Plan a video before recording: point, outline, script and storyboard. |
| tella-launch-video | 87 | Make a launch, promo or feature announcement video from planning to end card. |
| tella-changelog-video | 87 | Turn release notes into a short update video, one beat per change. |
| tella-carousels | 87 | Show several images or clips as a carousel that lands on the one that matters. |

The remaining 2 indexed listings range from 31 to 62 installs.

## Why This Matters for Hermes Agents

Tella is one of the cleanest examples of a single-purpose skill family: every skill is scoped to one editing job, each hands off to its siblings ("not for X, use tella-Y"), and one shared skill (tella-motion-design) holds the cross-cutting rules. That decomposition is worth copying for any workflow-heavy domain.

The motion graphics skills show a practical tiering model: text overlays work everywhere, while richer graphics (diagrams, charts, arrows, full-frame type) route through the Tella Motion tools, which the docs flag as beta and not available in every workspace. A builder shipping skills to heterogeneous hosts can copy that "degrade gracefully" split.

The security design is also worth noting: one remote MCP server, no hooks, and the only locally executed code (tella-audio-sync) is a pinned-hash Python script that downloads a MediaPipe model and checks it against its SHA-256 before use.

## Usage

| You say | What happens |
|---|---|
| "Tighten the pacing of my latest video" | Loads tella-auto-cut to cut filler, pauses and mistakes in one pass. |
| "Lay out this product demo automatically" | Uses tella-auto-layouts to add timed layout changes. |
| "Annotate the setup steps in my demo" | Uses tella-screen-callouts for spotlights, labels and numbered steps. |
| "Visualize the architecture I explain at 2:10" | Uses tella-explainer-graphics to build a diagram as you talk. |
| "Make a Short from the best part of this video" | Uses tella-short to cut, caption and format a vertical social clip. |
| "Turn these release notes into an update video" | Uses tella-changelog-video for a one-beat-per-change video. |
| "Add kinetic type to the key moments" | Uses tella-kinetic-type for animated text on the spoken word. |

## Verification

Confirm the skills exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/tellahq/skills/main/skills/tella/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/tellahq/skills/main/skills/tella-auto-cut/SKILL.md | head -12
```

After installing, sign in to Tella from `/mcp` or the first time a Tella tool runs, then pick a workspace. The MCP server endpoint is api.tella.com/mcp (Streamable HTTP over OAuth).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| tella | Pass | Pass | Fail |
| tella-auto-cut | Pass | Pass | Pass |
| tella-auto-layouts | Pass | Pass | Pass |
| tella-remove-mistakes | Pass | Pass | Pass |
| tella-explainer-graphics | Pass | Pass | Pass |
| tella-title-cards | Pass | Pass | Warn |
| tella-screen-callouts | Pass | Pass | Fail |
| tella-data-callouts | Pass | Pass | Pass |
| tella-motion-design | Pass | Pass | Pass |
| tella-kinetic-type | Pass | Pass | Pass |
| tella-camera-moves | Pass | Pass | Pass |
| tella-short | Pass | Pass | Warn |
| tella-transitions | Pass | Pass | Pass |
| tella-ui-interactions | Pass | Pass | Pass |
| tella-ui-parallax | Pass | Pass | Warn |
| tella-ui-redraw | Pass | Pass | Warn |
| tella-plan-video | Pass | Pass | Pass |
| tella-launch-video | Pass | Pass | Pass |
| tella-changelog-video | Pass | Pass | Warn |
| tella-carousels | Pass | Pass | Pass |

The sample covers 20 of 22 indexed listings. Every skill passes the Gen Agent Trust Hub and Socket; two carry a Snyk Fail (tella and tella-screen-callouts) and five carry a Snyk Warn. The only skill that executes code locally is tella-audio-sync, whose Python script pins every dependency and model download to a SHA-256 hash.

## Limitations

- Snapshot data, verified 2026-12-21: 2,057 combined installs across 22 indexed listings; 4 GitHub stars; MIT license; last pushed 2026-12-19. Counts drift over time.
- The skills require a Tella account and sign-in; without a connected workspace the editing tools return nothing.
- The Tella Motion tools (diagrams, charts, arrows, full-frame type) are in beta and not available in every workspace; text overlays are the universal fallback.
- tella-audio-sync is the only skill that runs code locally, and it is beta; it downloads short camera clips and a MediaPipe model, creating a Python environment under ~/.cache/tella-audio-sync/.
- The repo targets Claude Code, Cursor and Antigravity; other SKILL.md-capable agents can read the skills but must connect the MCP server themselves.
- The two skills with a Snyk Fail (tella, tella-screen-callouts) warrant a read of the skills.sh security pages before production use.

## Related

- [Motion Graphics Skills - Launch Video Suite](/hermes/skills/catalog/motion-graphics-skills-setup)
- [Remotion Motion Graphics Skill - Agent Video Setup](/hermes/skills/catalog/remotion-motion-graphics-skill-setup)
- [Auto-Editor Skills - Video & Audio Editing Setup](/hermes/skills/catalog/auto-editor-setup)
- [Motion Graphics Skills - B-roll and Explainer Video](/hermes/skills/catalog/barty-motion-graphics-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load tella-motion-design before any other graphics skill; it holds the shared one-look-per-video rules the rest follow.
- Prefer the plugin install (Claude, Cursor, Antigravity) so the skills and the Tella MCP server arrive together with no extra setup.
- Use tella-auto-cut for filler and pauses, and tella-remove-mistakes when you only want retakes gone; they are not interchangeable.
- Check for flash frames after transitions; the tella-transitions skill frames its work around that.
- Never paste your Tella sign-in details anywhere; the plugins authenticate over OAuth in the browser.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
