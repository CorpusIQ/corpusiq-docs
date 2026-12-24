---
title: "Take One - One-Line Video Studio Skill Setup"
description: "talsiach/take-one: 0.7K combined installs across 1 listing; a Claude Code skill that makes launch videos, ads and music videos from one line."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/talsiach-take-one-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "video", "launch videos", "music videos", "motion graphics"]
---

# Take One - Setup Guide

**Source:** [talsiach/take-one](https://www.skills.sh/talsiach/take-one) via skills.sh - 0.7K combined installs across 1 indexed listing; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 579 stars, MIT license, `main` branch, last pushed 2026-12-12, a single skill at the repo root (SKILL.md) with `references/` craft notes and `scripts/` tooling, 182 files.
**Category:** Video production (launch films, ads, music videos from a single prompt)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

talsiach/take-one is a Claude Code skill that behaves like a whole creative studio: type one line and it walks a job through idea, script, visuals, voice, music, edit and review, then hands you the finished film plus a review room where your notes become the next take.

The build is organized as twelve named jobs (strategist, writer, art director, storyboard artist, editor, reviewer and the rest), but they run as one session, not twelve agents. The reviewer is always fresh eyes: it scores the finished cut, and under the bar the film gets one fix pass before it reaches you with the score and what is still open.

## Installation

Install with the skills CLI, then run the doctor script to check your machine:

```bash
npx skills add talsiach/take-one -g -a claude-code
bash ~/.claude/skills/take-one/scripts/doctor.sh
```

The second line reports what is missing and what each piece is for. A plain `git clone https://github.com/talsiach/take-one ~/.claude/skills/take-one` also works. You need Claude Code, Node 18 or later, Google Chrome and ffmpeg. It is built and used on macOS and has been run end to end on Windows 11 with Git Bash.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| take-one | 712 | Turn one line into a finished launch video, ad or music video: idea, script, visuals, voice, music, edit and review. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Video generation tends to fall apart in the handoff between steps: the script does not match the visuals, the audio does not fit the cut, and nothing is reviewed. Take One packages the whole pipeline as one skill so a single session carries the work through every stage, with a quality gate and a fresh-eyes reviewer that can send the cut back.

The job table is a useful mental model even for builders who do not use the skill: twelve named roles describe what a complete video build actually requires, and the reviewer is deliberately separated from the builder so a pass cannot be self-awarded. That separation is the part most agent-built video pipelines skip.

The code-only path is free and runs entirely on your machine, with paid services (Higgsfield for pictures and moving shots, ElevenLabs for voices) offered but never required. It asks before any spend, which makes it a reasonable default for a Hermes agent that should not silently burn credits.

## Usage

| You say | What happens |
|---|---|
| "/take-one a 30 second launch video for my product" | Studies the brand, pitches the idea and build options, then runs the full pipeline to a finished film. |
| "Make a launch video for my app from its site" | Reads the site for the look and real lines, then builds the film from the brand. |
| "Turn this song into a music video" | Offers two or three illustrated looks that fit the song and builds to one. |
| "Give me notes on the cut" | Opens the local review room so you can pin notes on frames; each round becomes the next take. |
| "Do it all in code, no paid services" | Builds the best film the free way allows and tells you what the paid way would have added. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/talsiach/take-one/main/SKILL.md | head -20
```

After installing, run `bash ~/.claude/skills/take-one/scripts/doctor.sh` and confirm it reports your machine's missing pieces before the first build.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| take-one | Pass | Warn | Warn |

The single sampled skill passes Gen Agent Trust Hub; the flags are Socket and Snyk, with 2 Warn and 0 Fail. The README states everything is made on your own machine with no tracking or analytics, and it goes online only to read the sites you point it at, load fonts, or use a paid service you approved.

## Limitations

- Snapshot data, verified 2026-12-23: 712 combined installs across 1 indexed listing; 579 GitHub stars; MIT; last pushed 2026-12-12. Counts drift over time.
- It is slow and strongest for product and brand films; a 30 second film in one session is roughly 0.4 to 0.7 million tokens and one to two hours.
- Without moving shots, films built on pictures of people top out around 7 out of 10 with its own reviewers, and the skill reports that score as-is.
- Full builds are tested on macOS and Windows with Git Bash; a non-Mac machine was noted as not yet tried at the time of writing.
- Paid picture, voice and music services are optional and asked-for, but they add external accounts and cost; the code-only path is free.

## Related

- [Product Launch Motion - Launch Video Skill Setup](/hermes/skills/catalog/abubakrchan-product-launch-motion-setup)
- [ClaudeKit Skills - Full Stack Agent Toolkit](/hermes/skills/catalog/claudekit-skills-setup)
- [Tushare Finance Skill - China Market Data for Agents](/hermes/skills/catalog/tushare-finance-skill-setup)
- [Video Agent Skills - Video Production for Agents](/hermes/skills/catalog/video-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Give it the product site, a reference, and where the film will post in the same first message; that sets the look, shape and length.
- Pick something real and small for the first run and let it run end to end before staging a bigger job.
- Keep your taste in a TASTE.md or a voice guide and point the skill at it; your notes move a film more than extra review rounds.
- Approve a spend cap at the pitch so the skill knows where to stop without asking again.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
