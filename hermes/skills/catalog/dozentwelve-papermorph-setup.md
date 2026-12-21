---
title: "Papermorph - Books to Interactive Web Lessons Setup"
description: "dozentwelve/papermorph: 1.1K combined installs across 1 listing; turns books into animated, narrated, interactive web experiences."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dozentwelve-papermorph-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "animation", "education", "video", "interactive"]
---

# Papermorph - Setup Guide

**Source:** [dozentwelve/papermorph](https://www.skills.sh/dozentwelve/papermorph) via skills.sh - 1.1K combined installs across 1 indexed listing; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 3,330 stars, MIT license, `main` branch, last pushed 2026-12-21, one skill at `.claude/skills/papermorph/SKILL.md` plus an engine, scripts and reference docs (8,053 files).
**Category:** Media / education and interactive content generation
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

Papermorph is a single agent skill that turns books, textbooks, stories and ideas into animated, narrated, interactive web experiences. It makes animated web books from reference PDFs, paper-puppet picture books from a story or fairy tale, narrated documentaries, upright shorts for a phone feed, scroll stories and explorable maps.

Everything it produces is a static web page: no server, database or account, and a book is a folder you can host anywhere. The skill plans before it draws, voices the narration word by word, animates to those timings, then has the model review its own output against approved books before fixing what it sees.

## Installation

Install the skill in a project for Claude Code or OpenCode:

```bash
npx skills add DozenTwelve/Papermorph --skill papermorph --agent claude-code
```

Then type `/papermorph`. It finds the PDF in the project (or asks for your story), tells you what kind of book it is, suggests a chapter to try first and how much animation it needs, and offers a recommended option at each step. Choices are saved in `style.json` so later chapters keep the same style. The skill needs `uv`, ffmpeg and Playwright's browsers (`uv run --with playwright playwright install chromium firefox`); narration uses Edge TTS or Kokoro locally, both free, with optional paid ElevenLabs voices and OpenRouter image steps.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| papermorph | 1,111 | Animated, narrated, interactive web books from PDFs, stories and ideas. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Papermorph solves a real content-shape problem: one source turned into many formats. A single Wikipedia article becomes a documentary, three upright shorts, an explorable path and a scroll story, all from the same facts. For a builder producing educational or marketing content with an agent, that means one research pass feeding multiple deliverables instead of one page.

The pipeline is agent-native end to end. The skill plans chapters and storyboards, voices narration, animates to timing, then runs contact-sheet and blank-frame checks, end-to-end tests and a director's review before fixing defects. Large chapters run through a team of subagents, each step on a model you choose, which is the pattern a Hermes builder wants when delegating a long media job.

The output is a folder of static files with a shared player (pause, captions, speed, saved progress), plus optional 1080p MP4 export and SCORM packaging for an LMS. No backend to maintain means the deliverable is portable and cheap to host.

## Usage

| You say | What happens |
|---|---|
| "Turn this textbook PDF into a lesson" | The skill finds the PDF, plans chapters and builds a narrated, interactive lesson. |
| "Make a picture book from this fairy tale" | It storyboards paper-puppet scenes, voices characters and animates the film. |
| "Turn this article into a YouTube Short" | It recuts the content into an upright short under three minutes. |
| "Make an interactive map of Europe in the 1920s" | It builds an explorable map where history plays year by year. |
| "Export this chapter to MP4" | It renders the chapter to 1080p MP4 with subtitles. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/DozenTwelve/Papermorph/main/.claude/skills/papermorph/SKILL.md | head -12
```

After installing, run `/papermorph` and confirm the style file (`style.json`) appears in the project after the first run, or check the agent skills directory for the papermorph folder.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| papermorph | Pass | Pass | Fail |

The single sampled skill passes the Gen Agent Trust Hub and Socket and fails Snyk. The skill runs Playwright, ffmpeg and local TTS, and reaches the network for online TTS and optional OpenRouter calls, so review the scripts and the Snyk report before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 1,111 combined installs across 1 indexed listing; 3,330 GitHub stars; MIT license; last pushed 2026-12-21. Counts drift over time.
- The last-pushed date (2026-12-21) is one day after the snapshot date (2026-12-20); it is carried verbatim and likely reflects a timezone offset.
- The skill carries a Snyk Fail; review the Snyk report and the repository scripts before running it against untrusted inputs.
- Some steps are paid and optional (ElevenLabs voices, OpenRouter image steps); narration and rendering otherwise use free local or online TTS.
- Publishing a book based on someone else's textbook is the user's responsibility to check; the skill produces new explanations and drawings, not the PDF's pages.

## Related

- [Cinematic Skill - Code-Built Film Production Setup](/hermes/skills/catalog/cinematic-film-setup)
- [Cangjie Skill - Content Distillation Setup Guide](/hermes/skills/catalog/kangarooking-cangjie-skill-setup)
- [Stickman Video Director - Faceless Animated Video Setup](/hermes/skills/catalog/stickman-video-director-setup)
- [Dashboard Design Skill - Clean Dashboard UI Setup](/hermes/skills/catalog/abdiraimov-otabek-dashboard-design-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `/papermorph` once to generate `style.json`, then reuse the style so every later chapter matches.
- Install Playwright's Chromium and Firefox browsers up front with `uv run --with playwright playwright install chromium firefox`.
- For an LMS, package the finished book as SCORM with the bundled scripts; a book is also just a folder you can host anywhere.
- Use the subagent team for large chapters and pick the model per step to control cost.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
