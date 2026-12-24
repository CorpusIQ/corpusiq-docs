---
title: "Toosean Skills - Media and Utility Skill Suite Setup"
description: "toosean/skills: 0.2K combined installs across 6 listings; image generation, Openverse and Freesound search, Markdown to Word, and M5Stack USB capture."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/toosean-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "image generation", "media search", "document conversion"]
---

# Toosean Skills - Setup Guide

**Source:** [toosean/skills](https://www.skills.sh/toosean/skills) via skills.sh - 0.2K combined installs across 6 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-11-14, one SKILL.md per folder at the repo root with scripts/ and references/, 27 files.
**Category:** Personal media and utility skills (image generation, Openverse and Freesound search, Markdown to Word conversion, M5Stack USB capture)
**Quality Tier:** 🟠 Orange. 6 of 6 sampled skills, 3 scanners each: 14 Pass, 2 Warn, 2 Fail.

toosean/skills is a personal collection of six utility skills covering image generation, media search and document conversion. Several skill descriptions are written in Chinese, and the README carries a convention that any new or modified skill must ask the user whether to set disable-model-invocation before writing its metadata.

The six skills are: openverse (Openverse media search), markdown-to-word (Markdown to DOCX without Pandoc), freesound (Freesound audio search), tu-zi-nano and apimart-image-generation (two image generation APIs), and m5stack-usb-screenshot (framebuffer capture over USB).

## Installation

Install the whole set from the skills.sh listing (the README carries no install commands):

```bash
npx skills add toosean/skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| openverse | 176 | Search Openverse for openly licensed images and audio with OAuth credentials and attribution details. |
| markdown-to-word | 7 | Convert Markdown into a Word document with a pure Python converter, without Pandoc. |
| freesound | 7 | Search Freesound by keyword for sound effects and music, filtered by license type. |
| tu-zi-nano | 6 | Generate images from a prompt through the Tu-Zi image API, with optional local reference images. |
| apimart-image-generation | 6 | Generate images through the APIMart async API, with polling, download and task status checks. |
| m5stack-usb-screenshot | 3 | Capture a framebuffer screenshot from an M5Stack or ESP32 device over USB and save it as PNG. |

No indexed listings fall below the cutoff; all 6 appear above.

## Why This Matters for Hermes Agents

These six skills are a compact set of reusable integrations an agent would otherwise have to wire up from scratch: media search with licensing metadata, two image generation APIs, a dependency-free Markdown to Word converter and a device screenshot tool.

The collection also demonstrates a useful metadata convention: asking the user whether a skill should set disable-model-invocation so side-effectful or costly skills only load when explicitly named. That is a discipline worth borrowing for any skill that writes files, sends messages or calls paid APIs.

## Usage

| You say | What happens |
|---|---|
| "Find an openly licensed image of a lighthouse" | openverse searches Openverse and returns source links and attribution. |
| "Convert this Markdown to a Word document" | markdown-to-word produces a DOCX with the Markdown structure preserved. |
| "Find a gunshot sound effect" | freesound searches Freesound and filters by license type. |
| "Generate an image from this prompt" | tu-zi-nano calls the Tu-Zi API and returns the image URL. |
| "Screenshot the M5Stack screen over USB" | m5stack-usb-screenshot captures the framebuffer and writes a PNG. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/toosean/skills/main/openverse/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/toosean/skills/main/markdown-to-word/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| openverse | Pass | Pass | Warn |
| markdown-to-word | Pass | Pass | Pass |
| freesound | Pass | Pass | Fail |
| tu-zi-nano | Fail | Pass | Pass |
| apimart-image-generation | Pass | Pass | Pass |
| m5stack-usb-screenshot | Pass | Pass | Warn |

All 6 indexed listings were sampled. Two Fail verdicts stand out (freesound on Snyk and tu-zi-nano on Gen Agent Trust Hub) plus two Warns (openverse and m5stack-usb-screenshot on Snyk), for 14 Pass, 2 Warn and 2 Fail overall.

## Limitations

- Snapshot data, verified 2026-12-24: 205 combined installs across 6 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-11-14. Counts drift over time.
- The repo has no LICENSE file and no license note in the README, so reuse terms are unspecified.
- The image generation skills call third-party APIs (Tu-Zi and APIMart) and some descriptions are in Chinese.
- The two Fail verdicts (freesound, tu-zi-nano) are worth reviewing on the skills.sh security pages before production use.

## Related

- [Agent Sprite Forge - 2D Game Art Generation Setup](/hermes/skills/catalog/agent-sprite-forge-setup)
- [Atlas Cloud Skills - Image, Video and LLM Generation](/hermes/skills/catalog/atlascloudai-atlas-cloud-skills-setup)
- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup)
- [Canghe Skills - AI Content Generation Suite Setup](/hermes/skills/catalog/canghe-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask before adding disable-model-invocation to any new skill, per the repo's own convention.
- Use openverse when you need license details and attribution, not just image files.
- Prefer markdown-to-word when Pandoc is not available.
- Keep API keys out of the image generation scripts and logs.
- Review the Fails on freesound and tu-zi-nano before using those two in production.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
