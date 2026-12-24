---
title: "pptx2video - PowerPoint to Video Setup"
description: "ai-nuts/pptx2video: 0.5K combined installs across 1 listing; a PPTX-to-video skill and CLI that renders narrated videos with animations and captions."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ai-nuts-pptx2video-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "powerpoint", "video", "narration"]
---

# pptx2video - Setup Guide

**Source:** [ai-nuts/pptx2video](https://www.skills.sh/ai-nuts/pptx2video) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 17 stars, MIT license, `main` branch, last pushed 2026-09-16, skill at `skills/pptx2video/SKILL.md` with a Python CLI under `src/`, 50 files.
**Category:** PowerPoint to narrated video conversion for agents
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

ai-nuts/pptx2video renders any local PowerPoint PPTX into a narrated video bundle through a cross-platform CLI, with a single agent skill wrapping the workflow. It turns editable slides into videos with animations and captions, and lets you edit the slides and render again.

The skill is a thin protocol layer over a real CLI: the project stores a custom protocol inside the PPTX's OOXML, with stable handles linking shapes to narration and spotlight cues. The renderer tracks edits and rerenders without an LLM, so the same pipeline works with a skill in an agent or directly from a terminal.

## Installation

Install the skill for Claude Code, Codex or another compatible agent:

```bash
npx skills add ai-nuts/pptx2video --skill pptx2video
```

Ask the agent to render a PPTX, or use a slash command where supported:

```text
/pptx2video /absolute/path/to/your-slides.pptx
```

The CLI works without an LLM or API key and needs Python 3.11+, Git, FFmpeg, LibreOffice and Poppler. On Ubuntu or Debian install `ffmpeg`, `libreoffice` and `poppler-utils`; on macOS use `brew install ffmpeg poppler` and `brew install --cask libreoffice`. Then install in a virtual environment:

```bash
python -m pip install "pptx2video[svg] @ git+https://github.com/ai-nuts/pptx2video.git"
python -m playwright install chromium
pptx2video doctor --svg
```

Render a deck with `pptx2video render story.pptx demo-output --qa-mode strict` and watch `demo-output/video.mp4`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pptx2video | 493 | Render a local PPTX into a narrated video bundle with animations, captions and strict QA. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Slide-to-video is a task agents are asked for constantly, but the naive path produces a wall of static images or misses the speaker notes. This skill encodes a repeatable protocol: narration comes from matching Speaker Notes and Alt Text blocks, animations come from the Animation Pane, and a strict QA pass reports on the result.

The protocol design is the interesting part for builders: stable handles in the OOXML bind speech to shapes, so an edit-and-rerender cycle works deterministically without re-running an LLM. A Hermes agent can drive the whole thing through the skill or hand off to the CLI, and the two paths share the same renderer.

The renderer is local (slides render on your machine), with Edge TTS needing internet only for new narration, which keeps the pipeline self-contained for most of the run.

## Usage

| You say | What happens |
|---|---|
| "Render these slides as a narrated video" | Loads pptx2video and runs the render with QA in strict mode. |
| "Edit the deck and re-render" | Renders the editable PPTX into a new output folder without an LLM. |
| "Add subtitles to the video" | Applies bottom-band subtitles from the narration blocks. |
| "Check my deck against the QA report" | Returns subtitle timing alignment and video QA findings. |
| "Bootstrap my deck with narration" | Generates the editable PPTX with a narration script. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ai-nuts/pptx2video/main/skills/pptx2video/SKILL.md | head -12
```

After installing, run `pptx2video doctor --svg` to confirm the system dependencies are present, then render the bundled example deck to verify the full pipeline.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pptx2video | Pass | Pass | Warn |

The single sampled skill passes Gen Agent Trust Hub and Socket, with one Snyk Warn and zero Fail verdicts. The skill drives a local Python CLI, so the surface is the CLI's own dependencies rather than any remote execution.

## Limitations

- Snapshot data, verified 2026-12-23: 493 combined installs across 1 indexed listing; 17 GitHub stars; MIT; last pushed 2026-09-16. Counts drift over time.
- Rendering needs FFmpeg, LibreOffice and Poppler, which are not installed by the skill.
- Edge TTS requires internet access for new narration; cached narration renders offline.
- Linux is the reference platform; Windows is preview and macOS has its own setup notes.

## Related

- [belt CLI - Cloud Platform Control for Agents](/hermes/skills/catalog/belt-cli-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [DingTalk Workspace CLI - Setup Guide](/hermes/skills/catalog/dingtalk-workspace-cli-setup)
- [Dogfooded Skills - Agent Skill Library Setup](/hermes/skills/catalog/fellowship-dev-dogfooded-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep matching Speaker Notes and Alt Text blocks in each slide so narration stays in sync.
- Use `--qa-mode strict` for the first render of a deck, then relax it only when you know the output.
- Re-render into a new folder each time so the editable PPTX and the video never collide.
- Install fonts used in the deck so rendered text matches what you see in PowerPoint.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
