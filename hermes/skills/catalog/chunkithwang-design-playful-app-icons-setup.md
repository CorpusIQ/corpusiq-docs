---
title: "Design Playful App Icons - App Icon Design Skill Setup"
description: "chunkithwang/design-playful-app-icons: 0.3K combined installs across 1 listing; text-only app icon design, prompts and review workflow."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/chunkithwang-design-playful-app-icons-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "app icons", "design", "image prompts", "mobile"]
---

# Design Playful App Icons - Setup Guide

**Source:** [chunkithwang/design-playful-app-icons](https://www.skills.sh/chunkithwang/design-playful-app-icons) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 651 stars, no LICENSE file, `main` branch, last pushed 2026-08-06, skill at skills/design-playful-app-icons/SKILL.md with agents/openai.yaml and references/.
**Category:** App icon design and image generation prompts
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

chunkithwang/design-playful-app-icons is a text-only agent skill for designing, generating, refining and reviewing bold, playful app icons. It bundles no reference images and depends on no particular artist or studio; instead it uses measurable composition rules, four visual routes, compact palettes, originality safeguards and small-size checks so different agents produce stable, original output.

The README is Chinese with an English version at README.en.md. The skill walks from a product metaphor (object plus action plus emotion) through three distinct concept directions to production-ready image prompts, and hands off iOS and Android delivery specs. No reference images are bundled or required.

## Installation

The recommended path is the Skills CLI:

```bash
npx skills add https://github.com/chunkithwang/design-playful-app-icons --skill design-playful-app-icons
```

For a user-level install:

```bash
npx skills add https://github.com/chunkithwang/design-playful-app-icons --skill design-playful-app-icons --global
```

To update:

```bash
npx skills update design-playful-app-icons
```

A Codex built-in installer variant exists: run the install-skill-from-github.py script with --repo chunkithwang/design-playful-app-icons --path skills/design-playful-app-icons --method git.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| design-playful-app-icons | 311 | Design playful app icons from text only: measurable composition rules, four visual routes, compact palettes, originality safeguards and small-size quality checks, with iOS and Android handoff. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

App icons are judged at a glance and at 32px, and image models drift without constraints. This skill pins the process: a product metaphor, one visual route per task, explicit composition and color rules, and a four-size review pass. That is what keeps output reproducible across agents and runs, which is the thing bare prompting does not guarantee.

For Hermes builders it also shows a clean text-only pattern. The skill produces prompts, negative constraints and construction specs rather than bundling images, so it works in any environment and keeps the repo tiny; actual generation is delegated to whatever image tool the host agent has connected.

## Usage

| You say | What happens |
|---|---|
| `Design 3 app icon directions for a focus timer.` | Compresses the product to object plus action plus emotion and returns three distinct concepts. |
| `Make an icon with no text that stays clear at 32px.` | Applies the small-size readability checks across 1024, 180, 60 and 32px. |
| `Refine this icon into a softer 3D direction, keep the metaphor.` | Switches to the soft 3D route while preserving the product metaphor. |
| `Review my app icon and give regeneration prompts.` | Scores product meaning, silhouette, originality, color, material and platform fit, then returns prompts. |
| `Add iOS and Android production delivery specs.` | Outputs the platform handoff specs for the final design. |

## Verification

Probe the SKILL.md before installing. The entrypoint under skills/design-playful-app-icons/SKILL.md returns 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/chunkithwang/design-playful-app-icons/main/skills/design-playful-app-icons/SKILL.md | head -20
```

The skill also ships references/design-recipes.md (the four visual routes), references/evaluation.md (scoring and small-size checks), references/style-profile.yaml (visual invariants) and agents/openai.yaml.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| design-playful-app-icons | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings. The design-playful-app-icons skill passes all three scanners with no Fail cell; the Yellow tier reflects the missing license rather than a scanner finding.

## Limitations

- Snapshot data, verified 2026-12-16: 311 combined installs across 1 indexed listing; 651 GitHub stars; no LICENSE file; last pushed 2026-08-06. Counts drift over time.
- No LICENSE file, so the repo is effectively all-rights-reserved despite the all-Pass scanner verdicts.
- Text-only by design: the skill emits prompts and construction specs; actual image generation depends on a connected image tool.
- The four visual routes must not be mixed in one icon; each task picks exactly one.
- The primary README is Chinese; use README.en.md for the English workflow.

## Related

- [Better Icons - Icon Search Skill Setup](/hermes/skills/catalog/better-auth-better-icons-setup)
- [Visual Skills - Cinematic Image and Video Prompts](/hermes/skills/catalog/smixs-visual-skills-setup)
- [Krea AI Skills - Image and Video Generation Setup](/hermes/skills/catalog/krea-ai-skills-setup)
- [AI Design Skills - Landing Pages and Figma](/hermes/skills/catalog/elayadesign-ai-design-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Distill the product into object plus action plus emotion before choosing a visual route.
- Pick one of the four routes per task; mixing them in one icon is the top failure mode.
- Review at 1024, 180, 60 and 32px and fix only the weakest size.
- Keep the style-profile.yaml invariants when iterating so output stays consistent across agents.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
