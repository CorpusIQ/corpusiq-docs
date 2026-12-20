---
title: "Moo.md Skills - Agent Workflow Meta Layer Setup"
description: "saadshahd/moo.md: 11.2K combined installs across 91 listings; a meta layer of composable moves that keeps agents working at the pace you think."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/saadshahd-moo-md-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "workflow", "reasoning", "orchestration"]
---

# Moo.md Skills - Setup Guide

**Source:** [saadshahd/moo.md](https://www.skills.sh/saadshahd/moo.md) via skills.sh - 11.2K combined installs across 91 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 39 stars, MIT license, `main` branch, last pushed 2026-12-15, skills spread across plugin folders (`hope/skills/`, `hold/skills/`, `hunch/skills/`, `craft/skills/`, `design/skills/`, `sound/skills/`, `structure/skills/`) plus a docs site (846 files).
**Category:** Agent workflow orchestration / thinking skills
**Quality Tier:** 🟠 Orange. 20 of 91 sampled skills, 3 scanners each: 52 Pass, 6 Warn, 2 Fail.

moo.md ("mind on outcome") is a meta layer of agent skills by saadshahd. Its premise is to keep domain skills thin: moo sits above them, pulls them up on demand, and layers composable moves over them instead of copying intent and shaping blocks into every skill. The suite is split into plugins: hope (decide and compose), hold (own the work at your pace), hunch (experimental moves and guards), plus optional craft (film, 3D, music), design (interfaces), sound (code taste), and structure (communication).

Across 91 indexed listings, the most-installed skills are the thinking moves: consult (expert viewpoints), judge (committed verdicts), reduce (shorten without loss), anchor (make rules apply consistently), draft (build what you cannot specify), and toy (interactive models). Installation is a 30-second shell script that detects your agent and installs the plugins.

## Installation

The repo's primary install is a roundup script that detects your agent and installs the plugins:

```bash
curl -fsSL https://roundup.sh/moo | sh
```

It detects Claude Code, Antigravity, Codex, Cursor, Copilot, Gemini CLI, and opencode, and installs hope, hold, hunch, craft, structure, design, and sound. Re-run to update. For other agents (Windsurf, Goose) the README lists the skills.sh path:

```bash
npx skills@1.11.0 add saadshahd/moo.md
```

Then grow a seed with compose, or run a move straight:

```text
/hope:compose <your seed>
/hope:compose <your seed> /your-domain-skill
/hope:intent <seed>
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| consult | 311 | Bring how named experts would think about a tradeoff, choice, or stuck problem. |
| judge | 295 | Deliver one committed verdict on something that exists, with citations. |
| reduce | 294 | Re-derive written material into the shortest version that still covers everything. |
| anchor | 294 | Rewrite a rule so anyone applies it the same way. |
| draft | 293 | Build the thing you cannot specify yet, with choices surfaced to react to. |
| toy | 292 | Build an interactive model so a behavior becomes intuitive. |
| target | 292 | Define how unsupervised work is judged before it runs. |
| shape | 292 | Decide the technical path once the ask is clear. |
| reframe | 292 | Restate a problem off the framing it arrived in. |
| land | 292 | Build a stepped deck an audience works through until one point sticks. |
| interrogate | 292 | Make the user defend a proposal they committed to. |
| intent | 292 | Turn a rough ask into a clear work order. |
| explain | 292 | Show one settled thing so the user holds it. |
| compose | 292 | Plan the skills an ask needs and invoke each as its condition arrives. |
| shift | 292 | Restate the problem in a distant domain's terms. |
| inversion | 292 | Find the route to guaranteed failure and negate it. |

The remaining 75 indexed listings range from 1 to 291 installs.

## Why This Matters for Hermes Agents

The core idea is "agents at the pace you think": keep the domain skills thin and let a meta layer handle intent, shaping, composing, and review. The moves are composable, so an agent chains intent, shape, draft, judge, and reduce instead of running one monolithic prompt.

For Hermes-style multi-step work, the routing matters. consult brings expert perspectives without a verdict, interrogate forces the user to defend a committed plan, and inversion finds the guaranteed-failure route before you invest. The suite is domain-agnostic, so it layers over coding, writing, thinking, and creative work alike.

The publisher is also explicit about skill hygiene: hunch skills "graduate or die," and the README warns against bloating skills with copied intent blocks. That discipline transfers directly to maintaining a large skill library.

## Usage

| You say | What happens |
|---|---|
| "/hope:intent Build me a dashboard" | Turns the rough ask into a clear work order before any build. |
| "/hope:shape <intent>" | Decides the technical path once the what is confirmed. |
| "/hope:consult martin on our data model" | Brings how a named expert would approach the tradeoff, with no verdict. |
| "/hope:judge this PR" | Returns one committed verdict with citations. |
| "/hope:reduce this draft" | Shortens the text to the shortest version that still covers everything. |
| "/hope:compose my app idea /my-domain-skill" | Plans which skills the ask needs and invokes each as its condition arrives. |
| "/hope:inversion our launch goal" | Finds the route to guaranteed failure and negates it. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/saadshahd/moo.md/main/hope/skills/compose/SKILL.md | head -10
curl -fsSL https://raw.githubusercontent.com/saadshahd/moo.md/main/hold/skills/learn/SKILL.md | head -10
```

After installing, re-run the roundup script to update, and reload open sessions (for example `/reload-plugins` in Claude Code) so the new plugins take effect.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| consult | Pass | Pass | Pass |
| judge | Pass | Pass | Warn |
| reduce | Pass | Pass | Pass |
| anchor | Pass | Pass | Fail |
| draft | Pass | Pass | Warn |
| toy | Pass | Pass | Pass |
| target | Pass | Pass | Pass |
| shape | Pass | Pass | Pass |
| reframe | Pass | Pass | Pass |
| land | Pass | Pass | Pass |
| interrogate | Pass | Pass | Pass |
| intent | Pass | Pass | Pass |
| explain | Pass | Pass | Warn |
| compose | Pass | Pass | Fail |
| shift | Pass | Pass | Pass |
| inversion | Pass | Pass | Pass |
| widen | Pass | Pass | Pass |
| grasp | Pass | Pass | Warn |
| freeze | Pass | Pass | Warn |
| clarify | Pass | Pass | Warn |

The sample covers 20 of 91 indexed listings. Both fails sit on Snyk (anchor and compose), and all six warns sit on Snyk; the Gen Agent Trust Hub and Socket return Pass on all 20 sampled skills. The other 71 listings carry no skills.sh verdicts.

## Limitations

- Snapshot data, verified 2026-12-20: 11,244 combined installs across 91 indexed listings; 39 GitHub stars; MIT license; last pushed 2026-12-15. Counts drift over time.
- Only 20 of 91 listings carry skills.sh security verdicts; the remaining 71 are unverified by the scanners.
- The 75 listings below 292 installs are mostly single-purpose moves at 1-291 installs, including a long tail of craft and design moves at 1-2 installs.
- Skills are invoked with a plugin prefix (for example /hope:intent); on file-copy agents the prefix is dropped, which can collide with same-named skills from other suites.
- The roundup installer edits agent settings files and installs release archives; re-running replaces local edits to the installed skills.

## Related

- [Ane Work Package - Research and Ops Skills Setup](/hermes/skills/catalog/gasserane-personal-skills-setup)
- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [Better Web UI - Frontend Design Skills Setup Guide](/hermes/skills/catalog/aladicf-better-web-ui-setup)
- [BMad Test Architecture - Enterprise QA Skills Setup](/hermes/skills/catalog/bmad-test-architecture-enterprise-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep domain skills thin and let moo layer intent, shaping, and composing over them instead of copying those blocks into every skill.
- Compose moves on demand (for example /hope:compose <seed> /your-skill) rather than writing one long monolithic prompt.
- Route multi-aspect asks through compose so each skill fires as its condition arrives.
- On file-copy agents without the plugin prefix, watch for name collisions with same-named skills from other suites.
- Re-run the roundup installer to update; it replaces local edits to the installed skills.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
