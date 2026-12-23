---
title: "Agent Skills - Production Multimodal Capabilities Setup"
description: "answerzhao/agent-skills: 2.8K combined installs across 14 listings; production agent skills for web, speech, vision, documents and media generation."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/answerzhao-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "web", "speech", "vision", "documents", "media"]
---

# Agent Skills - Setup Guide

**Source:** [answerzhao/agent-skills](https://www.skills.sh/answerzhao/agent-skills) via skills.sh - 2.8K combined installs across 14 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 26 stars, no LICENSE file, `main` branch, last pushed 2026-01-15, `glm-skills/<name>/SKILL.md` layout plus `glm-skills/document-skills/` and `openai-skills/` dirs with 289 files.
**Category:** Multimodal production agent skills (web, speech, vision, media, documents)
**Quality Tier:** 🟠 Orange. 14 of 14 sampled skills, 3 scanners each: 30 Pass, 8 Warn, 1 Fail.

answerzhao/agent-skills collects agent skill examples and related resources for study and integration. The repo bundles a `glm-skills/` set built on the z-ai-web-dev-sdk covering web, speech, vision, media and document work, alongside `openai-skills/` references for spreadsheets, documents and PDFs.

The top listing is web-reader (1,731 installs), far ahead of VLM (348) and ASR (212), with document skills (xlsx, pdf, docx, pptx) sitting at the lower end. The README is an overview pointing to the official Anthropic, OpenAI and Vercel skill repos rather than an install guide.

## Installation

The README carries no `npx skills add` command; as a skills.sh listing the equivalent is:

```bash
npx skills add answerzhao/agent-skills
```

Most skills are SDK-backed implementations meant to be copied into a project and wired to the z-ai-web-dev-sdk, which the video and image skills state must run in backend code only.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| web-reader | 1,731 | Extract web page content, article text and publication metadata with the z-ai-web-dev-sdk. |
| VLM | 348 | Vision language model chat: analyze images and combine image understanding with conversation. |
| ASR | 212 | Speech-to-text transcription of audio files using the z-ai-web-dev-sdk. |
| TTS | 114 | Text-to-speech conversion with multiple voices, speed control and audio formats. |
| web-search | 103 | Web search returning structured results with URLs, snippets and metadata. |
| frontend-design | 49 | Transform UI requirements into production frontend code with design tokens and accessibility. |
| image-generation | 47 | Generate images from text with multiple sizes and a CLI for quick generation. |
| LLM | 41 | LLM chat completions with multi-turn conversation, system prompts and context management. |
| xlsx | 29 | Create, edit and analyze spreadsheets with formulas, formatting and visualization. |
| pdf | 29 | Extract text and tables, create PDFs, merge and split, and handle forms. |
| canvas-design | 27 | Create posters and visual art in PNG and PDF with original design, never copying artists. |
| Video Generation | 26 | Generate videos from text or images with asynchronous task polling via the z-ai-web-dev-sdk. |
| docx | 26 | Create, edit and analyze Word documents with tracked changes and comments. |
| pptx | 24 | Create, edit and analyze presentations with layouts and speaker notes. |

No indexed listings fall below the threshold; all 14 appear above.

## Why This Matters for Hermes Agents

These skills are a ready reference for the multimodal capabilities agents need most: reading pages, transcribing audio, describing images and generating documents. Each SKILL.md is a working example wired to one SDK, so a builder can copy the pattern into a project instead of starting from the SDK's raw docs.

The document skills are the most practical to lift wholesale. The xlsx, pdf, docx and pptx skills mirror the structure of the official Anthropic and OpenAI document skills, including the OOXML schema packs, so they integrate with existing document pipelines.

Treat the set as examples first and production code second. The README points back to the official repos, and the media skills carry explicit backend-only constraints that matter for a Hermes agent that might otherwise call them from the wrong context.

## Usage

| You say | What happens |
|---|---|
| "Extract the text of this article" | Uses web-reader to pull page content, title and publication time via the SDK. |
| "Transcribe this audio file" | Runs ASR to convert speech to text from base64 audio input. |
| "Describe what's in this image" | Uses VLM for vision chat over image URLs or base64 images. |
| "Generate a poster for the event" | Uses canvas-design to produce an original PNG or PDF poster. |
| "Search the web for this" | Runs web-search and returns structured results with URLs and snippets. |
| "Turn this doc into a spreadsheet" | Reads the docx or pdf, then builds an xlsx with formulas and formatting. |
| "Generate a short video from this prompt" | Runs Video Generation with asynchronous task polling for the result URL. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/answerzhao/agent-skills/main/glm-skills/web-reader/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/answerzhao/agent-skills/main/glm-skills/video-generation/SKILL.md | head -12
```

The Video Generation listing lives in `glm-skills/video-generation/SKILL.md`; the index capitalizes its name and treats it as a separate listing.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| web-reader | Pass | Pass | Warn |
| VLM | Pass | Warn | Warn |
| ASR | Pass | Pass | Pass |
| TTS | Pass | Pass | Pass |
| web-search | Pass | Pass | Warn |
| frontend-design | Pass | Pass | Pass |
| image-generation | Fail | Warn | Pass |
| LLM | Pass | Pass | Pass |
| xlsx | Pass | Warn | Pass |
| pdf | Pass | Pass | Pass |
| canvas-design | Pass | Pass | Pass |
| Video Generation | not parsed | not parsed | not parsed |
| docx | Pass | Pass | Warn |
| pptx | Pass | Pass | Warn |

The sample covers all 14 indexed listings with 30 Pass, 8 Warn and 1 Fail. The single Fail is image-generation on the Gen Agent Trust Hub, and the Video Generation listing returned not parsed on all three scanners. Warns sit on Socket and Snyk across the network-facing and document skills.

## Limitations

- Snapshot data, verified 2026-12-22: 2,806 combined installs across 14 indexed listings; 26 GitHub stars; no LICENSE file; last pushed 2026-01-15. Counts drift over time.
- GitHub reports no license and the tree carries no root LICENSE file, though several skills ship their own LICENSE.txt or LICENSE files.
- The glm-skills rely on the z-ai-web-dev-sdk, which must run in backend code only; the video-generation skill states this explicitly.
- One sampled skill carries a Gen Agent Trust Hub Fail (image-generation), and the Video Generation listing returned not parsed on all three scanners.
- The repo is a collection of examples rather than a maintained suite; the README points to the upstream Anthropic, OpenAI and Vercel skill repos for the canonical versions.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Superpowers Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/whytryharder-superpowers-setup)
- [AgentKit Samples - Volcengine AgentKit Suite Setup](/hermes/skills/catalog/agentkit-samples-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Treat these as study and integration examples; the README itself points to the official Anthropic, OpenAI and Vercel repos.
- Keep z-ai-web-dev-sdk calls in backend code; the video and image skills fail if invoked client-side.
- Use the canvas-design skill only for original work; it refuses to copy existing artists.
- Check each skill's own LICENSE.txt, since the repo has no root license.
- For documents, prefer the bundled docx, pdf, pptx and xlsx skills over hand-rolled OOXML.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
