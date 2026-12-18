---
title: "Recoup Release Management - Music Release Campaigns"
description: "recoupable/release-management: 1.6K combined installs across 1 listing; an LLM skill for managing music release campaigns via RELEASE.md documents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/recoupable-release-management-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "music release", "music marketing", "release management"]
---

# Recoup Release Management - Setup Guide

**Source:** [recoupable/release-management](https://www.skills.sh/recoupable/release-management) via skills.sh - 1.6K combined installs across 1 indexed listing; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 2 stars, no LICENSE file, `main` branch (archived), last pushed 2026-02-17, a single skill at the repo root `SKILL.md` with a `references/` directory of three guides (5 files).
**Category:** Music release management
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Recoup's release-management skill turns music release campaigns into a repeatable documentation workflow. The skill treats a RELEASE.md document as the single source of truth for each release: it creates the document for new releases, updates it as information arrives, and generates deliverables such as DSP pitches, press one-sheets and production specs from it. It also infers which artist and release you are discussing from context.

The RELEASE.md format is an 18-section template spanning project snapshot, release identifiers and metadata, narrative and positioning, artist background, audience and market data, streaming and marketing strategy, visual and creative assets, physical production, merch, touring, team contacts, budget and performance tracking. Releases are organized by artist in a Label Name / Artist Name / Releases / Release Name folder hierarchy. This is a separate repository from the publisher's recoupable/skills collection.

## Installation

The repo's README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add recoupable/release-management
```

The skill is a single `SKILL.md` at the repo root with a `references/` directory, so it also drops directly into an agent skills directory. The repository is archived, so the skill is stable but no longer actively maintained on GitHub.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| release-management | 1,609 | Managing music release campaigns from RELEASE.md documents: creates and updates release docs, generates DSP pitches, press one-sheets and production specs, and infers the artist and release from context. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Music release operations are document-heavy and error-prone: a release needs metadata, narrative, audience data, streaming strategy, visual assets and budget all kept in sync across many handoffs. The skill collapses that into one RELEASE.md per release with a fixed 18-section structure, so every step reads and writes the same file instead of scattering facts across email threads and spreadsheets.

The template plus section guide gives an agent a concrete schema to fill in, which matters because a free-form prompt leaves gaps. The deliverables reference defines the output formats an agent should produce (DSP pitch, press one-sheet, production spec), so a single document can drive several downstream artifacts.

For a builder wiring this into Hermes, the layout is minimal: one SKILL.md and three reference files. There is no runtime or API key to manage, and the folder-by-artist convention means an agent can locate the right RELEASE.md from the artist name alone.

## Usage

| You say | What happens |
|---|---|
| "Create a RELEASE.md for [Artist]'s new album '[Title]'" | Creates a new RELEASE.md from the blank template in references/. |
| "Update [Artist]'s RELEASE.md with this ISRC data" | Updates the existing release document as new information arrives. |
| "Add track metadata to [Artist]'s '[Title]' release" | Adds track-level metadata to the matching release document. |
| "Generate a DSP pitch from [Artist]'s RELEASE.md" | Produces a DSP pitch following the deliverables reference. |
| "What's missing from [Artist]'s release doc before announcement?" | Audits the RELEASE.md against the 18-section guide and lists the gaps. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/recoupable/release-management/main/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/recoupable/release-management/main/references/release-template.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| release-management | Pass | Pass | Pass |

The single sampled skill carries a Pass on all three scanners. The skill itself is documentation and templates with no scripts, so the supply-chain surface is small.

## Limitations

- Snapshot data, verified 2026-12-17: 1,609 combined installs across 1 indexed listing; 2 GitHub stars; no LICENSE file; last pushed 2026-02-17. Counts drift over time.
- The repository is archived, so no new features or fixes are expected.
- It is a separate repository from the publisher's recoupable/skills collection; do not assume the two share a layout or license.
- The README documents no install command of its own, and the skill offers a single listing with no companion skills.
- The skill is instructions and templates only; it produces documents, not a release distribution pipeline.

## Related

- [Music Production Skills - Songwriting, Lyrics and Release](/hermes/skills/catalog/claude-ai-music-skills-setup)
- [Songwriting & AI Music Generation - Hermes Skill Setup Guide](/hermes/skills/catalog/songwriting-and-ai-music-setup)
- [MiniMax Music 3 - Music Caption Rewriter Skill Setup](/hermes/skills/catalog/minimax-music3-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always locate the release by artist first; the folder hierarchy (Label / Artist / Releases / Release) is the lookup path the skill assumes.
- Keep one RELEASE.md per release and treat it as the source of truth, then generate pitches and one-sheets from it rather than maintaining separate docs.
- The 18-section template is the checklist: when a release feels incomplete, diff the live RELEASE.md against the section list.
- Copy the release-template.md into a new release folder instead of editing the template itself.
- Since the repo is archived, snapshot the reference files into your own workspace if you rely on them long term.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
