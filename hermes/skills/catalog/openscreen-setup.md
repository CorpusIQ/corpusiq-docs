---
title: "OpenScreen - Demo Recording Skills Setup"
description: "getopenscreen/openscreen: 2.1K combined installs across 8 indexed listings. Screen recording and editing skills for shipping product demo videos."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/openscreen-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "screen recording", "video", "demo"]
---

# OpenScreen - Setup Guide

**Source:** [getopenscreen/openscreen](https://skills.sh/getopenscreen/openscreen) via skills.sh - 2.1K combined installs across 8 indexed listings.

**GitHub:** [getopenscreen/openscreen](https://github.com/getopenscreen/openscreen), 8,611 stars, MIT license, branch main, last pushed 2026-12-01, not archived. 8 skills ship in plugin/skills/<name>/SKILL.md plus design/SKILL.md.

**Category:** Screen recording and demo production - capture, editing, effects, sound, motion, review, and delivery skills for agents

**Quality Tier:** 🟠 Orange. 8 of 8 skills sampled: 17 Pass, 5 Warn, 2 Fail verdicts across the three scanners.

getopenscreen/openscreen is OpenScreen, a free, open-source, GPU-accelerated desktop screen recorder, shipping with eight skills that turn a raw capture into a shippable demo. The suite covers the whole pipeline: openscreen-demo orchestrates the end-to-end workflow, openscreen-capture gets the take, openscreen-motion and openscreen-effects shape zooms and shader effects, openscreen-sound handles narration and loudness, openscreen-review checks the finished video before delivery, and openscreen-deliver exports and hands the video off. openscreen-design rounds out the set.

The skills are not generic advice. Each maps to OpenScreen's own MCP tool surface (startRecording, addZooms, addAudio, addEffect, exportVideo, getAudioReport and the rest), so an agent's edits land in the real editor and render on the GPU. They install through npx skills and load on demand in Claude Code, Codex, Cursor, and other clients, and each names the sibling skill to hand off to instead of duplicating work.

## Installation

The README documents installing the demo skill, which then installs the OpenScreen app if it is missing and connects its MCP server:

```bash
npx skills add getopenscreen/openscreen --skill openscreen-demo -y
```

To install the full suite without naming a skill, use the npx skills form implied by the skills.sh listing:

```bash
npx skills add getopenscreen/openscreen
```

The demo skill then asks you to open a new session and say "continue the OpenScreen demo", the one step an agent cannot do for itself.

The desktop app itself installs per platform: `brew install --cask openscreen` on macOS, `winget install --source msstore OpenScreen` on Windows, or the .deb, .rpm, .pacman, .AppImage and Nix routes on Linux.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| openscreen-demo | 1,619 | End-to-end demo workflow from storyboard to recording, editing, and export |
| openscreen-design | 95 | Interface design tokens, components, and brand guidance bundled with OpenScreen |
| openscreen-capture | 63 | Getting a clean, repeatable take, or a headless scripted capture with Playwright |
| openscreen-review | 60 | The pre-delivery check: contact sheet, full-resolution frame checks, sound measurement |
| openscreen-sound | 58 | Narration, music, and loudness measured with getAudioReport |
| openscreen-motion | 58 | Zoom, callout, and camera placement with motion-design taste |
| openscreen-effects | 57 | Custom WGSL shader effects drawn by the native compositor |
| openscreen-deliver | 57 | Exporting to the right format and size per destination, and handing off |

All 8 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

This suite is a worked example of grounding a skill family in a real tool rather than in advice. Every skill maps a procedure to the specific OpenScreen MCP call that performs it, so the agent's decisions end up as edits in an actual timeline, rendered on the GPU, instead of as a summary of what it would do. The skills are single-responsibility and hand off to a sibling for the adjacent case, which keeps each one short and cheap to load. openscreen-review is the most useful pattern to study: a fixed protocol that looks at the whole film on one contact sheet, then at each cut, zoom, callout, and effect at full resolution, then measures the sound, against an explicit defect checklist, and fixes and looks again. That turns a vague "is it ready?" into a verifiable check. Because the skills drive a real MCP server, they also inherit its limits, so the guide below notes the install surface and the unsigned Windows installer honestly.

## Usage

| You say | What happens |
|---|---|
| "Record a demo of this feature" | openscreen-demo plans the storyboard, records, edits, exports, and attaches the video to the PR |
| "Record this web app without opening a window" | openscreen-capture runs the bundled headless Playwright recipe and turns frames into an OpenScreen project |
| "Add a click ring or a spotlight on the interface" | openscreen-effects writes a WGSL shader through addEffect and setEffect and re-tunes until it looks right |
| "The zooms feel too many and dizzying" | openscreen-motion merges clicks and re-times zooms with addZooms and setZoom |
| "Add a voiceover and make it loud enough" | openscreen-sound places audio and measures LUFS and true peak with getAudioReport |
| "Is the video ready to post?" | openscreen-review runs the fixed protocol, finds defects, fixes them, and looks again |
| "The MP4 is too big for GitHub" | openscreen-deliver shrinks or converts to GIF and attaches it with gh |

## Verification

After install, confirm the skills registered:

```bash
npx skills list
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/getopenscreen/openscreen/main/plugin/skills/openscreen-demo/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| openscreen-demo | Pass | Pass | Fail |
| openscreen-design | Pass | Warn | Pass |
| openscreen-capture | Warn | Pass | Warn |
| openscreen-review | Pass | Pass | Fail |
| openscreen-sound | Pass | Pass | Pass |
| openscreen-motion | Pass | Pass | Warn |
| openscreen-effects | Pass | Pass | Pass |
| openscreen-deliver | Pass | Pass | Warn |

All 8 skills were sampled, so there is no un-sampled remainder. openscreen-sound and openscreen-effects are clean Passes across all three scanners. openscreen-demo and openscreen-review fail Snyk, and the other four skills carry at least one Warn.

## Limitations

- Snapshot data, verified 2026-12-02: 2,067 combined installs across 8 indexed listings; 8,611 GitHub stars; MIT license; last pushed 2026-12-01. Counts drift over time.
- The suite is 8 skills scoped to OpenScreen screen recording and demo production; it is not a general video or audio toolkit.
- The README and SKILL.md guidance are English-only, even though the desktop app ships many interface languages.
- License is MIT under a community continuation of the archived original repository; forks and third-party sites reusing the name are not affiliated.
- Install surface is multi-part: the desktop app (per platform), the npx skills package, and the MCP server connection; the Windows standalone installer is not code-signed, so SmartScreen warns, and the Store build is the checked path.

## Related

- [ScreenCI - Tutorial Videos From One Prompt Setup](/hermes/skills/catalog/screenci-setup)
- [Video Shotcraft - Cinematic Product Video Skill Setup](/hermes/skills/catalog/video-shotcraft-setup)
- [Skills Catalog](/hermes/skills/catalog)
- [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the demo skill first and let it orchestrate the rest: `npx skills add getopenscreen/openscreen --skill openscreen-demo -y`, then open a new session and say "continue the OpenScreen demo".
- Name a skill deliberately when you want one stage, e.g. "use the openscreen-review skill."
- Read each skill's "Not for" line; it names the sibling skill that covers the adjacent case instead of duplicating it.
- Run openscreen-review before any video is attached or posted; it is the fixed pre-delivery check.
- Keep effects light: openscreen-effects lists cost tiers and the pitfalls that waste iterations before you write a shader.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
