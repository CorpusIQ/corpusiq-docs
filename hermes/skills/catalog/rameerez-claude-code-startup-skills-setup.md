---
title: "Claude Code Startup Skills - Build and Run SaaS Setup"
description: "rameerez/claude-code-startup-skills: 0.5K combined installs across 5 listings; startup skills for video, image compression, and X posting."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rameerez-claude-code-startup-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "startup", "claude code", "video", "x"]
---

# Claude Code Startup Skills - Setup Guide

**Source:** [rameerez/claude-code-startup-skills](https://www.skills.sh/rameerez/claude-code-startup-skills) via skills.sh - 0.5K combined installs across 5 indexed listings; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 31 stars, MIT license, `main` branch, last pushed 2026-02-23, a `.claude-plugin` manifest plus one skill per folder under `skills/<skill>/SKILL.md`, 9 files.
**Category:** Startup operations (video transcription, image compression, video download, X posting, customer empathy)
**Quality Tier:** 🟡 Yellow. 5 of 5 sampled skills, 3 scanners each: 14 Pass, 1 Warn, 0 Fail.

claude-code-startup-skills is a small Claude Code plugin by rameerez with five skills for running a startup, covering the media tasks that eat a founder's time: transcribing video, compressing images, downloading videos from social platforms, posting to X, and doing customer-empathy thinking.

The suite is intentionally narrow. Four of the five skills wrap one well-known tool each (AWS Transcribe, cwebp, yt-dlp, and X posting), so an agent gets a tested command path instead of improvising flags.

## Installation

The skills.sh listing command is:

```bash
npx skills add rameerez/claude-code-startup-skills
```

The README installs the suite as a Claude Code plugin instead:

```bash
/plugin marketplace add rameerez/claude-code-startup-skills
/plugin install startup@rameerez-claude-code-startup-skills
```

After that the skills are available under the `/startup:` prefix.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| transcribe-video | 133 | Generate subtitles (SRT/VTT) and transcripts from video or audio with AWS Transcribe. |
| compress-images | 116 | Compress images to WebP with cwebp for faster page loads and smaller files. |
| customer-empathy | 114 | Deep-dive into customer empathy and user journey thinking. |
| download-video | 102 | Download videos from X, YouTube, TikTok and Instagram with yt-dlp. |
| x-post | 77 | Post to X (Twitter) from the command line with text, images and video. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Startup operators hand an agent the same five jobs over and over: make this video searchable, shrink these images, grab this clip, post this update. This suite turns each into a named skill with a known tool behind it, so a Hermes agent stops guessing flags and runs a tested path.

The media skills compose into a real pipeline: download-video pulls a clip, transcribe-video turns it into SRT/VTT captions and text, and x-post ships the result with the captions or the video. compress-images slots in for anyone whose marketing pages load slowly because the images were never converted to WebP.

The install is a Claude Code plugin, so the whole suite arrives as one marketplace add, and the security posture is clean: all five skills were sampled, with 14 Pass and a single Warn across the three scanners.

## Usage

| You say | What happens |
|---|---|
| "Compress these images for the web" | Loads compress-images and converts JPG/PNG to WebP with cwebp. |
| "Transcribe this video" | Loads transcribe-video and returns SRT/VTT subtitles and a text transcript via AWS Transcribe. |
| "Download that TikTok for reference" | Loads download-video and pulls the clip with yt-dlp. |
| "Post this update to X" | Loads x-post and posts text, images or video from the command line. |
| "Think through our customer's journey" | Loads customer-empathy for a user-journey deep dive. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/rameerez/claude-code-startup-skills/main/skills/compress-images/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/rameerez/claude-code-startup-skills/main/skills/transcribe-video/SKILL.md | head -8
```

After installing, confirm the skills are present under the `/startup:` prefix and read each SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| transcribe-video | Pass | Pass | Pass |
| compress-images | Pass | Pass | Pass |
| customer-empathy | Pass | Pass | Pass |
| download-video | Pass | Pass | Pass |
| x-post | Warn | Pass | Pass |

All 5 indexed listings were sampled, with 14 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn lands in x-post (Gen Agent Trust Hub). Everything else is clean across Gen Agent Trust Hub, Socket and Snyk.

## Limitations

- Snapshot data, verified 2026-12-25: 542 combined installs across 5 indexed listings; 31 GitHub stars; MIT; last pushed 2026-02-23. Counts drift over time.
- transcribe-video needs AWS Transcribe access, so it carries AWS credentials and billing beyond the skill itself.
- x-post writes to a live X account; the single Warn in the sample is on that skill.
- The suite is a Claude Code plugin, so the `/startup:` prefix is Claude Code-specific; other agents install via the skills CLI.
- download-video depends on yt-dlp, which may need updating as platform formats change.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Video Editor Skills - DaVinci Resolve Edit Suite Setup](/hermes/skills/catalog/appariciojunior-video-editor-skills-setup)
- [Claude Code Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/claude-code-video-toolkit-setup)
- [ClaudeKit Skills - Full Stack Agent Toolkit](/hermes/skills/catalog/claudekit-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Chain download-video into transcribe-video to turn a social clip into captions in one pass.
- Run compress-images before shipping pages; WebP conversion is the cheapest page-speed win in the suite.
- Keep yt-dlp current, since download-video depends on it matching platform formats.
- Approve X posts before sending, since x-post writes to a live account.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
