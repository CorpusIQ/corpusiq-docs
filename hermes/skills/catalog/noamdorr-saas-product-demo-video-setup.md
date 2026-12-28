---
title: "SaaS Product Demo Video - Remotion Skill Setup"
description: "noamdorr/saas-product-demo-video: 0.3K combined installs across 1 listing; a skill for shipping a 20-45s SaaS product demo video in Remotion."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/noamdorr-saas-product-demo-video-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "remotion", "product demo", "video"]
---

# SaaS Product Demo Video - Setup Guide

**Source:** [noamdorr/saas-product-demo-video](https://www.skills.sh/noamdorr/saas-product-demo-video) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 103 stars, MIT license, `main` branch, last pushed 2026-11-07, one skill at `skills/saas-product-demo-video/` with references/, assets/ and scripts/, 112 files.
**Category:** SaaS product demo video production in Remotion (beat-synced product films and motion graphics)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skill, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

noamdorr/saas-product-demo-video is a single skill for producing a short SaaS product film in Remotion, and for refining or reskinning one that exists. It runs end to end: asset intake, the product's real UI rebuilt from its site, a look borrowed from reference videos, beat detection from the soundtrack, scene composition, checked renders, and iteration waves with the owner.

The skill was built and used in production with Claude Code, and its methodology is LLM-agnostic. It follows the open Agent Skills format, so Codex, Cursor, Gemini CLI and other agents that read SKILL.md can load it too.

## Installation

Install with one command, or as a Claude Code plugin:

```bash
npx skills add noamdorr/saas-product-demo-video
```

```bash
claude plugin marketplace add noamdorr/saas-product-demo-video
claude plugin install saas-product-demo-video@noamdorr-skills
```

Prerequisites are Node.js 18+, Python 3, librosa and Pillow for beat detection and contact sheets, and ffmpeg for cut strips and render checks. Remotion itself ships with the scaffold, so there is no manual setup.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| saas-product-demo-video | 336 | Build, refine or reskin a beat-synced SaaS product film in Remotion from the product's real screens, brand and copy. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A SaaS product demo is one of the highest-leverage assets a builder can ship, and it is also one of the most likely to come out looking like a template. This skill encodes the production discipline of a 24-wave build: an intake questionnaire, the product's real UI rebuilt from its site, beat detection from the soundtrack, scene composition, and a render-and-check loop before the owner sees anything.

Because the film is code in Remotion, a Hermes agent can change a title, a timing value or a scene and re-render deterministically instead of re-editing a timeline by hand. The one checkpoint with the owner keeps iteration focused on the look and the words.

The skill is opinionated about what owners reject on sight: the README names the template tells and the contrast, copy and sound checks that run before a render is handed over.

## Usage

| You say | What happens |
|---|---|
| "Make a 30-second product demo for my SaaS" | Loads the skill and walks the intake questions, scaffold, scene 1 and the one checkpoint before building the rest. |
| "Reskin my existing product film" | Loads the skill and applies the new brand, copy and references to the existing Remotion project. |
| "Find the beats in this track" | Runs the beat detection and returns a grid plus a reliability verdict. |
| "Check this scene before I look at it" | Renders stills and runs the self-check, contrast, copy and sound checks. |
| "Port this 16:9 film to vertical" | Loads the vertical-port reference and re-plans the film for 9:16 safe areas. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/noamdorr/saas-product-demo-video/main/skills/saas-product-demo-video/SKILL.md | head -8
```

After installing, ask your agent something like "let's make a 30-second product demo for my SaaS" and confirm it asks the intake questions in one message.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| saas-product-demo-video | Warn | Warn | Pass |

The sample covers 1 of 1 indexed listing. The skill reports Warn on Gen Agent Trust Hub and Warn on Socket, with a Pass on Snyk, so read its skills.sh security page before production use.

## Limitations

- Snapshot data, verified 2026-12-28: 336 combined installs across 1 indexed listing; 103 GitHub stars; MIT; last pushed 2026-11-07. Counts drift over time.
- Not a live-action editor and not a screencast tool; it rebuilds the product UI in Remotion from the site.
- Beat detection needs Python librosa and Pillow, and ffmpeg for contact sheets, cut strips and render checks; the skill walks you through pip install if they are missing.
- Remotion carries its own license: free for individuals and small teams, paid for larger companies.
- A sibling skill (claude-motion-saas-video) does the same job as a single HTML file; the README explains when to prefer each.

## Related

- [Remotion Motion Graphics - Video Graphics Skill Setup](/hermes/skills/catalog/fernandokaraka-remotion-motion-graphics-skill-setup)
- [Claude Remotion Skill - Motion Graphics Setup](/hermes/skills/catalog/haidrrrry-claude-remotion-skill-setup)
- [Product Film - Remotion Product Video Skill Setup](/hermes/skills/catalog/rieranthony-product-film-skill-setup)
- [Create Promo Video - Remotion Skill Setup](/hermes/skills/catalog/alentodorov-create-promo-video-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Get scene 1 right before building the rest; later scenes inherit its vocabulary and finish fast.
- Approve stills before video and the words at the single checkpoint; that is the one stop.
- Copy the Remotion scaffold instead of typing config by hand.
- Run the render-and-check scripts before showing the owner anything.
- Pick this skill for a React codebase and beat-locked cuts; pick the sibling HTML skill for a first cut in minutes.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
