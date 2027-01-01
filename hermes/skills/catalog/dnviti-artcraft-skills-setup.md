---
title: "ArtCraft Skills - Creative Apps Agent Skills Setup"
description: "dnviti/artcraft-skills: 1.0K combined installs across 20 listings; agent skills that teach an agent the ArtCraft creative apps and their MCP servers."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dnviti-artcraft-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "creative apps", "design tools", "mcp"]
---

# ArtCraft Skills - Setup Guide

**Source:** [dnviti/artcraft-skills](https://www.skills.sh/dnviti/artcraft-skills) via skills.sh - 1.0K combined installs across 20 indexed listings; first seen Dec 31, 2026 (evening sweep)
**GitHub:** 19 stars, MIT license, `main` branch, last pushed 2026-12-30, one skill per folder under `skills/` (each `SKILL.md` plus a `references/` directory), 74 files.
**Category:** Creative app agent skills: UI design, documents, images, video, audio, vector illustration, spreadsheets, PDF, presentations, animation, CAD and materials.
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 45 Pass, 12 Warn, 3 Fail.

dnviti/artcraft-skills is a community suite of 20 agent skills that teach an agent to drive the ArtCraft creative apps through each app's MCP server: FigCraft for UI design, WordCraft for documents, PhotoCraft for raster images, VectorCraft for illustration, FilmCraft for video, SoundCraft for audio, GridCraft for spreadsheets, PdfCraft for PDFs, DeckCraft for presentations, CadCraft and SolidCraft for 2D and 3D CAD, EffectCraft and AniCraft for motion, and MaterialCraft and TextureCraft for materials. Each skill covers which tools to call, in what order, how to verify the result and the gotchas to avoid.

The suite is unofficial community work: the ArtCraft apps are made by storytold, and SolidCraft is an independent parametric CAD app from tangency-labs. Every skill ends in the same show-and-approve phase, so the agent saves, opens the file in the desktop app and stops for the user's acceptance before any final export.

## Installation

Install every skill at once, or one skill by name:

```bash
# list the skills in this repo without installing anything
npx skills add dnviti/artcraft-skills --list

# install one skill, globally, for Claude Code
npx skills add dnviti/artcraft-skills --skill figcraft-design -a claude-code -g

# install all skills, globally, non-interactively
npx skills add dnviti/artcraft-skills --skill '*' -a claude-code -g -y
```

Run `npx skills add dnviti/artcraft-skills` without flags for the interactive picker. The repo is also a Claude Code plugin marketplace that bundles the same skills as one plugin:

```text
/plugin marketplace add dnviti/artcraft-skills
/plugin install artcraft-skills@artcraft-skills
```

Plugin skills are namespaced, for example `/artcraft-skills:figcraft-design`. For a headless per-app session, register an app CLI as an MCP server with `claude mcp add` pointing at the app binary's `mcp` subcommand and its automation read and write roots, keeping the roots as narrow as possible. The launcher's AI agents setting can instead expose one ArtCraft MCP entry for all apps.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| effectcraft-motion | 99 | Build motion graphics, animated titles, lower thirds, compositing and visual effects in EffectCraft. |
| filmcraft-video | 82 | Cut, grade and mix video in FilmCraft; export video and EDL/XML/AAF/OTIO interchange. |
| figcraft-design | 81 | Design UI screens and systems in FigCraft and turn designs into frontend code. |
| vectorcraft-illustration | 69 | Draw logos, icons and illustrations in VectorCraft; export SVG/PDF/PNG. |
| photocraft-images | 68 | Retouch and composite raster images and photos in PhotoCraft with layers and masks. |
| artcraft-router | 58 | Pick the right ArtCraft skill(s) for multi-app or ambiguous requests and load only those. |
| soundcraft-audio | 58 | Edit, mix and master audio and MIDI in SoundCraft to a loudness target. |
| cadcraft-drawings | 54 | Draft dimensioned 2D technical drawings in CadCraft; DXF/DWG; plot to PDF at scale. |
| lightcraft-photos | 53 | Cull and organise photo libraries and develop raw and JPEG files non-destructively in LightCraft. |
| designcraft-layout | 53 | Lay out magazines, books and brochures in DesignCraft; print-ready PDF/X. |
| wordcraft-documents | 51 | Write and format letters, reports, CVs and contracts in WordCraft as .docx/.pdf. |
| solidcraft-cad | 50 | Model parametric 3D parts in SolidCraft; export STEP/STL/3MF. |
| deckcraft-presentations | 44 | Build and restyle slide decks in DeckCraft (.deckcraft/.pptx/.pdf). |
| soundcraft-tts | 43 | Turn text into spoken audio with local or cloud TTS, then master it in SoundCraft. |
| gridcraft-spreadsheets | 43 | Build workbooks with formulas, tables, charts and validation in GridCraft. |
| pdfcraft-documents | 42 | Edit, redact, fill, sign, OCR and make existing PDFs accessible in PdfCraft. |

The remaining 4 indexed listings range from 8 to 11 installs.

## Why This Matters for Hermes Agents

The ArtCraft suite matters to Hermes agents because it turns a set of creative desktop apps into a single, consistent tool-calling surface. Instead of remembering per-app quirks, an agent loads one skill and gets the tool order, the verify-by-render step and the known gotchas for that app. Every skill enforces a show-and-approve gate before a final export, which protects against silent bad output on PDFs, video, CAD and print files. The routing skill keeps multi-app requests from loading the whole suite, so context stays small and the agent picks only the app a job needs. Builders who already run the ArtCraft launcher or the per-app CLIs get a headless or live-window MCP path with narrow read/write roots, a safer default than broad filesystem access. The independent SolidCraft CAD skill extends the same pattern to parametric 3D parts, useful for 3D-printable or machinable designs.

## Usage

| You say | What happens |
|---|---|
| "Design a distinctive landing page UI" | Loads figcraft-design and walks brief to divergent directions to tokens to screens to a code handoff. |
| "Turn my script into a narrated podcast" | Loads soundcraft-tts to synthesise the voice, then soundcraft-audio to master it to a loudness target. |
| "Cut my raw footage into a highlight reel" | Loads filmcraft-video to trim, grade and mix, then exports the finished video. |
| "Build a budget tracker with formulas" | Loads gridcraft-spreadsheets to plan, build and verify the workbook. |
| "Redact and sign this PDF" | Loads pdfcraft-documents, applies a safe copy and redacts before signing. |
| "Model a 3D-printable enclosure" | Loads solidcraft-cad to model a parametric part and export STEP/STL. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/dnviti/artcraft-skills/main/skills/figcraft-design/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/dnviti/artcraft-skills/main/skills/effectcraft-motion/SKILL.md | head -8
```

After installing, confirm the skill appears in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| effectcraft-motion | Pass | Pass | Warn |
| filmcraft-video | Pass | Pass | Warn |
| figcraft-design | Pass | Pass | Warn |
| vectorcraft-illustration | Pass | Pass | Warn |
| photocraft-images | Pass | Pass | Warn |
| artcraft-router | Pass | Pass | Pass |
| soundcraft-audio | Pass | Pass | Warn |
| cadcraft-drawings | Pass | Pass | Warn |
| lightcraft-photos | Pass | Pass | Warn |
| designcraft-layout | Pass | Pass | Warn |
| wordcraft-documents | Pass | Pass | Fail |
| solidcraft-cad | Pass | Pass | Warn |
| deckcraft-presentations | Pass | Pass | Pass |
| soundcraft-tts | Pass | Pass | Warn |
| gridcraft-spreadsheets | Pass | Pass | Fail |
| pdfcraft-documents | Pass | Pass | Fail |
| anicraft-animation | Pass | Pass | Pass |
| artcraft-documentation | Pass | Pass | Pass |
| texturecraft-painting | Pass | Pass | Pass |
| materialcraft-materials | Pass | Pass | Warn |

The sample covers all 20 indexed listings with 45 Pass, 12 Warn and 3 Fail across the three scanners. The three Snyk Fail cells land in wordcraft-documents, gridcraft-spreadsheets and pdfcraft-documents, while every Gen Agent Trust Hub and Socket verdict reads Pass. Re-check those three skills on skills.sh before relying on them.

## Limitations

- Snapshot data, verified 2026-12-31: 985 combined installs across 20 indexed listings; 19 GitHub stars; MIT; last pushed 2026-12-30. Counts drift over time.
- The suite is unofficial community work and not affiliated with the ArtCraft apps' owner; app names and logos belong to their owners.
- Three skills carry a Snyk Fail verdict (wordcraft-documents, gridcraft-spreadsheets, pdfcraft-documents); review them before production use.
- The skills need the matching ArtCraft desktop app plus an MCP connection (launcher gateway or per-app CLI); the CLI paths are tested on Linux (Fedora) and binary paths differ on other systems.
- Installing all 20 skills at once makes a long skill list; the router skill exists to keep only the needed ones loaded.

## Related

- [ArtCraft Skills - AI Agent Skills for Creative Apps Setup](/hermes/skills/catalog/mroxso-artcraft-skills-setup)
- [diego3g Craft - Agent Design Skills Setup](/hermes/skills/catalog/diego3g-craft-setup)
- [AI Design Skills - Landing Pages and Figma](/hermes/skills/catalog/elayadesign-ai-design-skills-setup)
- [Design Project Skills - Design Systems and A11y Setup](/hermes/skills/catalog/thedesignproject-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>` and let artcraft-router pick for multi-app jobs.
- Approve the in-app preview before any final export; the show-and-approve phase is deliberate.
- Keep the MCP read/write roots as narrow as possible, and never broaden them just to get an example working.
- Ask for the deliverable, not the skill name; each skill's description routes to the right app.
- Run `npx skills check` and `npx skills update` to stay current with the `main` branch.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
