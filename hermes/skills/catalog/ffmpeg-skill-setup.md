---
title: "FFmpeg Skill - Local Video Editing for Agents Setup"
description: "kajisho5/ffmpeg-skill: 4.3K combined installs across 18 indexed listings, local FFmpeg video editing tools for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ffmpeg-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "ffmpeg", "video editing", "mcp"]
---

# FFmpeg Skill - Setup Guide

**Source:** [kajisho5/ffmpeg-skill](https://www.skills.sh/kajisho5/ffmpeg-skill) via skills.sh - 4.3K combined installs across 18 indexed listings

**GitHub:** [kajisho5/ffmpeg-skill](https://github.com/kajisho5/ffmpeg-skill), 13,560 stars, MIT license, branch main, last pushed 2026-12-02, not archived. 41 FFmpeg tools with a machine-readable contract and an MCP server, for Claude Code, Cursor and Codex.

**Category:** Video editing - local FFmpeg tools for coding agents

**Quality Tier:** 🟡 Yellow - 10 of 18 skills sampled: 25 Pass, 5 Warn, 0 Fail verdicts across the three scanners.

kajisho5/ffmpeg-skill is a local video editor for coding agents: 41 FFmpeg tools behind a machine-readable contract, with an MCP server, for Claude Code, Cursor, Codex and any agent that reads SKILL.md. It covers cut, join, reframe, speed, captions, overlays, silence removal, sync, loudness, HDR to SDR and platform exports. Everything runs on the local machine against the local FFmpeg build, with no cloud and no API keys, so it works offline on footage you would rather not upload.

Each tool follows one workflow: probe the input first, edit losslessly where possible, then check and verify the written file. The contract (contract --json) states for every tool what it takes, what it writes, which FFmpeg components it needs and how the result is verified, and the MCP server derives its tool list from that same contract so the CLI and MCP surfaces cannot drift. 12 tools are marked stable and the other 29 beta.

## Installation

```bash
npx ffmpeg-skill setup
```

The one-command install from the README: it installs the skill for every agent it finds on the machine, installs FFmpeg when ffmpeg does not run, and ends with doctor. It needs Node 16+ and Python 3.10+, and installs neither.

Per-agent variants:

```bash
npx ffmpeg-skill              # Claude Code
npx ffmpeg-skill --cursor     # Cursor
npx ffmpeg-skill --codex      # Codex
npx ffmpeg-skill --all        # all three
```

The tools need FFmpeg 6.1+ and Python 3.10+ (standard library only). On macOS use `brew install ffmpeg-full` (the plain ffmpeg formula lacks the subtitles, drawtext and zscale filters); on Ubuntu/Debian `sudo apt install ffmpeg`; on Windows `winget install Gyan.FFmpeg`.

## What It Provides

skills.sh publishes per-skill install counts for all 18 indexed listings. The 13 most-installed listings are shown below; the remaining 5 are summarized under the table.

| Skill | Installs |
|---|---|
| ffmpeg-skill | 3,501 |
| running-github-actions-efficiently | 60 |
| ci-pipeline-synthesizer | 60 |
| building-python-mcp-servers | 60 |
| writing-defect-reports | 59 |
| verifying-external-behavior | 59 |
| shipping-build-artifacts | 59 |
| shipping-across-surfaces | 59 |
| reproducing-ci-locally | 59 |
| guarding-destructive-operations | 59 |
| concurrent-branches | 59 |
| managing-python-releases | 59 |
| keeping-git-repos-clean | 59 |

The remaining 5 indexed listings range from 8 to 40 installs.

## Why This Matters for Hermes Agents

ffmpeg-skill is a reference for how to hand an agent a real editing toolchain instead of raw FFmpeg knowledge. An agent that knows FFmpeg still guesses: it assumes a frame rate, picks a codec the container cannot hold, re-encodes a file that only needed a stream copy, and reports done without opening the result. This skill removes the guessing with a probe-first workflow and typed tools that build the FFmpeg command and filter graph themselves, so nothing runs through a shell. The contract is machine-readable, which lets a Hermes agent read exactly what each tool takes and writes before calling it, and the MCP surface is derived from the same contract so the two cannot drift. Because every job ends in a verification step that probes and inspects the written file, the agent can report what it actually produced rather than assume success.

## Usage

| You say | What happens |
|---|---|
| "Take interview.mp4, keep 0:45-1:20 and 5:00-5:25, and make it a 60-second Reel" | cut.py --segments, fit.py --aspect 9:16 --fit crop, export.py --preset reels, check.py --platform reels |
| "Remove the dead air from this podcast recording" | silence.py --threshold -35 removes the gaps with a margin around speech |
| "Make this clip -14 LUFS for YouTube" | loudness.py -I -14 --tp -1 normalises and re-measures the written file |
| "Deliver this talk as a TikTok with captions" | render.py --template tiktok fills the shipped template and runs check.py --platform tiktok |
| "Burn animated karaoke captions onto this clip" | caption.py --animate pop --karaoke times the captions to the speech |
| "Check if this export passes the Reels spec" | check.py --platform reels grades the file against the platform limits |

## Verification

After install, confirm the skills registered:

```bash
npx skills list
```

Review the SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/kajisho5/ffmpeg-skill/main/skills/ffmpeg-skill/SKILL.md
```

Confirm FFmpeg and every component the tools need are present:

```bash
npx ffmpeg-skill doctor
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ffmpeg-skill | Pass | Pass | Warn |
| running-github-actions-efficiently | Pass | Pass | Warn |
| ci-pipeline-synthesizer | Pass | Pass | Pass |
| building-python-mcp-servers | Pass | Pass | Pass |
| writing-defect-reports | Pass | Pass | Warn |
| verifying-external-behavior | Pass | Pass | Warn |
| shipping-build-artifacts | Pass | Pass | Pass |
| shipping-across-surfaces | Pass | Pass | Pass |
| reproducing-ci-locally | Pass | Pass | Warn |
| guarding-destructive-operations | Pass | Pass | Pass |

Across the 10 sampled skills there are 25 Pass, 5 Warn, and 0 Fail cells. Five skills pass all three checks; five carry a single Snyk Warn each (ffmpeg-skill, running-github-actions-efficiently, writing-defect-reports, verifying-external-behavior, reproducing-ci-locally). The other 8 listings have no published verdicts.

## Limitations

- Snapshot data, verified 2026-12-02: 4,295 combined installs across 18 indexed listings; 13,560 GitHub stars; MIT license; last pushed 2026-12-02. Counts drift over time.
- The flagship ffmpeg-skill carries 3,501 of the 4,295 combined installs; the sibling listings sit at 60 or below, so the long tail is thin.
- Only 10 of the 18 listings have published security verdicts; the other 8 are un-sampled, and five of the sampled ten carry a single Snyk Warn.
- The MIT license covers the skill's own code, but it runs your local FFmpeg build as a separate executable; a build with GPL components such as libx264 or libvidstab carries GPL terms of its own.
- The skill needs FFmpeg 6.1+ and Python 3.10+ on the machine; the installer does not install either (Node 16+ is needed only for the npx route).

## Related

- [Agent Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/digitalsamba-agent-video-toolkit-setup)
- [ScreenCI - Tutorial Videos From One Prompt Setup](/hermes/skills/catalog/screenci-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `npx ffmpeg-skill setup` for the one-command install; it detects every agent on the machine, installs FFmpeg when missing, and ends with doctor.
- Check `doctor --json` for the per-tool `usable` field, not just the overall `ok`; one missing filter turns `ok` false even though most tools still run.
- Use `--dry-run` on any tool to print the exact FFmpeg commands before anything is written.
- Set `FFMPEG_SKILL_ROOTS` in the MCP server env so every tool refuses an input or output outside your media directories.
- Read `references/gotchas.md` only when a job needs the long-form detail; the two-tier SKILL.md keeps the everyday workflow short.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
