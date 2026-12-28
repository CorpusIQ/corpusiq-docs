---
title: "AntiAlgorithm Skill - Escape the Average Pick Setup"
description: "mankidev/antialgorithm: 2.9K combined installs across 1 listing; an agent skill that steers creative work away from the first, most average pick."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mankidev-antialgorithm-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "creative", "design", "naming", "de-biasing"]
---

# AntiAlgorithm - Setup Guide

**Source:** [mankidev/antialgorithm](https://www.skills.sh/mankidev/antialgorithm) via skills.sh - 2.9K combined installs across 1 indexed listing; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 2,546 stars, MIT license, `main` branch, last pushed 2026-12-23, a single SKILL.md at the repository root plus docs, visuals and four helper scripts, 26 files.
**Category:** Creative work de-biasing (names, ideas, logos, posters and UI)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

mankidev/antialgorithm is a single agent skill that steers the model away from its first, most average pick in creative work. It makes the model name the safe, average choice out loud, then move away from it for a reason drawn from the project, across names, story, game ideas, posters and UI. The README shows before-and-after poster runs from one identical prompt to make the effect visible.

The skill ships four helper scripts: seed.py rolls a starting point, moves.py logs the main move behind each off-default answer, rough.py shakes hand-made SVG looks, and check.py renders at full and icon size to catch clipped or low-contrast text. A visuals.md rule file is read only for visual work, and the whole skill can be made opt-in with a one-line description change.

## Installation

Install with the skills CLI:

```bash
npx skills add mankidev/antialgorithm
```

With bun:

```bash
bunx --bun skills add mankidev/antialgorithm
```

Or clone it into the agent's skills folder:

```bash
git clone https://github.com/mankidev/antialgorithm <skills folder>/antialgorithm
```

In Claude Code it also installs as a plugin (on versions before 2.1.275, run `/plugin marketplace add mankidev/antialgorithm` first):

```bash
/plugin install antialgorithm --marketplace mankidev/antialgorithm
```

The scripts need Python 3; check.py also needs numpy, Pillow and rsvg-convert (or the cairosvg package).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| antialgorithm | 2,925 | Names the model's first, most average pick in creative work, then moves away from it for a project-based reason. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Agents answer from the center of their training data, so "make it modern" returns the same purple gradient, centered hero and generic font every time. antialgorithm intercepts that first impulse by making the model name it, justify leaving it, and keep a moves log so it does not reuse yesterday's trick. For builders shipping design or marketing output, it is a cheap lever against the sameness that makes AI output read as AI output. Because it is one skill with an axis hold flag and an opt-in description, it slots into an existing pipeline without forcing every request through it.

## Usage

| You say | What happens |
|---|---|
| "Design a poster for a music festival" | Loads antialgorithm, names the average pick, and moves to a justified off-default direction. |
| "Name my startup" | Rolls a text seed and proposes names away from the safe, average choice. |
| "Keep the subject but try a different look" | Uses the `--keep` axis hold to preserve the subject and roll only the visual style. |
| "Use antialgorithm for this logo" | Loads opt-in and applies the de-averaging pass to the logo concepts. |
| "Check my poster for clipped text" | Runs check.py at full and icon size to list text that runs off an edge or has low contrast. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mankidev/antialgorithm/main/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| antialgorithm | Pass | Pass | Pass |

The single sampled listing carries 3 Pass across the three scanners, with no Warn or Fail cells.

## Limitations

- Snapshot data, verified 2026-12-28: 2,925 combined installs across 1 indexed listing; 2,546 GitHub stars; MIT; last pushed 2026-12-23. Counts drift over time.
- It is one skill, not a suite; coverage is limited to creative-choice de-biasing (names, ideas, logos, posters and UI).
- The helper scripts need Python 3, and check.py needs numpy, Pillow and rsvg-convert (or cairosvg).
- The skill loads on its own for any open creative choice; make it opt-in via the README's one-line description change if you want it only on request.
- Seeds are saved to `~/.local/state/antialgorithm/history.jsonl` (under `$XDG_STATE_HOME` when set).

## Related

- [Design Taste Skill - Anti-Slop Frontend Design](/hermes/skills/catalog/h3nryprod01-design-taste-setup)
- [Avoid AI Design - De-Slop AI-Generated Frontends](/hermes/skills/catalog/avoid-ai-design-setup)
- [Auteur - Cinematic Website Direction Skill Setup](/hermes/skills/catalog/agiwhitelist-auteur-setup)
- [Supanova Design Skill - Landing Page Setup](/hermes/skills/catalog/uxjoseph-supanova-design-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let the agent name the average pick out loud first; the skill needs that to move away from it.
- Keep the moves log short and let the model read it before new work so tricks do not repeat.
- Use `--keep "axis=value"` to hold a subject fixed and roll only the look.
- Run check.py at icon size to catch text that is too small before you ship a poster.
- If you want default results most of the time, swap in the opt-in description line from the README.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
