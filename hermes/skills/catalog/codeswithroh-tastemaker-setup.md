---
title: "Tastemaker - Design Taste Skill for AI UI Setup"
description: "codeswithroh/tastemaker: 1.5K combined installs across 2 listings; a Claude Code skill that grounds AI UI in references and a taste profile."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/codeswithroh-tastemaker-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "ui design", "design systems", "anti-slop"]
---

# Tastemaker - Setup Guide

**Source:** [codeswithroh/tastemaker](https://www.skills.sh/codeswithroh/tastemaker) via skills.sh - 1.5K combined installs across 2 indexed listings; first seen Jan 1, 2027 (morning sweep)
**GitHub:** 680 stars, MIT license, `main` branch, last pushed 2026-12-07, skill at `skills/tastemaker/SKILL.md` with a vendored `ideagram` sub-skill under `skills/tastemaker/ideagram/`, 247 files.
**Category:** Design-taste grounding for AI-generated UI (reference images, taste profiles, anti-slop checks)
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 1 Warn, 1 Fail.

Tastemaker is a skill for coding agents that grounds AI-generated UI in real reference images and a persistent per-developer taste profile, instead of the generic indigo-gradient, soft-shadow defaults most models reach for. It is plain Markdown plus small Python scripts, everything runs locally with no hosted backend, account or API key, and design memory stays on the machine in `.tastemaker/style-lock.md`, `.tastemaker/decisions.log` and `~/.tastemaker/profile.md`.

It works through four ideas rather than a catalog of canned options: generating each palette inside a contrast check that actually runs, reading real pixels from references instead of a text summary, remembering and reusing locked styles across sessions, and scoping to the screens a spec actually needs. Native support covers Claude Code, Windsurf, Gemini CLI and Cursor; the vendored ideagram sub-skill turns a concept into a recolored real illustration.

## Installation

Install as a Claude Code plugin:

```bash
/plugin marketplace add codeswithroh/tastemaker
/plugin install tastemaker@codeswithroh
```

Or clone and copy the skill folder for Claude Code without the plugin system, or for Windsurf:

```bash
git clone https://github.com/codeswithroh/tastemaker /tmp/tastemaker
cp -r /tmp/tastemaker/skills/tastemaker ~/.claude/skills/tastemaker
```

For Gemini CLI (reads the native SKILL.md format directly):

```bash
gemini skills install https://github.com/codeswithroh/tastemaker --path skills/tastemaker
```

For Cursor, run the installer from a clone of the repository:

```bash
python3 skills/tastemaker/scripts/install_cursor.py /path/to/your/project
```

The README carries no plain `npx skills add` line; `npx skills add codeswithroh/tastemaker` is the skills.sh listing form. After installing, restart the agent and just ask it to build a screen.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| tastemaker | 1,436 | Ground AI-generated UI in reference images and a taste profile, with palette generation, contrast and anti-slop checks. |
| ideagram | 39 | Match a concept to a real unDraw illustration and recolor it to the brand accent. |

No indexed listings fall below the table cutoff; all 2 appear above.

## Why This Matters for Hermes Agents

Most AI-built UI looks the same because a model invents taste from a text description, with nothing real to ground it and no memory of what the user likes. Tastemaker changes the loop: a palette is generated against a WCAG contrast contract that runs as a script, references are read as pixels rather than a vague vibe summary, and once a style is locked every later screen reuses it. For a Hermes agent building product UI, this means the difference between intention and enforcement, a written-down preference can be talked out of, while a script returns the same verdict every time. The suite also keeps the honest line between what is verified (contrast, computed) and what is judgment (taste, learned from references and rejections), so the anti-slop and motion checks flag mechanical failures rather than claiming to prove beauty.

## Usage

| You say | What happens |
|---|---|
| "Build a landing page for a coffee subscription" | Loads tastemaker and generates a palette, type pairing, assets and motion in one pass. |
| "Match this reference screenshot" | Reads real colors and contrast from the image instead of summarizing the vibe. |
| "Make an illustration for this concept" | Loads ideagram and recolors a real unDraw illustration to the brand. |
| "Audit my UI, why does it look AI-generated" | Runs the anti-slop and motion scans over the codebase. |
| "Score my project's design" | Runs taste_score.py and reports the anti-slop, motion, coherence and contrast breakdown. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/codeswithroh/tastemaker/main/skills/tastemaker/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/codeswithroh/tastemaker/main/skills/tastemaker/ideagram/SKILL.md | head -8
```

After installing, run the contrast and palette helpers from the project root to confirm the scripts work, then restart the agent.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| tastemaker | Fail | Pass | Warn |
| ideagram | Pass | Pass | Pass |

The sample covers both indexed listings, with 4 Pass, 1 Warn and 1 Fail across the three scanners. The Fail is Gen Agent Trust Hub on tastemaker and the Warn is Snyk on tastemaker, so review the skill before relying on it in a production pipeline; ideagram is clean on all three.

## Limitations

- Snapshot data, verified 2027-01-01: 1,475 combined installs across 2 indexed listings; 680 GitHub stars; MIT; last pushed 2026-12-07. Counts drift over time.
- tastemaker carries a Gen Agent Trust Hub Fail and a Snyk Warn, so it is not a clean-verdict skill.
- The palette and color extraction scripts need Python 3 and Pillow; without Pillow they fall back to a vision read.
- Taste is learned from references and rejections rather than verified by math; the contrast check certifies legibility, not beauty.

## Related

- [Auteur - Cinematic Website Direction Skill Setup](/hermes/skills/catalog/agiwhitelist-auteur-setup)
- [Interface Design Skill - Non-Templated Product UI Setup](/hermes/skills/catalog/interface-design-skill-setup)
- [UX UI Agent Skills - Design Gates for Coding Agents](/hermes/skills/catalog/ux-ui-agent-skills-setup)
- [UI Craft - Design Engineering System Setup](/hermes/skills/catalog/ui-craft-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Gate pull requests with `taste_score.py --min 85` so mechanical failures block merges.
- Let the skill trigger on its own; you rarely need to invoke it by name.
- Keep custom edits outside the installed skill folder, since Cursor installs overwrite bundled files on upgrade.
- Use `--seed <n>` to reproduce a specific palette, or omit it for a fresh one every run.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
