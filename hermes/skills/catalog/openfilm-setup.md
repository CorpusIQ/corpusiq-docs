---
title: "OpenFilm - AI Video Agent for Coding Agents Setup"
description: "openfilm/openfilm: 9.7K combined installs across 12 indexed listings, the open source AI video agent that turns coding agents into video agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/openfilm-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "video", "ai video", "motion graphics"]
---

# OpenFilm - Setup Guide

**Source:** [openfilm/openfilm](https://www.skills.sh/openfilm/openfilm) via skills.sh - 9.7K combined installs across 12 indexed listings

**GitHub:** [openfilm/openfilm](https://github.com/openfilm/openfilm), 10,199 stars, MIT license, branch main, last pushed 2026-12-03, not archived. Four skills ship as SKILL.md files under skills/ and plugins/<plugin>/skills/; eight more are OpenFilm Community skills listed on skills.sh.

**Category:** Video - the open source AI video agent with editors to change anything it makes

**Quality Tier:** 🟡 Yellow. 12 of 12 skills sampled: 32 Pass, 4 Warn, 0 Fail verdicts across the three scanners.

OpenFilm turns any coding agent into a video agent, with editors to change anything it makes. A film is a folder with a film.html of clip tracks styled with CSS, and each shot is a web page whose frame(t) function draws any moment with anything a browser can draw. You and the agent work on the same film live: the agent finds footage, music, and voices, writes each shot, and cuts them together while you watch, then you point at a clip, a moment, or a spot in the frame and ask for a change.

The listing covers twelve skills: the core openfilm skill plus four in-repo skills for the film format, media, and canvas, and eight OpenFilm Community skills that teach a way of making a kind of film, from motion graphics and collage to whiteboard explainers and lyric videos.

## Installation

Add the skill (needs Node 22.2+ and ffmpeg):

```bash
npx skills add openfilm/openfilm
```

Then ask for a film, for example "Make a 20-second launch video for my CLI, with music."

Install as an agent plugin from .agents/plugins/marketplace.json:

```bash
codex plugin marketplace add openfilm/openfilm
codex plugin add openfilm@openfilm
```

Claude Code: /plugin marketplace add openfilm/openfilm, then /plugin install openfilm. A desktop app for macOS or Windows ships everything, down to a built-in agent, and works with Claude Code or Codex.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| openfilm | 9,554 | Make videos as web pages: videos, motion graphics, animations, launch films, explainers, music videos |
| media | 20 | Bring music, sound effects, stickers, voice-over, pictures, video, and transcripts into a film |
| motion-graphics | 19 | Premium motion graphics: explainers, promos, title sequences, data stories |
| replicate | 16 | Remake a reference video as close as wanted, frame for frame or by structure, rhythm, look, and motion |
| collage | 16 | Motion graphics in a cut-paper collage style for explainers, promos, stories, and intros |
| whiteboard | 15 | An explainer drawn on a board while a voice explains, word by word |
| vintage-film | 15 | Turn photos and clips into a memory film that looks shot on old film |
| lyric-video | 15 | A lyric video for a song, every word landing on the voice |
| long-to-short | 15 | Turn a long video into short vertical clips that each stand alone |
| canvas | 14 | The planning board beside the edit: storyboards, shots, characters, and ideas |
| edit | 12 | The timeline editor: trim, split, and reorder clips, captions, voice-over, and sound |
| film | 9 | How an OpenFilm film is made and viewed |

All 12 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

OpenFilm is a reference for how to give an agent a real, inspectable video pipeline instead of a black box. A film is a plain folder with a film.html and web-page shots, so an agent can read and edit every layer directly, and every change the person makes lands in the same files the agent works on. The frame(t) contract means the same t always draws the same picture, so an agent can check any frame deterministically and render the same result on any machine. The overrides system keeps hand edits separate from generated code, so the agent can rewrite a page without clobbering what the person changed. Four skills in the repo teach the agent the format before it touches a film, which is the pattern a Hermes agent should follow: read the skill for a task before starting it.

## Usage

| You say | What happens |
|---|---|
| "Make a 20-second launch video for my CLI, with music" | openfilm finds footage, music, and voices, writes each shot, and cuts them together |
| "Point at that clip and speed it up" | the agent knows what you point at in the frame, then edits the clip's speed attribute |
| "Turn this podcast into short vertical clips" | long-to-short cuts short vertical clips that each stand alone and hold attention |
| "Make a lyric video for this song" | lyric-video builds a piece where every word lands exactly on the voice |
| "Storyboard the intro before we edit" | canvas lays out a row of note, picture, and video nodes wired into one cut |
| "Remake this reference video in our style" | replicate rebuilds the video from frame-for-frame to structure, rhythm, and look |

## Verification

After install, confirm the skills registered:

```bash
npx skills list
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/openfilm/openfilm/main/skills/openfilm/SKILL.md
```

Run the CLI to see how to work with the person and OpenFilm's own skills:

```bash
npx -y openfilm@latest
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| openfilm | Pass | Pass | Warn |
| media | Pass | Pass | Warn |
| motion-graphics | Pass | Pass | Pass |
| replicate | Pass | Pass | Pass |
| collage | Pass | Pass | Warn |
| whiteboard | Pass | Pass | Pass |
| vintage-film | Pass | Pass | Pass |
| lyric-video | Pass | Pass | Pass |
| long-to-short | Pass | Pass | Pass |
| canvas | Pass | Pass | Pass |
| edit | Pass | Pass | Warn |
| film | Pass | Pass | Pass |

Across the 12 sampled skills there are 32 Pass and 4 Warn cells. Four skills carry a single Snyk Warn each (openfilm, media, collage, edit); the other eight pass all three scanners.

## Limitations

- Snapshot data, verified 2026-12-02: 9,720 combined installs across 12 indexed listings; 10,199 GitHub stars; MIT license; last pushed 2026-12-03. Counts drift over time.
- The install count is concentrated in the core openfilm skill (9,554); the other eleven listings sit at 20 or below.
- Eight of the twelve listings are OpenFilm Community skills with no SKILL.md counterpart in the GitHub repo; their descriptions come from their skills.sh listing pages.
- The npx skills route needs Node 22.2+ and ffmpeg on the machine; the desktop app bundles these but the plugin route assumes you have them.
- Generated films can call third-party services the person connects in Studio, and media generation can spend service credits.

## Related

- [FFmpeg Skill - Local Video Editing for Agents Setup](/hermes/skills/catalog/ffmpeg-skill-setup)
- [Video Spec Builder - Shot List to Render Setup](/hermes/skills/catalog/video-spec-builder-setup)
- [Agent Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/digitalsamba-agent-video-toolkit-setup)
- [Video Shotcraft - Cinematic Product Video Skill Setup](/hermes/skills/catalog/video-shotcraft-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run npx -y openfilm@latest and follow what it prints: it lists OpenFilm's own skills and how to work with the person.
- Read the film, media, or canvas skill before the task it covers, and re-run it when you need the list again.
- Use openfilm look (a contact sheet) to check frames before rendering, and look --loudness=-14 to gauge online video loudness.
- Keep hand edits in overrides: the agent can rewrite a page and your changes still apply.
- Ask the person before spending service credits on generated music, sound, or video; they confirm paid video in Studio.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
