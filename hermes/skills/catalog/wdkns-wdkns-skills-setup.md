---
title: "wdkns Skills - Video Lecture to LaTeX PDF Setup"
description: "wdkns/wdkns-skills: 1.1K combined installs across 4 listings; LaTeX course-note and PDF skills for video lectures and tensor diagrams."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/wdkns-wdkns-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "latex", "pdf", "subtitle", "video transcription"]
---

# wdkns Skills - Setup Guide

**Source:** [wdkns/wdkns-skills](https://www.skills.sh/wdkns/wdkns-skills) via skills.sh - 1.1K combined installs across 4 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 875 stars, GPL-3.0 license, `main` branch, last pushed 2026-10-22, one skill per folder under `skills/<name>/SKILL.md`, 37 files.
**Category:** Video lecture to LaTeX PDF generation, subtitle refinement and tensor diagram visualization
**Quality Tier:** 🟡 Yellow. 4 of 4 sampled skills, 3 scanners each: 10 Pass, 2 Warn, 0 Fail.

wdkns/wdkns-skills turns video lectures into structured, figure-rich Chinese LaTeX course notes and a final PDF. Two of the skills (youtube-render-pdf and bilibili-render-pdf) do the same job for different platforms, sharing the same writing rules, figure strategy and LaTeX template while differing in how they pull source material.

The other two listings are narrower: subtitle-refine cleans ASR-generated Chinese SRT subtitles for release and validates them with a bundled script, and tensor-formula-viz renders shape-aware diagrams for tensor, matrix and vector formulas. The repository's README is written in Chinese, while the skill descriptions are English.

## Installation

The README installs the video skills by copying their folders into the Codex skills directory:

```bash
mkdir -p ~/.codex/skills
cp -R skills/youtube-render-pdf ~/.codex/skills/
cp -R skills/bilibili-render-pdf ~/.codex/skills/
```

The README carries no `npx skills add` line. The skills.sh listing command is `npx skills add wdkns/wdkns-skills`.

The video skills need `yt-dlp`, `ffmpeg`, `xelatex` (TeX Live with CTeX) and `magick` (ImageMagick); the Bilibili version also needs `whisper` (openai-whisper) for speech-to-text when a video has no CC subtitles.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bilibili-render-pdf | 394 | Generate a figure-rich Chinese LaTeX course note and PDF from a Bilibili lecture, with subtitle fallback. |
| youtube-render-pdf | 348 | Generate a figure-rich Chinese LaTeX course note and PDF from a YouTube lecture. |
| subtitle-refine | 338 | Refine ASR-generated Chinese SRT subtitles for release and validate them with a bundled script. |
| tensor-formula-viz | 66 | Create shape-aware visualizations for tensor, matrix and vector formulas or tensor code. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Lecture-to-PDF is a deceptively hard task: a good note is not a transcript but a structured document with sections, formulas, code and figures chosen for teaching value. These skills encode that judgment, including extracting key frames at the highest usable resolution and preferring the original video cover as the title page.

The Bilibili variant documents platform-specific failure modes that generic tools miss: videos without CC subtitles fall back to Whisper speech-to-text, 1080p and above need login cookies, and multi-part videos need the user to scope which parts to process.

The agent-model caveat matters for builders: the README warns that the coding agent must be able to read images to choose key frames, so a text-only model will not produce well-aligned figures. That is a real constraint to plan around when wiring the skill into an agent pipeline.

## Usage

| You say | What happens |
|---|---|
| "Make course notes from this YouTube lecture" | Loads youtube-render-pdf and produces a structured .tex note plus a compiled PDF. |
| "Turn this Bilibili video into notes" | Loads bilibili-render-pdf and handles subtitle fallback, login cookies and multi-part video. |
| "Clean up these ASR subtitles for release" | Loads subtitle-refine and outputs a validated clean SRT. |
| "Draw the shape flow of this tensor formula" | Loads tensor-formula-viz and renders a shape-aligned diagram. |
| "Extract key frames from the video for the notes" | The video skill pulls frames at the highest usable resolution and inserts them as figures. |
| "Split this into multiple sub-agents" | The README documents a multi-sub-agent workflow for outline, writer, figure and consistency agents. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/wdkns/wdkns-skills/main/skills/bilibili-render-pdf/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/wdkns/wdkns-skills/main/skills/youtube-render-pdf/SKILL.md | head -8
```

After installing, check the skill is present in your agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bilibili-render-pdf | Pass | Pass | Warn |
| youtube-render-pdf | Pass | Pass | Warn |
| subtitle-refine | Pass | Pass | Pass |
| tensor-formula-viz | Pass | Pass | Pass |

The sample covers all 4 indexed listings, with 10 Pass, 2 Warn and 0 Fail across the three scanners. The two Warn cells are Snyk on bilibili-render-pdf and youtube-render-pdf.

## Limitations

- Snapshot data, verified 2027-01-01: 1,146 combined installs across 4 indexed listings; 875 GitHub stars; GPL-3.0; last pushed 2026-10-22. Counts drift over time.
- The README and the subtitle-refine skill description are written in Chinese; non-Chinese readers should rely on the English skill descriptions for the other listings.
- The video skills have a heavy local toolchain (yt-dlp, ffmpeg, xelatex with CTeX, ImageMagick) and the Bilibili variant adds Whisper.
- The README notes the coding agent must be able to read images to pick key frames; a text-only model will produce weaker figures.
- The repository is GPL-3.0, so downstream use and redistribution carry copyleft terms.

## Related

- [faster-whisper - Audio Transcription Skill Setup](/hermes/skills/catalog/faster-whisper-setup)
- [YouTube Skills - Transcript API Suite for Agents](/hermes/skills/catalog/youtube-skills-setup)
- [Video Skills - Download, Transcribe and Narrate Setup](/hermes/skills/catalog/feiskyer-video-skills-setup)
- [AiHaoJi Skills - AI Video Notes and Transcription Setup](/hermes/skills/catalog/aihaoji-agent-aihaoji-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the YouTube skill for videos with CC subtitles and the Bilibili skill when subtitles are likely missing.
- Run a reviewer sub-agent over the raw subtitle file after the first pass to catch missed recall, as the README suggests.
- Copy the whole skill folder, not just SKILL.md, so the references and templates are available.
- Budget for the local dependencies before your first render; the toolchain is larger than the skill files suggest.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
