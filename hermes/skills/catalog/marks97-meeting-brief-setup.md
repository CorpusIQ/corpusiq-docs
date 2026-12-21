---
title: "Meeting Brief Skill - Call Transcription Setup"
description: "marks97/meeting-brief: 0.9K combined installs across 1 listing; transcribe calls, archive them, and brief you back as a spoken audio link."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/marks97-meeting-brief-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "transcription", "meetings", "audio", "claude code"]
---

# Meeting Brief Skill - Setup Guide

**Source:** [marks97/meeting-brief](https://www.skills.sh/marks97/meeting-brief) via skills.sh - 0.9K combined installs across 1 indexed listing; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 0 stars, MIT license, `master` branch, last pushed 2026-10-01, skill at `meeting-brief/SKILL.md` (43 files).
**Category:** Meeting capture / transcription
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

Meeting Brief is a single Claude Code skill from Marc Amoros that transcribes meeting or call recordings, archives them under the project's `arch/` folder, and briefs you back as a spoken audio link instead of a wall of text. It handles ElevenLabs Scribe v2 diarised transcription, ElevenLabs TTS at arbitrary playback speed, per-project AWS credential resolution, and presigned private S3 links.

The skill also owns the Meeting Capture browser extension, which auto-records Meet, Zoom web and Teams web calls into a private S3 inbox, plus an ingest flow that pulls those recordings in. The audio-reply mode works on its own, so every answer can come back as a presigned audio link.

## Installation

Via skills.sh:

```bash
npx skills add marks97/meeting-brief
```

Or manually, by copying the `meeting-brief/` folder into your `.claude/skills/` directory.

Claude invokes the skill automatically when a request matches its triggers; you can also ask for it by name.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| meeting-brief | 899 | Transcribe meeting or call recordings, archive them under arch/, and reply as a spoken audio link. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Most meeting-tooling skills stop at a transcript; Meeting Brief carries the whole loop through to a shareable artifact. The agent transcribes, archives under a project convention, and answers as audio at a chosen speed, which is the difference between a tool and a briefing assistant.

The trigger design is the interesting part for builders: the skill catches phrases like "read my meeting", "what did we decide" and "just talk to me", and any mention of a call starts by checking the recording inbox. That intent-first routing, rather than keyword matching, is what makes it fire reliably.

The archive convention (`arch/`) is a small but real contribution: a stable, project-local place for recordings and briefs that future sessions can find.

## Usage

| You say | What happens |
|---|---|
| "Brief me on this recording" | Transcribes the audio with diarisation and returns a spoken summary link. |
| "I just had a call" | Checks the meeting inbox for new recordings and pulls them in. |
| "Send that as audio" | Switches to audio-reply mode and returns a presigned S3 link. |
| "What did we decide on the call?" | Reads the archived brief and answers from it. |
| "Process my meetings" | Runs the ingest flow over pending recordings. |
| "Set up meeting recording" | Walks the Meeting Capture extension and AWS credential setup. |

## Verification

Confirm the skill file exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/marks97/meeting-brief/master/meeting-brief/SKILL.md | head -12
```

Note the default branch is `master`, not `main`. After install, point the skill at an audio file and confirm a brief lands under `arch/`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| meeting-brief | Pass | Pass | Warn |

The sample covers 1 of 1 indexed listings. The skill passes the Gen Agent Trust Hub and Socket, with a Snyk Warn. It handles AWS credentials and pushes recordings to a private S3 inbox, so review the ingest scripts and AWS environment resolution before use.

## Limitations

- Snapshot data, verified 2026-12-20: 899 combined installs across 1 indexed listing; 0 GitHub stars; MIT license; last pushed 2026-10-01. Counts drift over time.
- The skill depends on ElevenLabs (Scribe v2 and TTS) and AWS (S3 plus per-project credentials); both need configuration before transcription works end to end.
- The Meeting Capture extension records Meet, Zoom web and Teams web; native desktop app calls are not covered.
- Audio clips are deleted once you have replied, so the brief, not the raw recording, is the durable artifact unless you archive elsewhere.
- The default branch is `master`; future editors should not "fix" it to `main`.

## Related

- [UX Pilot Frontend Design Skill - Design UI Before Code](/hermes/skills/catalog/uxpilot-frontend-design-setup)
- [Atlas Cloud Skills - Image, Video and LLM Generation](/hermes/skills/catalog/atlascloudai-atlas-cloud-skills-setup)
- [Jackin Dev Skills - Spec-Driven Workflow Orchestration](/hermes/skills/catalog/jackin-dev-setup)
- [Design Project Skills - Design Systems and A11y Setup](/hermes/skills/catalog/thedesignproject-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the audio-reply mode ("send it as audio", "just talk to me") for quick briefs you can listen to while doing something else.
- Keep recordings under `arch/` so later sessions can find both the recording and the brief.
- Confirm AWS credentials resolve per project before relying on the inbox flow.
- Ask for a specific playback speed when you want a faster listen.
- Treat "any mention of a call" as the trigger to check the inbox first, matching the skill's own routing rule.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
