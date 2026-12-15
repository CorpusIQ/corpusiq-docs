---
title: "AVIZ Claude Skills Library - Media and Workflow Suite Setup"
description: "aviz85/claude-skills-library: 4.4K combined installs across 36 listings; Claude Code skills for media, PDF and PPTX conversion, and YouTube publishing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aviz85-claude-skills-library-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "media generation", "youtube", "pdf"]
---

# AVIZ Claude Skills Library - Setup Guide

**Source:** [aviz85/claude-skills-library](https://www.skills.sh/aviz85/claude-skills-library) via skills.sh - 4.4K combined installs across 36 indexed listings; first seen Dec 14, 2026 (evening sweep)
**GitHub:** 53 stars, no LICENSE file (GitHub API reports None; the README carries an MIT line), `main` branch, last pushed 2026-07-08, a `skills/` directory plus a `plugins/` tree with a Claude Code marketplace
**Category:** Claude Code skills / media generation and productivity
**Quality Tier:** 🟠 Orange - Snyk and Gen Agent Trust Hub flag several sampled skills, and the repo has no LICENSE file.

`aviz85/claude-skills-library` is a personal collection of Claude Code skills that turns media-heavy tasks into one-shot commands. The suite spans PDF and PowerPoint conversion with Hebrew RTL support, YouTube upload and download, AI music and speech generation, cinematic HTML presentations, WordPress publishing, Google Calendar and Gmail automation, and knowledge capture through interviews and self-teaching.

The top indexed skill, html-to-pdf, carries 1,273 installs and does pixel-perfect HTML to PDF rendering with Hebrew and RTL support. youtube-uploader follows at 647 installs. A dedicated aviz-skills-installer skill lists and installs the rest of the library, and the repo also ships a Claude Code plugin marketplace so the skills can be pulled in as plugins.

## Installation

The README documents a clone-and-copy flow. Clone the repo, copy the skills you want into your Claude Code skills folder, configure environment variables for the skills that need them, then restart Claude Code:

```bash
git clone https://github.com/aviz85/claude-skills-library.git
cp -r claude-skills-library/skills/SKILL_NAME ~/.claude/skills/
```

Windows users copy with PowerShell rather than Command Prompt. Several skills need extra setup before first use: whatsapp wants Green API credentials, speech-generator an ElevenLabs key, nano-banana-poster a Gemini key, html-to-pdf an `npm install` in its scripts folder, and x-bookmarks-fetcher an X developer app with OAuth 2.0.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| html-to-pdf | 1,273 | Convert HTML to PDF with pixel-perfect rendering and Hebrew/RTL support. |
| youtube-uploader | 647 | Upload videos to YouTube with title, description and tags. |
| presentation-architect | 319 | Turn ideas or briefs into slide-by-slide presentation scripts as Markdown. |
| gh-pages-deploy | 314 | Deploy static HTML/CSS/JS content to GitHub Pages with the gh CLI. |
| music-generator | 170 | Generate AI music with the ElevenLabs Music API. |
| wordpress-publisher | 157 | Publish posts to WordPress. |
| html-to-pptx | 154 | Convert HTML to PowerPoint with Hebrew/RTL support. |
| cinematic-slides | 110 | Create cinematic HTML presentations with AI video backgrounds, deployed to GitHub Pages. |
| youtube-downloader | 89 | Download YouTube videos with quality presets. |
| image-generation | 83 | Generate images with Gemini or fal.ai FLUX, and videos with Grok Imagine or fal.ai LTX-2. |
| embed-subtitles | 81 | Burn subtitles onto videos with FFmpeg. |
| aviz-skills-installer | 78 | Install skills from the AVIZ Skills Library and browse what is available. |
| deep-interview | 77 | Conduct adaptive interviews to extract and organize expertise into structured files. |
| nano-banana-poster | 63 | Generate marketing posters with Google GenAI. |
| calendar | 61 | Google Calendar integration. |
| whatsapp | 55 | Send WhatsApp messages, fetch group members, and send images or voice. |
| zoom-meeting | 52 | Schedule Zoom meetings with calendar invites. |
| translate-video | 51 | Transcribe, translate and refine video subtitles with RTL-safe embedding. |
| learn | 51 | Research any topic, then retain it as a permanent skill. |

The remaining 17 indexed listings range from 15 to 50 installs (review-skill 50, then speech, transcription, contacts, creative prompts and smaller entries).

## Why This Matters for Hermes Agents

This suite collapses a lot of media plumbing into named skills. Instead of re-deriving FFmpeg subtitle flags or the ElevenLabs API shape each time, a Hermes agent can invoke one skill and get a working pipeline for PDF, PPTX, video, music, or publishing.

The Hebrew and RTL support is the differentiator: html-to-pdf and html-to-pptx advertise RTL handling that general-purpose converters often get wrong, which matters for multilingual content work. The YouTube upload and download pair, plus translate-video and embed-subtitles, forms an end-to-end video localization chain inside one repo.

For builders, the interesting pattern is the aviz-skills-installer skill plus the plugin marketplace: the author ships both raw skills and a self-installing path, which is a cheap way to distribute a personal suite across machines.

## Usage

| You say | What happens |
|---|---|
| "Convert this HTML report to PDF" | Runs html-to-pdf for a pixel-perfect PDF with RTL support where needed. |
| "Publish this post to my blog" | wordpress-publisher pushes the post to the configured WordPress site. |
| "Upload this video to YouTube" | youtube-uploader posts the video with the title, description and tags you give it. |
| "Make a deck with AI video backgrounds" | cinematic-slides renders an HTML presentation and can deploy it to GitHub Pages. |
| "Generate some background music" | music-generator calls the ElevenLabs Music API for a track. |
| "Interview me about my workflow" | deep-interview runs an adaptive Q&A pass and writes the output to structured files. |

## Verification

Probe the skills before installing. The html-to-pdf skill and the README both return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/aviz85/claude-skills-library/main/skills/html-to-pdf/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/aviz85/claude-skills-library/main/README.md | head -20
```

Skills live under `skills/<name>/` with a lowercase `skill.md` in some entries, and the plugin copies live under `plugins/<name>/skills/<name>/`. Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-14) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| html-to-pdf | Fail | Warn | Warn |
| youtube-uploader | Pass | Pass | Pass |
| presentation-architect | Pass | Pass | Pass |
| gh-pages-deploy | Pass | Pass | Pass |
| music-generator | Pass | Pass | Pass |
| wordpress-publisher | Pass | Pass | Pass |
| html-to-pptx | Pass | Pass | Pass |
| cinematic-slides | Pass | Warn | Pass |
| youtube-downloader | Pass | Pass | Warn |
| image-generation | Pass | Pass | Pass |
| embed-subtitles | Pass | Pass | Pass |
| aviz-skills-installer | Pass | Pass | Fail |
| deep-interview | Pass | Pass | Pass |
| nano-banana-poster | Pass | Pass | Pass |
| calendar | Pass | Pass | Pass |
| whatsapp | Pass | Pass | Pass |
| zoom-meeting | Pass | Warn | Pass |
| translate-video | Pass | Pass | Fail |
| learn | Pass | Pass | Warn |
| review-skill | Pass | Pass | Pass |

The sample covers 20 of 36 indexed listings. html-to-pdf is the notable flag with a Fail from Gen Agent Trust Hub, and aviz-skills-installer and translate-video each carry a Snyk Fail, so review those skills closely before production use.

## Limitations

- Snapshot data, verified 2026-12-14: 4,368 combined installs across 36 indexed listings; 53 GitHub stars; no LICENSE file (README says MIT); last pushed 2026-07-08. Counts drift over time.
- The repository has not been pushed since 2026-07-08, so the suite is stable but not under active development.
- GitHub reports no LICENSE file even though the README has an MIT license line, so treat the licensing as unclear rather than standard permissive.
- Several skills need external API keys (ElevenLabs, Gemini, Green API, X developer app) before they will run.
- The README clone URL points at `aviz/claude-skills-library` while the skills.sh and GitHub identity is `aviz85/claude-skills-library`; the aviz form returns Not Found, so use the aviz85 path.
- The README lists fewer skills than the 36 indexed listings; some indexed entries have no counterpart in the current tree.

## Related

- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Allen Eubank Claude Code - Best-Practices Skills Setup](/hermes/skills/catalog/alleneubank-claude-code-setup)
- [Superpowers - Agentic Skills Framework & Development](/hermes/skills/catalog/superpowers-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install skills individually with the installer rather than copying the whole suite; only a handful are related to any one task.
- Read the Requirements section first: whatsapp, speech-generator, nano-banana-poster and x-bookmarks-fetcher fail without their API keys.
- For RTL or Hebrew content, html-to-pdf and html-to-pptx are the reason to use this suite.
- Prefer the `plugins/` marketplace install if you run Claude Code, so updates flow through the plugin channel.
- The translate-video plus embed-subtitles pair handles the full subtitle localization chain.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
