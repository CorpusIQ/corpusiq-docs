---
title: "Frontend Design Skill - Eight Aesthetic Anchors Setup"
description: "ilm-alan/frontend-design: 0.8K combined installs across 1 listing; eight aesthetic anchors that lock palette, typography and texture to CSS tokens."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ilm-alan-frontend-design-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "frontend design", "css", "design system"]
---

# Frontend Design Skill - Setup Guide

**Source:** [ilm-alan/frontend-design](https://www.skills.sh/ilm-alan/frontend-design) via skills.sh - 0.8K combined installs across 1 indexed listing; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 244 stars, MIT license, `main` branch, last pushed 2026-09-26, a single `SKILL.md` at the repo root (3 files).
**Category:** Frontend design / CSS styling
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

A single frontend-design skill for Claude Code, Codex and Gemini CLI. It offers eight aesthetic anchors, each locking palette, typography and texture to specific CSS tokens: Swiss, Industrial, Brutalist, Aurora Maximalism, Chaotic Maximalism, Retro-Futuristic, Organic and Lo-Fi.

The skill's core idea is commitment over vibes. Picking an anchor commits the render to that anchor's tokens, and before any code the skill asks for three things: an anchor (with a bias toward unexpected pairings), a memorable anchor-internal move, and CSS that matches the chosen tokens. If the rendered tokens drift outside the anchor's range, the anchor did not hold.

## Installation

The README installs by cloning into each agent's skills directory. For Claude Code:

```bash
git clone https://github.com/Ilm-Alan/frontend-design.git ~/.claude/skills/frontend-design
```

For Codex:

```bash
git clone https://github.com/Ilm-Alan/frontend-design.git ~/.codex/skills/frontend-design
```

For Gemini CLI, enable experimental skills in `~/.gemini/settings.json`, then clone:

```bash
git clone https://github.com/Ilm-Alan/frontend-design.git ~/.gemini/skills/frontend-design
```

The README carries no `npx skills add` line; the skills.sh listing command is:

```bash
npx skills add ilm-alan/frontend-design
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| frontend-design | 841 | Eight aesthetic anchors that lock palette, typography and texture to CSS tokens; pick one per brief. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Design requests to agents usually drift: a request for "clean and minimal" produces a default-looking interface with no constraint holding it together. This skill replaces the vague ask with a token lock, so the agent commits to a specific palette, typeface set and texture before writing any CSS.

The anchors cover a wide, deliberate range, from Swiss grid and Industrial mono to Aurora Maximalism and Lo-Fi Risograph, which means the skill is a starting palette of options rather than a single house style. Picking one anchor per brief keeps a project's pages visually distinct but internally consistent.

For a Hermes agent producing a UI, the skill's three-question preflight (anchor, anchor-internal move, matching CSS) is a cheap guard against the drift that makes generated screens look interchangeable.

## Usage

| You say | What happens |
|---|---|
| "Build a marketing page in a Swiss style" | Commits to the Swiss anchor tokens (white, Akzidenz/Helvetica sans, red accent, visible grid). |
| "Make a brutalist portfolio" | Locks pure primary colors, system fonts and hard offset shadows. |
| "Design an organic e-commerce theme" | Locks earth tones, a humanist serif or warm sans, rounded corners and subtle grain. |
| "Give this dashboard a retro-futuristic CRT look" | Locks pitch black plus neon, period typefaces and scanline or chromatic effects. |
| "Pick an unexpected aesthetic for this app" | Recommends an anchor with a bias toward unexpected pairings. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/ilm-alan/frontend-design/main/SKILL.md | head -12
```

For Gemini CLI, verify the skill registered with `/skills list` after cloning and enabling experimental skills.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| frontend-design | Pass | Pass | Warn |

The sample covers the single indexed listing. The skill passes the Gen Agent Trust Hub and Socket scanners and carries a Warn on Snyk. It ships no scripts or dependencies, just a SKILL.md, README and LICENSE, so the Warn is low-stakes but worth a quick look before relying on it.

## Limitations

- Snapshot data, verified 2026-12-20: 841 combined installs across 1 indexed listing; 244 GitHub stars; MIT license; last pushed 2026-09-26. Counts drift over time.
- A single skill covers the whole surface; there are no per-anchor skills to install selectively.
- The skill is instruction-only (SKILL.md plus README and LICENSE.txt); it generates no code itself, so the agent still does all the rendering.
- Full token specs live in SKILL.md, not the README, so review the skill file before relying on a specific anchor's values.

## Related

- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [UX Pilot Frontend Design Skill - Design UI Before Code](/hermes/skills/catalog/uxpilot-frontend-design-setup)
- [Willem4130 Claude Code Skills - PowerPoint Designer](/hermes/skills/catalog/willem4130-claude-code-skills-setup)
- [Designlang Skill - Extract Any Site's Design System](/hermes/skills/catalog/design-extract-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pick the anchor before writing any code; the skill treats picking an anchor as a commitment to tokens, not a vibe.
- Bias toward unexpected pairings when the brief allows it; the skill rewards anchors that do not default to the obvious.
- Check the rendered tokens against the anchor's range after the pass; if they drifted, the anchor did not hold.
- Read SKILL.md for the full token spec of each anchor before citing a specific color or typeface.
- Clone into the agent-specific skills directory the README names for your target, and keep the clone path consistent so updates are a git pull.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
