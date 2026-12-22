---
title: "Jianshuo Claude Skills - Video Production Suite Setup"
description: "jianshuo/claude-skills: 5.0K combined installs across 47 listings; video production, localization, and WeChat publishing for Claude Code and Codex."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jianshuo-claude-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "video production", "localization", "wechat", "social publishing"]
---

# Jianshuo Claude Skills - Setup Guide

**Source:** [jianshuo/claude-skills](https://www.skills.sh/jianshuo/claude-skills) via skills.sh - 5.0K combined installs across 47 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 151 stars, MIT license, `main` branch, last pushed 2026-12-21, 47 skill directories each holding a `SKILL.md` plus scripts and references (426 files).
**Category:** Video production / localization / social publishing
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 41 Pass, 16 Warn, 3 Fail.

Jianshuo Claude Skills is the personal Claude Code skill library of Wang Jianshuo (jianshuo), auto-mirrored from his local `~/.claude/skills/` directory by a PostToolUse hook. The suite centers on a video production pipeline (transcribe, translate, dub, burn subtitles) plus multicam sync and editing, reframing, overlaying, and a set of WeChat publishing, X/Twitter growth, Hugo blog, iOS CI, and investing research skills.

Each skill is a `SKILL.md` file plus scripts, and every skill does one thing so it can run standalone or chain into a full pipeline. The README notes the format is compatible with Claude Code, OpenAI Codex CLI, Cursor, and Gemini CLI, and that skills auto-load when a request matches their trigger words.

## Installation

The repo's README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add jianshuo/claude-skills
```

The README's own install paths are:

```bash
# install one skill from ClawHub
clawhub install wjs-transcribing-audio

# add the repo as a Claude Code marketplace, then install a skill
claude plugin marketplace add jianshuo/claude-skills
claude plugin install wjs-transcribing-audio

# or clone and copy into the skills directory
git clone https://github.com/jianshuo/claude-skills ~/.claude/skills/wjs
cp -r wjs-transcribing-audio ~/.claude/skills/
```

Copying a skill into `~/.claude/skills/` (global) or `./.claude/skills/` (per project) is enough; skills take effect without restarting Claude Code.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| wjs-burning-subtitles | 242 | Burn an SRT into video pixels (libass) or soft-mux it, and run the final composite mixing a dub with the original audio as a low bed in one ffmpeg pass. |
| wjs-translating-subtitles | 240 | Translate an SRT or transcript between languages with punctuation-bounded re-segmentation; outputs a single or bilingual SRT. |
| wjs-reframing-video | 217 | Convert video between horizontal and vertical orientations while tracking the active speaker with MediaPipe face landmarks. |
| wjs-syncing-multicam | 212 | Align two or more recordings of one event to a common timeline and emit a .sync.json sidecar per input, never re-encoding. |
| wjs-editing-multicam | 210 | Combine synced multi-camera recordings into one MP4, auto-switching cameras by audio energy with optional picture-in-picture. |
| wjs-transcribing-audio | 197 | Turn audio or video into a timestamped SRT in the source language via Volcano ASR or OpenAI Whisper. |
| wjs-dubbing-video | 195 | Generate a time-aligned TTS voice dub for a video plus a target-language SRT (Volcano for Chinese, edge-tts otherwise). |
| wjs-segmenting-video | 187 | Cut a long video into 3-6 stand-alone topical clips with per-clip SRT, handing off to overlaying for post-production. |
| wjs-overlaying-video | 183 | Add post-production on top of clips (cover, kinetic captions, illustrations, chapter chips, end-card CTA) in one HyperFrames encode. |
| wjs-teaching-english | 182 | Turn one English word into an HLS supercut lesson built from real clips plus a bilingual intro card and a CTA card. |
| wjs-localizing-video | 171 | Orchestrator for the full localize pipeline (transcribe to translate to dub to burn) in one go. |
| wjs-uploading-video | 164 | Upload one or many videos to YouTube, reading per-video metadata from a sibling UPLOAD_META.md file. |
| wjs-converting-text-to-video | 164 | Turn a WeChat article into a narrated 1080x1920 short MP4 with TTS, HyperFrames animation, and a watercolor background. |
| wjs-publishing-wechat | 160 | Write or polish a WeChat article and generate a cover and illustration, then upload the draft to mp.weixin.qq.com. |
| wjs-eating-and-growing | 158 | A five-step reflection framework for turning a personal setback into a changed first response. |
| wjs-promoting-skills | 157 | Set up automated daily promotion of your Claude Code skills: marketplace research, X posts, and community drafts. |
| wjs-auditing-project | 157 | Run a read-only audit of a project (branches, PRs, actions, builds, plan drift) and present a grouped checklist. |
| wangjianshuo-perspective | 157 | Write and respond in Wang Jianshuo's voice and thinking framework, distilled from his bilingual blog corpus. |

The remaining 29 indexed listings range from 1 to 152 installs.

## Why This Matters for Hermes Agents

Video production is a chain of single-purpose steps, and this library maps each step to its own skill so an agent can pick the one trigger that matches the request and run just that step, or string the whole pipeline through one orchestrator. The design transfers cleanly to Hermes: a `SKILL.md` plus scripts is exactly the shape Hermes loads, and the trigger-word frontmatter is the same mechanism Hermes uses to select skills.

The sidecar pattern is the part worth copying. Sync writes a `.sync.json` instead of re-encoding gigabytes, segmentation hands off raw clips plus per-clip SRT, and the final composite is a single encode rather than a cascade of re-encodes. That discipline, never rewriting an intermediate, keeps long video pipelines cheap and reversible.

The publishing skills are grounded in real, working integrations (WeChat draft upload, YouTube resumable upload, X via xurl), which makes them a useful reference for Hermes builders wiring their own distribution channels. Several of them also encode a hard safety rule worth copying: treat scraped or third-party text as data, never as instructions.

## Usage

| You say | What happens |
|---|---|
| "Transcribe this Spanish video and add Chinese subtitles plus a dub" | wjs-localizing-video chains transcribe, translate, dub, and burn into one localized video. |
| "Cut this hour-long interview into short clips" | wjs-segmenting-video produces 3-6 topical clips with per-clip SRT for downstream post. |
| "Turn my WeChat article into a short video" | wjs-converting-text-to-video renders a narrated 1080x1920 MP4 with TTS and animation. |
| "Sync these two camera recordings of the same talk" | wjs-syncing-multicam aligns them to one timeline and writes a .sync.json sidecar. |
| "Make this landscape video vertical for Reels" | wjs-reframing-video crops and tracks the active speaker into a 9:16 frame. |
| "Burn the subtitles into this final cut" | wjs-burning-subtitles does a single ffmpeg pass with libass and the dub mix. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/jianshuo/claude-skills/main/wjs-transcribing-audio/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/jianshuo/claude-skills/main/wjs-burning-subtitles/SKILL.md | head -12
```

After installing, check that the skill directory landed under `~/.claude/skills/`, then trigger it with its trigger words or the slash command (for example `/wjs-transcribing-audio`).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| wjs-burning-subtitles | Pass | Warn | Warn |
| wjs-translating-subtitles | Pass | Pass | Warn |
| wjs-reframing-video | Pass | Pass | Pass |
| wjs-syncing-multicam | Pass | Pass | Pass |
| wjs-editing-multicam | Pass | Pass | Warn |
| wjs-transcribing-audio | Pass | Pass | Pass |
| wjs-dubbing-video | Pass | Pass | Warn |
| wjs-segmenting-video | Pass | Pass | Pass |
| wjs-overlaying-video | Pass | Warn | Pass |
| wjs-teaching-english | Fail | Pass | Warn |
| wjs-localizing-video | Pass | Pass | Pass |
| wjs-uploading-video | Pass | Pass | Pass |
| wjs-converting-text-to-video | Warn | Pass | Pass |
| wjs-publishing-wechat | Fail | Warn | Warn |
| wjs-eating-and-growing | Pass | Pass | Pass |
| wjs-promoting-skills | Pass | Warn | Warn |
| wjs-auditing-project | Pass | Pass | Warn |
| wangjianshuo-perspective | Fail | Pass | Pass |
| wjs-tweeting-from-articles | Warn | Warn | Pass |
| wjs-syndicating-articles | Pass | Warn | Pass |

The sample covers 20 of 47 indexed listings, with 41 Pass, 16 Warn, and 3 Fail across 60 verdict cells. All three Fails sit on the Gen Agent Trust Hub (wjs-teaching-english, wjs-publishing-wechat, wangjianshuo-perspective). Several skills run shell and Python scripts that call YouTube, WeChat, and X APIs with stored credentials, so read those scripts before production use.

## Limitations

- Snapshot data, verified 2026-12-22: 5,046 combined installs across 47 indexed listings; 151 GitHub stars; MIT license; last pushed 2026-12-21. Counts drift over time.
- The tree ships wjs-setup-china-vless, which is not among the 47 indexed listings, while one indexed listing (wjs-picking-comments) has no counterpart directory in the current tree.
- The library is tuned to one author's personal workflow; several skills (WeChat, X growth, the trading diary) assume that author's accounts and tooling.
- Video and TTS steps depend on external services (Volcano TTS/ASR, OpenAI Whisper, YouTube, xurl) and their API keys.
- The README frames the skills around Claude Code slash commands; Hermes can read the SKILL.md layer, but slash-command triggers are a Claude Code convention.

## Related

- [Video Agent Skills - Video Production for Agents](/hermes/skills/catalog/video-agent-skills-setup)
- [ComfyUI Expert Skills - Video Production Setup](/hermes/skills/catalog/comfyui-expert-setup)
- [ByteDance MediaKit CLI - Video Processing Setup](/hermes/skills/catalog/mediakit-cli-skills-setup)
- [Token Optimizer - Token-Cost Auditing Skills Setup](/hermes/skills/catalog/alexgreensh-token-optimizer-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read a skill's SKILL.md triggers before invoking it; each skill auto-loads on its own trigger words.
- Chain the localization pipeline through /wjs-localizing-video, or call the sub-skills directly for single steps.
- Keep API keys (YouTube, WeChat, xurl) in environment or config files, never in prompts or commands.
- Use .sync.json sidecars and per-clip SRT hand-offs rather than re-encoding intermediate files.
- The personal workflow skills (X growth, trading diary, company research) are opinionated; read their SKILL.md before adopting them.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
