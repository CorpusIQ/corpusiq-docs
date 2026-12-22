---
title: "Brand to DESIGN.md Skill - Brand Token Extraction Setup"
description: "shaom/brand-to-design-md-skill: 0.2K combined installs across 1 listing; turn a public brand URL into a source-aware DESIGN.md."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/shaom-brand-to-design-md-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "design systems", "brand", "design tokens"]
---

# Brand to DESIGN.md Skill - Setup Guide

**Source:** [shaom/brand-to-design-md-skill](https://www.skills.sh/shaom/brand-to-design-md-skill) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 214 stars, no LICENSE file, `main` branch, last pushed 2026-08-08, a single skill at `skills/brand-to-design-md/SKILL.md` with a workflow checklist and showcase examples (19 files).
**Category:** Design systems / brand extraction
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Brand to DESIGN.md is a portable local skill that turns a public brand URL into a source-aware `DESIGN.md`. It gathers brand evidence from official pages, press kits, CSS, SVGs, images and design case studies, then translates that evidence into design tokens, component guidance, usage boundaries and an optional responsive HTML demo.

The skill lives at `skills/brand-to-design-md/SKILL.md`, and the repository intentionally excludes agent-specific metadata so the skill stays portable across Codex, Claude Code, Cursor and OpenClaw. Showcase folders for Apple, Kigen and Poolside demonstrate the output shape, including single-file HTML demos and video storyboards.

## Installation

The README installs the skill directly from GitHub via the skills CLI:

```bash
npx skills add https://github.com/shaom/brand-to-design-md-skill --skill brand-to-design-md
```

Or copy the `skills/brand-to-design-md` folder into any agent environment that supports local skills. The skills.sh listing command is `npx skills add shaom/brand-to-design-md-skill`; the README's own command uses the full GitHub URL instead.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| brand-to-design-md | 152 | Convert a public brand URL into a source-aware DESIGN.md with design tokens, component guidance and usage boundaries, plus an optional responsive HTML demo. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

This skill solves a recurring gap: agents asked to "match this brand" tend to guess colors and typography from memory. Brand to DESIGN.md forces the extraction to be source-aware, pulling evidence from the actual pages, CSS, SVGs and press kits, then emitting design tokens and component guidance with Do/Don't boundaries. The result is a durable, citable design artifact instead of an ad-hoc description.

The portability choice is also notable: the repo ships no agent-specific metadata, so the same folder works in Codex, Claude Code, Cursor and OpenClaw. For a single-skill utility, that is the right trade-off, and the showcase folders give new users a concrete example of the output before they run it on their own brand.

## Usage

| You say | What happens |
|---|---|
| "Extract this site into a DESIGN.md" | The skill gathers brand evidence and writes tokens, typography, layout and component guidance. |
| "Build a demo of this brand" | It optionally creates and verifies a responsive single-file HTML demo. |
| "What are this brand's colors?" | It extracts color tokens from the site's CSS and SVGs. |
| "What should I avoid with this logo?" | It documents logo boundaries and Do/Don't guidance from the brand evidence. |
| "Show me a worked example" | The Apple, Kigen and Poolside showcases illustrate the DESIGN.md and demo output. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/shaom/brand-to-design-md-skill/main/skills/brand-to-design-md/SKILL.md | head -12
```

After installing, invoke it with a public URL:

```text
Use brand-to-design-md to extract https://example.com into a DESIGN.md and demo HTML.
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| brand-to-design-md | Pass | Pass | Warn |

The sample covers the single indexed listing: 2 Pass and 1 Warn, with no Fails. The Warn is on Snyk; the skill passes the Gen Agent Trust Hub and Socket.

## Limitations

- Snapshot data, verified 2026-12-21: 152 combined installs across 1 indexed listing; 214 GitHub stars; no LICENSE file; last pushed 2026-08-08. Counts drift over time.
- There is no top-level LICENSE file, so treat the code as community code pending your own review despite the public README.
- The skill scrapes and inspects live brand sites, so output quality depends on what the target site exposes in CSS, SVGs and press kits.
- It is a single-skill utility, not a suite; it produces a DESIGN.md and optional demo, and nothing else.
- The optional responsive demo is a verification aid, not a production-grade implementation.

## Related

- [Designlang Skill - Extract Any Site's Design System](/hermes/skills/catalog/design-extract-skill-setup)
- [Logo Design Skill - Brand Mark Generation Framework](/hermes/skills/catalog/logo-design-skill-setup)
- [Watch Skill - Video Evidence and Verification Setup](/hermes/skills/catalog/oxbshw-watch-skill-setup)
- [Baoyu Design - Local Artifact Editors for Agents](/hermes/skills/catalog/baoyu-design-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Point it at official pages and press kits, not a screenshot, for the most source-grounded tokens.
- Use the single-file HTML demo to verify responsiveness before committing the DESIGN.md.
- Keep the extracted DESIGN.md next to the project so future agents read it instead of re-guessing the brand.
- Copy the `skills/brand-to-design-md` folder directly for agent environments that lack the skills CLI.
- Study the Apple showcase first to see the expected output shape before running your own brand.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
