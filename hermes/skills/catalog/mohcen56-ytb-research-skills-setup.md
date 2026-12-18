---
title: "YouTube Research Skills - Video Research Suite Setup"
description: "mohcen56/ytb-research-skills: 8.3K combined installs. 11 skills for YouTube research, video breakdowns, channel analysis, hooks and scripts."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mohcen56-ytb-research-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "youtube", "video research", "content strategy"]
---

# YouTube Research Skills - Setup Guide

**Source:** [mohcen56/ytb-research-skills](https://www.skills.sh/mohcen56/ytb-research-skills) via skills.sh - 8.3K combined installs across 11 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** [mohcen56/ytb-research-skills](https://github.com/mohcen56/ytb-research-skills) (175 stars; MIT; pushed 2026-12-12; branch main; 11 skills duplicated across `.claude/skills/<name>/SKILL.md` and `.agents/skills/<name>/SKILL.md`, plus `tools/*.py` helpers, 39 files total)
**Category:** Video Research / YouTube Analytics
**Quality Tier:** 🟡 Yellow. 11 of 11 sampled skills, 3 scanners each: 24 Pass, 9 Warn, 0 Fail.

mohcen56 publishes a YouTube research partner for coding agents. The suite turns Claude Code, Codex or Antigravity/Gemini into a research assistant that watches other videos, pulls transcripts, analyzes channels, tracks what is working in a niche this week, grabs thumbnails and writes scripts in the creator's voice. Everything runs locally and is free; a YouTube API key is only needed for view counts and channel stats.

The 11 skills are tightly coupled around one workflow: collect reference videos into a Canva ideas table, break them down, extract patterns, then produce scripts that hold attention. Install counts sit in a narrow 735 to 791 band, which suggests the suite is usually installed as a unit rather than skill by skill.

## Installation

The README carries no `npx skills add` command; its setup is a git clone plus a Python requirements install. The skills.sh listing command is:

```bash
npx skills add mohcen56/ytb-research-skills
```

README setup (requires Python 3.10+, FFmpeg, and one of Claude Code, Codex or Antigravity):

```bash
git clone https://github.com/Mohcen56/ytb-research-skills
cd ytb-research-skills
pip install -r requirements.txt
```

Optionally add a free YouTube API key for views, channels and comments; the key goes in `tools/.env`, which is never uploaded. Then open the folder and say "run the about me interview". Claude Code reads `CLAUDE.md` plus `.claude/skills/`, Codex reads `AGENTS.md` plus `.agents/skills/`, and Antigravity/Gemini reads `GEMINI.md` first.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| video-breakdown | 791 | Watch a reference video or Short fully and explain why it worked, then turn the lessons into rules |
| channel-analysis | 760 | Deep-analyze a channel over a date range into a visual report of top topics, hooks and formats |
| hook-machine | 758 | Build a data-backed hook rubric from winning videos, then write or grade hooks |
| outlier-pulse | 755 | Daily ranked list of competitor videos that beat the channel's average |
| study | 754 | Study a batch of reels, TikToks or YouTube videos to extract scripts, hooks and structure |
| research | 753 | Save videos to the ideas table in Canva with title, thumbnail, views and outlier score |
| script | 752 | Write, rewrite or punch up a YouTube or reel script in the creator's voice |
| breakout-detector | 751 | Find the exact video where a channel broke out and reverse-engineer what changed |
| bullseye | 748 | Map the audience bullseye (five rings) and set the weekly content mix |
| analyse | 747 | Full research breakdown of one video saved as its own Canva doc |
| about-me | 735 | Interview the creator once and write or refresh the About Me context files |

No indexed listings fall below the threshold; all 11 appear above.

## Why This Matters for Hermes Agents

Content agents fail when they only read transcripts. A transcript loses pacing, b-roll, sound design and the visual hook that actually made a video work, so an agent that only ingests captions writes derivative scripts from a partial signal. This suite's flagship `video-breakdown` watches the video frame by frame, and the `yt.py` tool downloads frames and contact sheets so the model can literally see what happened, which is the difference between describing a viral video and explaining why it worked.

The second gain is the feedback loop. `outlier-pulse` gives a daily ranked list of competitor videos beating their channel's average, `channel-analysis` turns a channel into a report of winning topics and formats, and `breakout-detector` finds the single video where a channel took off. Research becomes a recurring feed instead of a one-off scroll.

The third is brand consistency. `about-me` interviews the creator once and writes context files, `bullseye` fixes the audience and content mix, and `script` writes in the creator's voice rather than a generic assistant register. For anyone building a content production agent for a specific creator, that personalization layer is the part that is hard to fake.

## Usage

| You say | What happens |
|---|---|
| "research this <video link>" | research adds the video to the ideas table in Canva and saves its thumbnail |
| "analyse this <video link>" | analyse builds a full Canva doc with summary, timestamped breakdown and takeaways |
| "what's working in my niche this week" | outlier-pulse returns the ranked list of competitor outliers |
| "why did this video blow up?" | video-breakdown watches it fully and explains the hook, pacing and editing |
| "write a script about X" | script drafts a script in the creator's voice following their attention patterns |
| "is this hook good?" | hook-machine grades the hook against the rubric and offers better versions |

## Verification

Read the flagship skill before installing, and confirm the local tools run. The URLs below returned HTTP 200 when checked with curl on Dec 18, 2026:

```bash
curl -sL https://raw.githubusercontent.com/mohcen56/ytb-research-skills/main/.claude/skills/video-breakdown/SKILL.md
curl -sL https://raw.githubusercontent.com/mohcen56/ytb-research-skills/main/README.md
```

Then exercise the local tools the README documents:

```bash
python tools/yt.py watch https://youtu.be/VIDEO_ID
python tools/yt.py transcript https://youtu.be/VIDEO_ID
python tools/script_check.py my_script.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| video-breakdown | Pass | Pass | Warn |
| channel-analysis | Pass | Pass | Warn |
| hook-machine | Pass | Pass | Warn |
| outlier-pulse | Pass | Pass | Warn |
| study | Pass | Pass | Warn |
| research | Pass | Pass | Warn |
| script | Pass | Pass | Pass |
| breakout-detector | Pass | Pass | Warn |
| bullseye | Pass | Pass | Pass |
| analyse | Pass | Pass | Warn |
| about-me | Pass | Pass | Warn |

Gen Agent Trust Hub and Socket pass every skill; Snyk raises a Warn on 9 of 11, with only script and bullseye clean. The Warn pattern is consistent with the suite's design: it downloads third-party videos, fetches transcripts and runs local Python that shells out to FFmpeg, so outbound network and subprocess behaviour are part of the job, not a defect. The README states other creators' videos are downloaded only to study them, and the tools write to local directories and a Canva account you connect yourself.

## Limitations

- The tools are Python scripts with real dependencies. FFmpeg and Python 3.10+ are required for `watch` and transcription, and a YouTube API key is needed for view counts, channels and comments; without the key, transcripts and `watch` still work but stats do not.
- `research` and `analyse` write to Canva by default, which needs the Canva connector (or Canva MCP server in Codex) configured first; without Canva the table falls back to `research/ideas_table.md`.
- Audio analysis needs a separate MCP server: the `video-breakdown` skill uses earshot by Leon Lin for sound checks, which is not bundled and must be installed from its own repo.
- The suite is single-creator oriented: `about-me`, `bullseye` and `script` are built around one creator's brand files, so a multi-creator agency setup means running the interview per creator.
- Snapshot data, verified 2026-12-18: 8,304 combined installs across 11 indexed listings; 175 GitHub stars; MIT; last pushed 2026-12-12. Counts drift over time.

## Related

- [YouTube Content - Full Setup Guide for Hermes Agents](/hermes/skills/catalog/youtube-content-setup)
- [YouTube Clipper - AI Chaptering and Bilingual Cuts](/hermes/skills/catalog/youtube-clipper-skill-setup)
- [Video Lens - YouTube Link Summarizer Skill Setup](/hermes/skills/catalog/kar2phi-video-lens-setup)
- [Pi Skills - Search, Media and Google Tools](/hermes/skills/catalog/pi-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the "about me interview" first. Every other skill reads the brand context files it produces, so a skipped interview means `script` and `bullseye` run without the creator's voice and audience.
- Start with `outlier-pulse` before `channel-analysis`. The daily outliers tell you which competitor videos are worth a full breakdown, so you do not waste a deep analysis on a flat performer.
- Get the YouTube API key early. It unlocks view counts, channel scans and comment search, which is the data `outlier-pulse` and `breakout-detector` need to rank outliers and find the turning point.
- Edit skills in `.claude/skills/` only, then run `python tools/sync_skills.py` so Codex and Antigravity get the same version.
- Use `script_check.py` as the done-check: it flags weak openers, AI-sounding phrases, long sentences and part timings, so "it reads like you" becomes evidence instead of opinion.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
