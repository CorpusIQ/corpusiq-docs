---
title: "Indie Game Marketing Skills - Steam Launch Suite Setup"
description: "garrettpetersen/indie-game-marketing-skills: 0.2K combined installs across 5 listings; planning, auditing and marketing an indie game on Steam."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/garrettpetersen-indie-game-marketing-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "indie game", "steam", "marketing", "pixel art"]
---

# Indie Game Marketing Skills - Setup Guide

**Source:** [garrettpetersen/indie-game-marketing-skills](https://www.skills.sh/garrettpetersen/indie-game-marketing-skills) via skills.sh - 0.2K combined installs across 5 indexed listings; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 16 stars, MIT license, `master` branch, last pushed 2026-11-04, one skill per folder under `skills/` (each with a `SKILL.md`, an `agents/openai.yaml` and a `references/` folder), plus `SOURCES.md`, 34 files.
**Category:** Indie game marketing and Steam store optimization
**Quality Tier:** 🟡 Yellow. 5 of 5 sampled skills, 3 scanners each: 13 Pass, 2 Warn, 0 Fail.

garrettpetersen/indie-game-marketing-skills is an opinionated set of agent skills for planning, developing and auditing a small Steam-distributed indie game from concept selection through post-launch. It treats genre, scope and the trailer-worthy vertical slice as marketing decisions made before production, not cleanup after the game is finished.

The five skills cover the marketing roadmap, Steam store-page audits, tag optimization, trailer review and pixel-art rendering. A human-authorship policy is explicit throughout: the skills must not author public-facing marketing copy or generative key art, and they require explicit confirmation before any external action such as publishing a page or launching a game.

## Installation

The README installs by cloning and symlinking individual skill directories; it carries no `npx skills add` line, so the skills.sh listing command is `npx skills add garrettpetersen/indie-game-marketing-skills`.

```sh
git clone https://github.com/GarrettPetersen/indie-game-marketing-skills.git /absolute/path/to/indie-game-marketing-skills
cd /absolute/path/to/game
mkdir -p .agents/skills
ln -s /absolute/path/to/indie-game-marketing-skills/skills/plan-indie-game-marketing .agents/skills/plan-indie-game-marketing
```

Each directory under `skills/` is an independent skill, so link individual skill directories (into `.agents/skills` for one game or `~/.codex/skills` for every project), not the repository root. Because they are symlinks, `git -C <path> pull --ff-only` updates the installed skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| review-game-trailer | 52 | Plans, audits or revises an indie game's announcement, Steam, demo, launch or short-form trailer using authentic gameplay, truthful feature evidence and clean audio. |
| plan-indie-game-marketing | 50 | Plans and maintains an evidence-based marketing path from genre selection through pricing, localization, Steam page, demo, festivals, launch and post-launch. |
| audit-steam-store-page | 41 | Audits an upcoming or live Steam store page for positioning, capsule art, trailer and screenshots, descriptions, tags, localization and Steam compliance. |
| optimize-steam-tags | 34 | Builds or audits an ordered Steam tag profile around the right similar-game and recommendation neighborhood. |
| develop-pixel-art-games | 13 | Designs, implements, audits and tests a pixel-art game's rendering pipeline, logical pixel grid, asset scaling and cross-platform presentation. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Indie game marketing fails quietly: a weak Steam capsule, misordered tags or a trailer that oversells the build costs visibility that a small studio cannot buy back. These skills front-load the decisions (genre, scope, vertical slice) that determine whether a launch has anything worth marketing, and turn each marketing beat (announcement, demo, festival, release-date reveal, launch) into a prepared, coordinated event.

For builders, the honesty guardrails are the notable part: the skills refuse to author marketing copy or generate key art, route machine-translated text through localization QA, and require explicit confirmation before any external action. The source ledger (`SOURCES.md`) labels which conclusions come from official platform rules, practitioner guidance or firsthand project evidence, so an agent can tell the difference between a Steamworks rule and an opinion.

## Usage

| You say | What happens |
|---|---|
| "Build a marketing roadmap for my Steam game" | Loads plan-indie-game-marketing and produces a dated, evidence-based roadmap from genre to post-launch. |
| "Audit my Steam page before launch" | Loads audit-steam-store-page and reports positioning, capsule, tag, localization and compliance gaps. |
| "Fix my Steam tags" | Loads optimize-steam-tags and builds an ordered tag profile around the right similar games. |
| "Review my announcement trailer" | Loads review-game-trailer and returns a timecoded audit against authentic gameplay and truthful evidence. |
| "Set up my pixel-art rendering pipeline" | Loads develop-pixel-art-games and designs the logical grid, scaling, effects and fonts. |
| "What should I do next this month?" | Loads plan-indie-game-marketing and returns the next action from the milestone sequence. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/garrettpetersen/indie-game-marketing-skills/master/skills/plan-indie-game-marketing/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/garrettpetersen/indie-game-marketing-skills/master/skills/review-game-trailer/SKILL.md | head -8
```

After adding the symlinks, start the next Codex turn or task so skill discovery refreshes.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| review-game-trailer | Pass | Pass | Pass |
| plan-indie-game-marketing | Pass | Pass | Warn |
| audit-steam-store-page | Pass | Pass | Warn |
| optimize-steam-tags | Pass | Pass | Pass |
| develop-pixel-art-games | Pass | Pass | Pass |

The sample covers all 5 of 5 indexed listings, with 13 Pass, 2 Warn and 0 Fail across the three scanners. The two Warn cells land in plan-indie-game-marketing and audit-steam-store-page (both Snyk). No Fail verdicts in the sample.

## Limitations

- Snapshot data, verified 2026-12-27: 190 combined installs across 5 indexed listings; 16 GitHub stars; MIT; last pushed 2026-11-04. Counts drift over time.
- The default branch is `master`, not `main`; keep `master` in any raw URL.
- The skills plan, audit and organize internal work and do not grant permission to publish, send outreach or launch; an agent must confirm before any external action.
- Install is by clone plus symlink, not a package manager; absolute symlinks are local configuration and should not be committed.
- Platform rules and dated festival requirements must be re-checked at the time of use.

## Related

- [Pixelcore - Pixel Art Game and Animation Skill Setup](/hermes/skills/catalog/xikhar-pixelcore-setup)
- [SpriteCook Skills - Pixel Art and Game Assets](/hermes/skills/catalog/spritecook-skills-setup)
- [Game Design Skills Bundle - Design Audit Suite Setup](/hermes/skills/catalog/stanestane-game-design-skills-bundle-setup)
- [Marketing Skills - Conversion, Copy, SEO and Growth Setup](/hermes/skills/catalog/mysticaltech-marketingskills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Treat genre, scope and the vertical slice as marketing decisions made before production.
- Keep the human-authorship rule: supply the exact player-facing words yourself; the agent organizes but does not invent them.
- Link individual skill directories, not the repository root, and never commit absolute symlinks.
- Re-check Steamworks rules and dated festival requirements at the moment of use, since they change.
- Use a focused audit skill for a standalone store-page or trailer review rather than the full roadmap planner.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
