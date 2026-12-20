---
title: "Teddarific Skills - SVG and Video Setup"
description: "teddarific/skills: 0.4K combined installs across 2 listings; isometric SVG illustration and daily video drop skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/teddarific-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "svg", "illustration", "video"]
---

# Teddarific Skills - Setup Guide

**Source:** [teddarific/skills](https://www.skills.sh/teddarific/skills) via skills.sh - 0.4K combined installs across 2 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 28 stars, no LICENSE file at the repo root, `main` branch, last pushed 2026-11-23, two skills at `skills/anatomy-asset/SKILL.md` and `skills/what-if/SKILL.md`, each with its own LICENSE (257 files).
**Category:** SVG illustration / video
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 3 Pass, 2 Warn, 1 Fail.

Teddarific/skills ships two agent skills for Claude Code, OpenCode, Codex, Antigravity and Grok Bot. anatomy-asset makes crafted, highly detailed isometric SVG assets for landing pages, product sites, launch posts and social cards: a hero object, spot illustrations or a feature-tile scene, drawn as real physical objects with four-tone shading and calm CSS-only motion, mostly monochrome with brand accents. what-if builds, QAs and posts a daily drop of short, code-rendered, seamlessly looping product interaction videos at 1920x1080/60fps, built on the user's real product and posted to Slack.

anatomy-asset is a fork of the Anatomy project and ships a standalone SVG plus a preview page, with optional WebGL shaders and a 3D mode. Both skills carry their own LICENSE file rather than a repo-root license.

## Installation

```bash
npx skills add Teddarific/skills --skill <name> -g
```

Each skill is a folder under `skills/`; install either name directly by replacing `<name>` with anatomy-asset or what-if.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| anatomy-asset | 341 | Crafted isometric SVG illustrations for landing pages, product sites and social cards. |
| what-if | 27 | A daily drop of short, code-rendered product interaction videos posted to Slack. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Premium-looking visuals are the gap between a working product and one that ships. anatomy-asset closes that gap for stills: it turns a request for a hero or a spot illustration into a real, layered SVG with correct painter's order, four-tone shading and calm motion, something a stock icon set cannot produce. what-if does the same for motion, generating a daily loop of the real product and posting it where a team actually sees it. For Hermes builders, both skills demonstrate the same discipline: an eval set, an openai.yaml agent manifest, and a LICENSE that travels with the skill, which makes them straightforward to audit before install.

## Usage

| You say | What happens |
|---|---|
| "Make a hero illustration for my landing page" | Uses anatomy-asset to draw an isometric SVG with brand accents. |
| "Generate spot illustrations for my feature grid" | Builds a set of matching spot illustrations with calm ambient motion. |
| "Create a daily What if video drop" | Uses what-if to render a 1080p/60fps loop of the product and post it to Slack. |
| "Add a WebGL shader to this asset" | Uses anatomy-asset's optional WebGL mode. |
| "Export this SVG for my design tool" | Produces a standalone SVG that works as an img, inline or in design tools. |

## Verification

Confirm the skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/teddarific/skills/main/skills/anatomy-asset/SKILL.md | head -12
```

Both skills ship an `agents/openai.yaml` manifest and a LICENSE under their own directory; read them before installing.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| anatomy-asset | Pass | Warn | Pass |
| what-if | Pass | Warn | Fail |

The sample covers 2 of 2 indexed listings. Both pass the Gen Agent Trust Hub and carry a Socket Warn; what-if carries a Snyk Fail. what-if drives a real browser to record the product and runs shell scripts, so review its capture and build scripts before pointing it at a product you do not control.

## Limitations

- Snapshot data, verified 2026-12-19: 368 combined installs across 2 indexed listings; 28 GitHub stars; no LICENSE file at the repo root; last pushed 2026-11-23. Counts drift over time.
- There is no repo-root LICENSE; each skill ships its own LICENSE file, so licensing is per-skill rather than repo-wide.
- anatomy-asset is a fork of the Anatomy project; check upstream before treating it as original work.
- what-if is tuned for Grok Bot with a paste-in setup prompt, so other hosts may need that prompt adapted.
- what-if carries a Snyk Fail, so review its scripts before production use.

## Related

- [Simota Agent Skills - 90-Agent Suite Setup Guide](/hermes/skills/catalog/simota-agent-skills-setup)
- [Vlad Mocanu Skills - Agent Team and PRD Workflow Setup](/hermes/skills/catalog/vtmocanu-skills-setup)
- [Token Optimizer - Token-Cost Auditing Skills Setup](/hermes/skills/catalog/alexgreensh-token-optimizer-setup)
- [Crawlora Agent Skills - Public Web Data Research](/hermes/skills/catalog/crawlora-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use anatomy-asset for on-brand, premium pictures rather than diagrams that explain how something works.
- Keep the assets monochrome with brand accents for a consistent, Linear-style look.
- what-if posts to Slack so videos play inline; check the encoded mp4 before posting.
- Read each skill's own LICENSE before redistributing, since there is no repo-root license.
- The anatomy-asset kit ships many scripts with tests; run the tests to confirm the build works before customizing.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
