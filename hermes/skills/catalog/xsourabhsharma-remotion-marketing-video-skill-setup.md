---
title: "Remotion Video Skill - Motion Graphics and Captions Setup"
description: "xsourabhsharma/remotion-marketing-video-skill: 0.2K combined installs across 2 listings; a Remotion skill for motion graphics, cuts and captions."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/xsourabhsharma-remotion-marketing-video-skill-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "remotion", "motion graphics", "video editing"]
---

# Remotion Video Skill - Setup Guide

**Source:** [xsourabhsharma/remotion-marketing-video-skill](https://www.skills.sh/xsourabhsharma/remotion-marketing-video-skill) via skills.sh - 0.2K combined installs across 2 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 12 stars, MIT license, `master` branch, last pushed 2026-12-21, a single root `SKILL.md` with `examples/`, `references/`, `scripts/` and `tests/`, 123 files.
**Category:** Remotion motion graphics and video editing for coding agents
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

xsourabhsharma/remotion-marketing-video-skill is a Remotion skill for coding agents. It makes motion graphics, recuts interviews without losing a sentence and keeps captions in sync after a speed change. The repository ships 19 short films with source, plus guides, examples and Node scripts an agent can run to produce a title, retime captions or review a finished clip.

The README documents install, a two-word title example (Open to Late), a caption-retiming workflow for existing cuts, and a check-your-video flow. The films live on a separate `gh-pages` branch, so the `master` branch holds only the skill, guides and scripts.

## Installation

```bash
npx skills add xsourabhsharma/remotion-marketing-video-skill
```

Use the name `remotion-marketing-video` in your prompt. Add `-a codex` or `-a claude-code` to choose an agent, then run `npx skills list` to find the installed folder. For a small local checkout with just the skill, clone only `master`:

```bash
git clone --depth 1 --single-branch --branch master https://github.com/xsourabhsharma/remotion-marketing-video-skill.git remotion-marketing-video
```

For a manual install, put the folder under the agent's skills directory as `remotion-marketing-video/` and keep SKILL.md, the guides, examples and scripts together.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| remotion-marketing-video | 156 | Make motion graphics, recut interviews and keep captions in sync in Remotion. |
| remotion-product-demo-video | 1 | No counterpart in this repository; indexed on skills.sh only. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Video edits that sound simple are easy to get subtly wrong: a speed change breaks a subtitle, a recut drops a sentence, a transition lands on the wrong frame. This skill packages those tasks as concrete, runnable steps with Node scripts, so a Hermes agent produces a reviewed result instead of a vague plan.

The example-and-guide structure is the strongest part for builders. Each of the 19 films has source and a guide behind the shot, and the references cover product demos, explainers, field edits, audio and the FFmpeg export pipeline. An agent can study a technique, then apply it to a fresh brief.

The tradeoff is tooling: rendering needs Node 22.18+, a matching local Remotion project, and FFmpeg/FFprobe, so some capabilities are heavier than a pure prompt-based skill.

## Usage

| You say | What happens |
|---|---|
| "Make a title where OPEN turns into LATE" | Loads the skill and runs word-turn.mjs for a two-word animated title. |
| "Recut this interview to 45 seconds" | Loads the skill and keeps the key sentence while dropping filler. |
| "Fix the subtitles after my speed change" | Runs retime-captions.mjs and re-syncs the captions to the new cut. |
| "Check my finished video before I post" | Runs review-video.mjs and audit-export.mjs to catch defects. |
| "Plan a product demo around this action" | Loads the product_showcase guide and drafts the shot plan. |

## Verification

Confirm the skill file exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/xsourabhsharma/remotion-marketing-video-skill/master/SKILL.md | head -8
```

After installing, confirm the skill appears in the agent's skills directory and read its SKILL.md frontmatter for trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| remotion-marketing-video | Pass | Pass | Warn |
| remotion-product-demo-video | Pass | Pass | Pass |

The sample covers all 2 indexed listings, with 5 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn cell lands on remotion-marketing-video (Snyk). The repository keeps user media, dependencies, local paths and credentials out of the tree.

## Limitations

- Snapshot data, verified 2027-01-01: 157 combined installs across 2 indexed listings; 12 GitHub stars; MIT; last pushed 2026-12-21. Counts drift over time.
- The default branch is `master`, not `main`; keep `master` in every raw URL and clone command.
- remotion-product-demo-video carries 1 install and a security verdict but has no matching skill file in this repository.
- Rendering needs Node 22.18+, a matching local Remotion project, and FFmpeg/FFprobe; the skill itself is only instructions and scripts.
- The finished films and music live outside the package, so the examples reference media you must supply.

## Related

- [Video Shotcraft - Cinematic Product Video Skill Setup](/hermes/skills/catalog/video-shotcraft-setup)
- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)
- [Remotion Motion Graphics - Video Graphics Skill Setup](/hermes/skills/catalog/fernandokaraka-remotion-motion-graphics-skill-setup)
- [IART Motion Skills - Motion Graphics and Video Setup](/hermes/skills/catalog/iart-ai-motion-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Clone only `master` for a small checkout; the 19 films live on the `gh-pages` branch.
- Study a film's guide before adapting the technique to your own brief; each guide lists its inputs.
- Run `node scripts/validate-skill.mjs` and `node --test` to check a contribution.
- Use fresh output names for review-video.mjs so you do not overwrite your source clip.
- Treat remotion-product-demo-video as unreviewable here; only remotion-marketing-video has an on-disk SKILL.md.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
