---
title: "Cinematic Script Writer - AI Video Scripting Setup"
description: "praveenspeaks/cinematic-script-writer: 0.9K combined installs across 1 listing; cinematic scripts with character, voice and environment consistency."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/praveenspeaks-cinematic-script-writer-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "video", "scriptwriting", "cinematography"]
---

# Cinematic Script Writer - Setup Guide

**Source:** [praveenspeaks/cinematic-script-writer](https://www.skills.sh/praveenspeaks/cinematic-script-writer) via skills.sh - 0.9K combined installs across 1 indexed listing; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 1 star, MIT license, `master` branch, last pushed 2026-02-10, skill at `skills/cinematic-script-writer/SKILL.md` plus a root `SKILL.md` with 45 files.
**Category:** AI video scripting and cinematography skills
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

Cinematic Script Writer is a single-skill repo for professional cinematic script generation in AI video creation. It combines a 175+ technique cinematography database with character, voice and environment consistency, anachronism detection for historical settings, Google Drive integration and YouTube metadata output.

The skill ships as both a global npm CLI (`cinematic-script`) and a SKILL.md definition the README targets at OpenClaw and ClawHub. The SKILL.md carries no frontmatter description, so the capabilities are documented in the README and the TypeScript sources under `skills/cinematic-script-writer/`.

## Installation

The README installs a global npm CLI, not a skills.sh line:

```bash
npm install -g cinematic-script-writer
```

Then create a story context and browse the technique database:

```bash
cinematic-script create-context --name "My Story" --genre comedy --era "Modern"
cinematic-script list-angles
cinematic-script suggest-lighting --scene-type interior-day --mood comedy
```

Requirements are Node.js 18+, TypeScript 5.0+ and an OpenClaw agent with memory permissions. See `SKILL.md` for the full CLI reference.

The README carries no bare `npx skills add` line; the skills.sh listing command is:

```bash
npx skills add praveenspeaks/cinematic-script-writer
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cinematic-script-writer | 908 | Cinematic script generation with 175+ camera techniques, character and environment consistency, anachronism detection, Google Drive storage and YouTube metadata. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Generated video scripts fail most often on consistency: a character whose look drifts between shots, or a historical scene with a modern object in frame. Cinematic Script Writer attacks that problem directly with reference sheets for character, voice and environment consistency, plus anachronism detection that validates no modern elements slip into a historical setting.

The cinematography database is the other half: over 175 camera angles, movements, shots, lighting and composition entries that the CLI can list and suggest, so an agent writing a scene can reach for a concrete technique instead of vague direction.

For a builder, the value is narrower than a full pipeline: this skill produces the script and the shot language, not the video. It is best treated as a writing layer to pair with a rendering tool, and the dormant repo and single Fail verdict mean it is community code to review before production use.

## Usage

| You say | What happens |
|---|---|
| "Create a story context for a comedy set in the modern era" | Runs create-context to set genre and era for the script. |
| "List the camera angles available" | Runs list-angles to browse the 175+ cinematography techniques. |
| "Suggest lighting for an interior day scene" | Runs suggest-lighting with scene type and mood to return lighting options. |
| "Keep this character consistent across all shots" | Builds a character reference sheet so appearance stays the same between shots. |
| "Check my historical script for anachronisms" | Validates no modern elements appear in a historical setting. |
| "Save the script to Google Drive" | Writes content to organized Google Drive folders via the storage system. |

## Verification

Confirm the skill file exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/praveenspeaks/cinematic-script-writer/master/skills/cinematic-script-writer/SKILL.md | head -12
```

The repo also carries a root `SKILL.md` (the ClawHub auto-detected definition) and `SETUP-GUIDE.md` with the full setup and testing guide.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cinematic-script-writer | Fail | Pass | Pass |

The single indexed listing carries a Fail on the Gen Agent Trust Hub and Pass on Socket and Snyk. The skill ships a TypeScript CLI and a `skills/` implementation directory, so review the source before production use.

## Limitations

- Snapshot data, verified 2026-12-18: 908 combined installs across 1 indexed listing; 1 GitHub star; MIT license; last pushed 2026-02-10. Counts drift over time.
- The repo is framed for OpenClaw and ClawHub, not Claude Code or Hermes; the README installs a global npm CLI and documents a ClawHub import flow.
- The skill's SKILL.md has no frontmatter description, so capabilities are documented only in the README and the TypeScript sources.
- The branch is `master`, not `main`; keep that in any raw URL you use.
- The Gen Agent Trust Hub verdict is Fail for the single listing; review the TypeScript before relying on it.
- The repo is effectively dormant (last pushed 2026-02-10) and carries one star; treat it as a community code sample pending your own review.

## Related

- [MoneyPrinterTurbo - AI Short Video Generator Setup](/hermes/skills/catalog/harry0703-moneyprinterturbo-setup)
- [Erduo Skills - News, Translation and Diagram Agents Setup](/hermes/skills/catalog/rookie-ricardo-erduo-skills-setup)
- [AiHaoJi Skills - AI Video Notes and Transcription Setup](/hermes/skills/catalog/aihaoji-agent-aihaoji-skills-setup)
- [Seedance 2.0 Skills - AI Video Prompt Suite Setup](/hermes/skills/catalog/emily2040-seedance-2-0-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the CLI with `npm install -g cinematic-script-writer`, then run `cinematic-script create-context` to set up a story.
- Browse the technique database with `cinematic-script list-angles` before scripting a scene.
- Use `cinematic-script suggest-lighting --scene-type interior-day --mood comedy` for lighting suggestions.
- Review the TypeScript sources under `skills/cinematic-script-writer/` before trusting the Google Drive integration.
- The repo targets OpenClaw and ClawHub; if you want a SKILL.md-capable agent, read the root `SKILL.md` first.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
