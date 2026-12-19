---
title: "Design Taste Skill - Anti-Slop Frontend Design"
description: "h3nryprod01/design-taste: 1.0K combined installs; merged anti-slop frontend design taste for typography, color, motion and component states."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/h3nryprod01-design-taste-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "design taste", "anti-slop", "frontend", "motion"]
---

# Design Taste Skill - Setup Guide

**Source:** [h3nryprod01/design-taste](https://www.skills.sh/h3nryprod01/design-taste) via skills.sh - 1.0K combined installs across 1 indexed listing; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 122 stars, MIT license, `main` branch, last pushed 2026-11-09, a root `SKILL.md` plus six `reference/*.md` files, a `preflight.mjs` scanner and HTML templates (33 files).
**Category:** Frontend design taste / anti-slop
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Design Taste is one installable skill that gives Claude (or Cowork) elite frontend design taste, so it builds interfaces that feel premium rather than generic. It strengthens typography, color, spacing, motion, component states and accessibility, and adds a built-in critique pass so the agent does not stop at the first draft.

The skill is a merged, deduplicated synthesis of three community design skills (emilkowalski/skill, pbakaus/impeccable and leonxlnx/taste-skill), each contributing its distinct strength into one self-contained SKILL.md core plus six focused reference files. It also ships a zero-dependency pre-flight scanner and two full HTML templates that demonstrate the skill at maximum intensity.

## Installation

The README's recommended install uses the agent-skills CLI:

```bash
npx skills add h3nryprod01/design-taste
```

Or clone straight into a personal skills directory:

```bash
git clone https://github.com/h3nryprod01/design-taste.git ~/.claude/skills/design-taste
```

Claude Code users can also copy the folder globally or into a single project, and Claude Desktop/Web/Cowork users can zip the folder and upload it under Settings, Capabilities, Skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| design-taste | 962 | Merged frontend design taste from three community skills: typography, color, motion, component states and a pre-flight critique pass. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

The default output of a model-built frontend has a recognizable sameness: generic spacing, safe color, motion bolted on as an afterthought. Design Taste is built specifically to break that, with hard anti-slop bans and an explicit critique pass that forces a second look at the first draft.

The merged lineage is the key design decision. Rather than install three overlapping skills that repeat the same mindset, the author deduplicated them into one core plus six references, so an agent gets the motion craft, the interaction-states discipline and the pre-flight matrix without paying the cost of three skill loads.

For Hermes agents specifically, the pre-flight scanner (`scripts/preflight.mjs`) is the most portable artifact: it is zero-dependency and can run before shipping any frontend, independent of the host agent, to catch the aesthetic and state-coverage failures that a code review misses.

## Usage

| You say | What happens |
|---|---|
| "Make this landing page feel premium" | Activates the skill and applies typography, color and spacing rules. |
| "This looks like AI slop, fix it" | Applies the anti-slop ban and the AI-tell catalogue. |
| "Improve the animations on this page" | Loads reference/motion.md for easing, springs, clip-path and stagger. |
| "Polish these component states" | Loads reference/interaction-states.md for the eight states and focus rings. |
| "Review this before we ship" | Runs scripts/preflight.mjs for the pre-flight scan. |

## Verification

Confirm the root skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/h3nryprod01/design-taste/main/SKILL.md | head -20
```

After installing, run the pre-flight scanner against your page to confirm the skill is wired up:

```bash
node scripts/preflight.mjs
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| design-taste | Pass | Pass | Pass |

The single sampled skill passes all three scanners (Gen Agent Trust Hub, Socket and Snyk). It is primarily documentation plus one Node scanner script and static HTML templates, so the runtime attack surface is small.

## Limitations

- Snapshot data, verified 2026-12-19: 962 combined installs across 1 indexed listing; 122 GitHub stars; MIT license; last pushed 2026-11-09. Counts drift over time.
- This is a mixed-license package: SKILL.md and some reference files carry Apache-2.0 components from upstream sources; keep LICENSE, LICENSES/Apache-2.0.txt and NOTICE together when redistributing.
- The skill merges three upstream skills, so upstream drift is a live concern; scripts/upstream-drift.sh is report-only and does not auto-merge changes.
- The HTML templates are demonstration artifacts at full intensity, not drop-in components; they rely on external GSAP and generated figures.
- A single indexed listing means no breadth of install data to judge long-term stability.

## Related

- [CC Polymath - Atomic Skills Discovery Setup Guide](/hermes/skills/catalog/rand-cc-polymath-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [Mobile Taste Skills - Anti-Slop React Native Design](/hermes/skills/catalog/mobile-taste-skill-setup)
- [Willem4130 Claude Code Skills - PowerPoint Designer](/hermes/skills/catalog/willem4130-claude-code-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the brief before designing; the skill's core rule is to understand the request first, then choose intensity.
- Run scripts/preflight.mjs before shipping anything; it is zero-dependency and catches the failures a code review misses.
- Use templates/swiss-report.html and depth-launch.html as intensity references, not as starting code.
- Honor reduced-motion fallbacks; the templates already do, and the motion reference expects the same.
- Treat the three upstream sources as drift candidates; re-check upstream-drift.sh before relying on a cached reference.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
