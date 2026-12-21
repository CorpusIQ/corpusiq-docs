---
title: "Glimm Skill - Color Sweep Page Transitions Setup"
description: "nomanjack/glimm-skill: 0.2K combined install across 1 listing; install and tune glimm WebGL color-sweep page transitions."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/nomanjack-glimm-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "animation", "page transitions", "webgl", "frontend"]
---

# Glimm Skill - Setup Guide

**Source:** [nomanjack/glimm-skill](https://www.skills.sh/nomanjack/glimm-skill) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 4 stars, MIT license, `main` branch, last pushed 2026-11-04, 1 skill at `skills/glimm/SKILL.md` with references and an `evals/` test suite (87 files).
**Category:** Web animation / page transitions
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Glimm Skill is a single-skill repository that teaches a coding agent to add glimm, a WebGL color-sweep page transition library, to a web project the right way. The skill checks whether glimm fits the site, wires it with the real API, matches the sweep to the brand palette, and says plainly when a transition would get in the way. The repo pairs the skill with an `evals/` directory of test cases used to check the skill's output.

Only the `skills/glimm/` directory gets installed; the `evals/` cases stay in the repo. The README requires Node 22.20 or later.

## Installation

```bash
npx skills add nomanjack/glimm-skill
```

Needs Node 22.20 or later. After installing, ask your agent something like:

```text
Add glimm page transitions to my site and pick a palette that fits the brand.
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| glimm | 182 | Install, wire and tune glimm WebGL color-sweep page transitions in a web project. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

This is a clean example of a skill that encodes honest judgment, not just wiring. It checks whether glimm fits the site, applies the real API instead of inventing one, matches the sweep to brand colors, and is willing to say a transition would get in the way. That "recommend against it" case is rare in agent skills and worth copying.

The eval suite is the second asset. Five cases (brand-palette-match, dashboard-advises-honestly, in-app-moment-inside-sweep, nextjs-wires-correctly, page-moves-with-scope) each ship graders that check the agent did not invent an API, wired a single entry point, and kept changes scoped. For a builder shipping skills, that is a worked template for grading agent output.

## Usage

| You say | What happens |
|---|---|
| "Add glimm page transitions and match my brand" | The skill wires glimm with the real API and derives a palette from brand colors. |
| "Make route changes feel more alive" | The skill adds color-sweep transitions on navigation. |
| "Animate just the plan upgrade moment" | The skill scopes a single in-app sweep instead of site-wide transitions. |
| "Will glimm fit this dashboard?" | The skill checks fit and says plainly if a transition would get in the way. |
| "Tune the sweep direction and timing" | The skill adjusts sweep timing, direction and which links opt out. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/nomanjack/glimm-skill/main/skills/glimm/SKILL.md | head -12
```

After installing, confirm Node is 22.20 or later and that only `skills/glimm/` was installed. The `evals/` directory stays in the repository and is not part of the install.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| glimm | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings, and all three scanners return Pass. The skill itself is prose plus reference files; the real dependency surface is glimm, which is installed into the target project, so review glimm separately before production use.

## Limitations

- Snapshot data, verified 2026-12-21: 182 combined installs across 1 indexed listing; 4 GitHub stars; MIT license; last pushed 2026-11-04. Counts drift over time.
- This is a single-skill repo; it covers glimm only and offers nothing beyond page transitions.
- The `evals/` test cases are not installed and are meant for the publisher to check the skill's output, not for end users.
- Requires Node 22.20 or later, which is newer than many pinned environments.
- The skill depends on the glimm library itself; its behavior and support live at glimm.dev, outside this repository.

## Related

- [Transitions.dev Skills - CSS Motion Suite Setup](/hermes/skills/catalog/transitions-dev-setup)
- [Motion Design Skills - After Effects and Remotion Setup](/hermes/skills/catalog/motion-design-skills-setup)
- [IART Motion Skills - Motion Graphics and Video Setup](/hermes/skills/catalog/iart-ai-motion-skills-setup)
- [Ibelick Skills - UI Design and Taste Setup Guide](/hermes/skills/catalog/ibelick-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Check Node first; the skill needs 22.20 or later and will not behave on older runtimes.
- Let the skill answer "this transition would get in the way"; that refusal is the feature, not a bug.
- Read `skills/glimm/references/tuning.md` and `react-and-vanilla.md` before customizing palettes or timing.
- Scope the sweep to one in-app moment when a full page transition would add noise, such as a plan upgrade or payment landing.
- Learn more at glimm.dev, which documents the underlying library the skill wraps.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
