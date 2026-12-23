---
title: "Game Design Skills Bundle - Design Audit Suite Setup"
description: "stanestane/game-design-skills-bundle: 3.7K combined installs across 62 listings; game design audits, emotional direction and prototyping skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/stanestane-game-design-skills-bundle-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "game design", "audits", "prototyping"]
---

# Game Design Skills Bundle - Setup Guide

**Source:** [stanestane/game-design-skills-bundle](https://www.skills.sh/stanestane/game-design-skills-bundle) via skills.sh - 3.7K combined installs across 62 indexed listings; first seen Dec 22, 2026 (evening sweep)
**GitHub:** 124 stars, NOASSERTION license (README states PolyForm Noncommercial 1.0.0), `master` branch, last pushed 2026-09-19, flat `<skill-name>/SKILL.md` layout at the repo root with 237 files.
**Category:** Game design auditing, emotional direction and prototyping skills
**Quality Tier:** 🟡 Yellow. 20 of 62 sampled skills, 3 scanners each: 60 Pass, 0 Warn, 0 Fail.

The Game Design Skills Bundle is a public, ClawHub-ready collection of reusable game design skills published by stanestane. Each skill is a focused design lens: an audit that diagnoses what is true, weak, missing or risky about a game, or a workflow that moves a team from ambiguity to a concrete next step. Skills ship as folders in an OpenClaw workspace or as packaged `.skill` files under `package-skills/`.

The bundle covers emotional direction (emotional canvas, moodboard), player motivation and need audits, failure and fairness loops, FTUE through the Hero's Journey, prototyping under uncertainty, and a red-team design review. The top listings are game-design-flow-audit (99 installs), game-design-core-loop-extractor (95) and game-design-fairness-frustration-audit (91). The README states the skills are published under the PolyForm Noncommercial License 1.0.0, with a separate commercial license for companies and client work.

## Installation

The README carries no `npx skills add` command; the skills are documented for use as installed folders in an OpenClaw workspace or as packaged `.skill` files from the `package-skills/` directory. `npx skills add stanestane/game-design-skills-bundle` is the skills.sh listing command for installing from the skills.sh catalog.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| game-design-flow-audit | 99 | Audit a game, level or loop through Flow theory to find where challenge and skill fall out of alignment and where pacing breaks. |
| game-design-core-loop-extractor | 95 | Extract the actual repeatable core loop from a game or pitch when a team can list mechanics but cannot articulate the loop that drives engagement. |
| game-design-fairness-frustration-audit | 91 | Audit perceived fairness and frustration to diagnose why a technically functional design still produces anger, blame or refusal to retry. |
| game-design-ftue-hero-journey-audit | 81 | Audit a first-time user experience through the Hero's Journey to check onboarding makes the player feel like the hero, not a victim of UX chores. |
| game-design-failure-loop-audit | 77 | Audit what happens after the player fails: what they learn, lose and why they would or would not try again. |
| game-design-peak-end-audit | 74 | Audit which moments and endings dominate memory using the peak-end rule to find why a decent experience is remembered as flat. |
| game-design-brainstorm-methods | 74 | Run structured brainstorming methods (SCAMPER, Crazy 8s, Six Thinking Hats, Worst Possible Idea and others) on game design problems. |
| game-design-zeigarnik-effect-audit | 73 | Audit open loops and unfinished business to check a design creates healthy return motivation rather than guilt or anxiety. |
| game-design-fantasy-extractor | 72 | Extract the core player fantasy from a game or pitch when a team names mechanics but not the promise those mechanics deliver. |
| design-red-team-audit | 71 | Adversarial design audit that assumes failure and identifies the most credible reasons a feature, system or pitch would fail. |
| game-design-goal-density-and-immediacy-audit | 71 | Audit the density and immediacy of goals, safe stopping points and return triggers against real player schedules. |
| game-design-perceived-randomness-audit | 68 | Audit how players are likely to perceive a system's randomness, including streaks, rigged feelings and gambler's-fallacy reactions. |
| game-design-design-pillars-extractor | 67 | Extract three to five actionable design pillars from what a design actually rewards, to sharpen decisions and cut features. |
| game-design-feature-prioritization | 67 | Prioritize feature options by expected impact, implementation cost, strategic fit and roadmap context. |
| game-design-emotional-canvas | 67 | Define and evaluate the emotional identity, atmosphere and vibe of a game, feature or content theme. |
| game-design-friction-journey-audit | 66 | Audit a journey for friction quality, distinguishing productive challenge from harmful friction that drives churn. |

The remaining 46 indexed listings range from 40 to 64 installs.

## Why This Matters for Hermes Agents

Each skill in this bundle is a single, self-contained design lens rather than a generic prompt, so a Hermes agent can load the exact audit a task calls for and run a structured diagnosis instead of a vague critique. The audit skills share a consistent shape: they examine a game or feature, name what is true, weak, missing or risky, and propose a concrete next step.

The extractor and workflow skills pair with the audits. An agent can pull a core loop or a set of design pillars out of a pitch, then hand the result to an audit to test whether it holds. The red-team skill is the adversarial complement, assuming failure first, which catches ideas that sound good on paper.

Because the skills are written for OpenClaw and ClawHub style agent workflows, they map directly onto agent-driven design review and pre-production vetting without adaptation.

## Usage

| You say | What happens |
|---|---|
| "Audit this game's core loop" | core-loop-extractor pulls the repeatable loop, then flow-audit checks challenge-skill alignment. |
| "Does my onboarding work?" | ftue-hero-journey-audit reviews the first session through the Hero's Journey lens. |
| "Why does this feel unfair?" | fairness-frustration-audit diagnoses perceived unfairness, randomness and retry-worthiness. |
| "Stress-test this feature before we build it" | design-red-team-audit lists the most credible failure mechanisms and de-risking moves. |
| "Give me five options for this system" | game-design-five-options generates and compares at least five solution options. |
| "What should we cut?" | game-design-one-thing-to-remove names the single highest-leverage removal. |
| "Set the emotional direction" | emotional-canvas defines the intended feeling, and moodboard-generator turns it into a visual board. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/stanestane/game-design-skills-bundle/master/game-design-flow-audit/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/stanestane/game-design-skills-bundle/master/game-design-core-loop-extractor/SKILL.md | head -12
```

After installing, confirm the chosen skill folder is present and read its `SKILL.md` to check the trigger wording and the license line at the bottom of the file.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| game-design-flow-audit | Pass | Pass | Pass |
| game-design-core-loop-extractor | Pass | Pass | Pass |
| game-design-fairness-frustration-audit | Pass | Pass | Pass |
| game-design-ftue-hero-journey-audit | Pass | Pass | Pass |
| game-design-failure-loop-audit | Pass | Pass | Pass |
| game-design-peak-end-audit | Pass | Pass | Pass |
| game-design-brainstorm-methods | Pass | Pass | Pass |
| game-design-zeigarnik-effect-audit | Pass | Pass | Pass |
| game-design-fantasy-extractor | Pass | Pass | Pass |
| design-red-team-audit | Pass | Pass | Pass |
| game-design-goal-density-and-immediacy-audit | Pass | Pass | Pass |
| game-design-perceived-randomness-audit | Pass | Pass | Pass |
| game-design-design-pillars-extractor | Pass | Pass | Pass |
| game-design-feature-prioritization | Pass | Pass | Pass |
| game-design-emotional-canvas | Pass | Pass | Pass |
| game-design-friction-journey-audit | Pass | Pass | Pass |
| game-design-five-options | Pass | Pass | Pass |
| game-design-player-motivation-audit | Pass | Pass | Pass |
| game-design-one-thing-to-remove | Pass | Pass | Pass |
| game-design-player-need-satisfaction-audit | Pass | Pass | Pass |

The sample covers 20 of 62 indexed listings and is clean: 60 Pass verdicts across all three scanners with zero Warn or Fail. The remaining 42 listings are unrated. The practical risk is licensing, not code, since these are instruction-only skills with no install scripts.

## Limitations

- Snapshot data, verified 2026-12-22: 3,740 combined installs across 62 indexed listings; 124 GitHub stars; NOASSERTION license (README states PolyForm Noncommercial 1.0.0); last pushed 2026-09-19. Counts drift over time.
- The license is source-available, not OSI-approved: GitHub reports NOASSERTION while the README states PolyForm Noncommercial 1.0.0, with a separate commercial license for companies, client work and redistribution.
- Skills ship on the `master` branch, so raw URLs and install paths must keep that branch rather than assuming `main`.
- Only 20 of 62 listings carry skills.sh security verdicts; the rest are unrated.
- The repository descriptions cover the top listings, but several long-tail skills (moodboard, RPG system designer, team-gap) are documented only by name in the catalog.

## Related

- [Claude Code Game Studios - Game Dev Agent Suite Setup](/hermes/skills/catalog/donchitos-game-studios-setup)
- [Astral Plugins - Python uv, ruff and ty Setup](/hermes/skills/catalog/astral-sh-claude-code-plugins-setup)
- [Checklist Design Skills - UI Review Checklists Setup](/hermes/skills/catalog/checklist-design-skills-setup)
- [Creative Strategy Skills - Paid Social Ads Suite Setup](/hermes/skills/catalog/creative-strategy-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with the README's "Best starting points" map; it routes vague concepts, flat ideas and stale discussions to the right skill.
- Read the license line at the bottom of a `SKILL.md` before copying a folder out of the repo, since it must travel with the skill.
- Check the commercial terms before using these skills inside a company or client engagement.
- Use the audit skills to produce a verdict plus a de-risking move, not just a critique.
- The repo is on `master`; do not rewrite raw URLs to `main`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
