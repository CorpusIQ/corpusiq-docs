---
title: "Watch Skill - Video Evidence and Verification Setup"
description: "Setup guide for oxbshw/watch-skill: 11.0K combined installs across 10 listings; searchable, timestamped video evidence and deterministic verification."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/oxbshw-watch-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "video analysis", "verification", "observability"]
---

# Watch Skill - Setup Guide

**Source:** [oxbshw/watch-skill](https://www.skills.sh/oxbshw/watch-skill) via skills.sh - 11.0K combined installs across 10 indexed listings; first seen Dec 11, 2026 (Dec 11, 2026 evening sweep)

**GitHub:** 660 stars, MIT license, `main` branch, last pushed 2026-12-09. Ten skills under `skills/<name>/SKILL.md`, a Python engine under `src/watch_skill/`, a DeepWatch workspace under `workspace/`, and 21 packages across PyPI and npm.

**Category:** Video, audio, and screen evidence with deterministic verification

**Quality Tier:** 🟡 Beta - 0 Fail cells and 3 Warn cells across 10 sampled verdicts (watch warns on Snyk; watching-videos warns on Socket and Snyk).

oxbshw/watch-skill gives an agent eyes, ears, and verifiable results. The collection turns video, audio, and screen activity into searchable, timestamped evidence (frames, transcripts, OCR text), then proves work with deterministic verification contracts evaluated by a separate process rather than a model's opinion. DeepWatch is the agent workspace built on DeepSeek Harness with Watch Skill composed in.

The 10 skills split into two loops: perception (watch, watching-videos, video-memory, asking-with-evidence, extracting-structure, configuring-vision) and verification and improvement (the-loop, recovering-from-errors, learning-from-mistakes, sharing-results). Either half works on its own; the perception index answers follow-up questions from the persistent index without re-processing, and the verification contracts return VERIFIED, FAILED, UNVERIFIED, or INCONCLUSIVE.

## Installation

```bash
pip install 'watch-skill[standard]'   # frames, retrieval and the MCP server
watch-skill doctor                    # checks and repairs what it can
watch-skill watch <video-url-or-file>
watch-skill ask <id> "what changed at 3:12?"
```

Install the skills into 25+ agents at once:

```bash
npx skills add oxbshw/watch-skill -g
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| watch | 1,405 | Watch any video (URL, stream, or local path): download, extract frames, OCR, transcribe, index, and hand the result to the agent. |
| watching-videos | 1,205 | Actually watch a shared video, screen recording, or playlist instead of guessing from the title. |
| extracting-structure | 1,073 | Pull structure from a watched video: chapters, a fileable bug report with the exact frame, or a scored hook analysis. |
| video-memory | 1,066 | Search and answer from the persistent cross-video index instead of saying you don't remember. |
| asking-with-evidence | 1,054 | Answer questions about a watched video from the index with timestamped evidence and a confidence score. |
| the-loop | 1,051 | Record, critique, fix, and re-verify a visual change with before/after proof. |
| recovering-from-errors | 1,042 | Diagnose and apply the engine's structured fix when a command fails or a dependency is missing. |
| learning-from-mistakes | 1,038 | Record a correction as a lesson so future answers on similar questions improve. |
| sharing-results | 1,032 | Render a self-contained offline HTML viewer page with frames, transcript, and cached answers plus evidence. |
| configuring-vision | 1,023 | Configure provider-neutral visual understanding without tying the engine to one model vendor. |

No indexed listings fall below the threshold.

## Why This Matters for Hermes Agents

A Hermes agent that cannot see media guesses. It reads a video title and improvises a summary, or asks the user to describe a screen recording. This collection removes that gap: watching-videos downloads, extracts frames, OCRs, transcribes, and indexes a recording once, and asking-with-evidence answers every follow-up from that index with a timestamp and a confidence score. The agent quotes evidence instead of asserting from memory.

The verification half matters even more. the-loop records a running UI, critiques the capture against plain-language pass criteria, and re-verifies after a fix, so "fixed" means the thing that was wrong is gone. Deterministic contracts (file digests, JSON values, SQL results, HTTP responses, DOM state) are evaluated by a separate process and return VERIFIED, FAILED, UNVERIFIED, or INCONCLUSIVE, never a model's opinion. That is the difference between an agent that ran a command and an agent that proved it did the right thing.

## Usage

| You say | What happens |
|---|---|
| "Watch this recording and summarize it" | watching-videos downloads, extracts frames, OCRs, transcribes, and indexes the video. |
| "What did they say about pricing?" | asking-with-evidence answers from the index with a timestamp and confidence score. |
| "Make chapters for this video" | extracting-structure returns chapters with timestamps from the index. |
| "Check that my UI fix actually worked" | the-loop records the running thing, critiques against your criteria, and re-verifies after the fix. |
| "Prove this repair from outside the agent" | the verification contract is evaluated by a separate process and returns VERIFIED, FAILED, UNVERIFIED, or INCONCLUSIVE. |
| "Why can't it watch this video?" | recovering-from-errors diagnoses and applies the structured fix before retrying. |

## Verification

Confirm the skills landed in the agent skills directory after install, and probe one SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/oxbshw/watch-skill/main/skills/watch/SKILL.md
```

Confirm the engine is healthy with `watch-skill doctor`, which reports and repairs missing dependencies.

## Security

skills.sh verdicts for sampled skills (verified Dec 11, 2026) - re-check the security pages on skills.sh before production use:

Three Warn cells across the sample (watch on Snyk; watching-videos on Socket and Snyk); the rest are all Pass.

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| watch | Pass | Pass | Warn |
| watching-videos | Pass | Warn | Warn |
| extracting-structure | Pass | Pass | Pass |
| video-memory | Pass | Pass | Pass |
| asking-with-evidence | Pass | Pass | Pass |
| the-loop | Pass | Pass | Pass |
| recovering-from-errors | Pass | Pass | Pass |
| learning-from-mistakes | Pass | Pass | Pass |
| sharing-results | Pass | Pass | Pass |
| configuring-vision | Pass | Pass | Pass |

The sample covers all 10 indexed listings.

## Limitations

- Snapshot data, verified Dec 11, 2026: 10,989 combined installs across 10 indexed listings; 660 GitHub stars; MIT; last pushed 2026-12-09. Counts drift over time.
- The engine has moving parts: frames need ffmpeg (>= 5.1), OCR and Whisper download models on first use, and browser capture needs Playwright Chromium.
- A model provider is required for the agent's chat and the critique step of the loop, though the Library and local perception work without one.
- Perception and verification are separate capabilities; a bare `pip install watch-skill` without the standard extras cannot extract a frame.
- Three of 10 sampled verdicts carry Warn cells (watch and watching-videos), so review those pages on skills.sh before production use.

## Related

- [Claude Video Watch Skill - Agent Video Input Setup](/hermes/skills/catalog/claude-video-watch-skill-setup)
- [FFmpeg Skill - Local Video Editing for Agents Setup](/hermes/skills/catalog/ffmpeg-skill-setup)
- [VideoDB Skills - Server-Side Video Workflows Setup](/hermes/skills/catalog/video-db-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with the `[standard]` extras; a bare `pip install watch-skill` stops at the first frame with `perceive.missing_dependency`.
- Run `watch-skill doctor` after install; it names the exact command for whatever is missing.
- Ask follow-ups against the index rather than re-watching; answers cite timestamps you can open.
- Corrections become lessons: correct a wrong answer and the store records it for future similar questions.
- Keep the receipt journal in the directory you work from; starting elsewhere makes the Library report empty.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
