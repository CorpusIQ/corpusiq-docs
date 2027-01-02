---
title: "Film Production Skills - AI Film Pipeline Setup"
description: "zhangzhangco/film-production-skills: 0.3K combined installs across 7 listings; agent skills for AI film preproduction and generation handoffs."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/zhangzhangco-film-production-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "film production", "video generation", "storyboarding"]
---

# Film Production Skills - Setup Guide

**Source:** [zhangzhangco/film-production-skills](https://www.skills.sh/zhangzhangco/film-production-skills) via skills.sh - 0.3K combined installs across 7 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 11 stars, MIT license, `main` branch, last pushed 2026-07-30, one skill per `skills/<name>/SKILL.md` with `references/`, `schemas/` and `agents/` subfolders, 56 files.
**Category:** AI film production (screenplay breakdown, story planning, asset design, shot planning, generation, review)
**Quality Tier:** 🟡 Yellow. 7 of 7 sampled skills, 3 scanners each: 19 Pass, 2 Warn, 0 Fail.

zhangzhangco/film-production-skills is a portable, provider-neutral pipeline of seven interoperable Agent Skills for end-to-end AI film production: screenplay breakdown, story planning, production asset design, shot planning, generation-ready prompt compilation, media generation execution, and editorial review and assembly.

The repository treats the handoffs between stages as explicit contracts. Every skill shares versioned request and result envelopes, stable IDs, diagnostics and lineage, so a platform can validate and resume each handoff independently. Each skill can be installed and used on its own, and the shared contract keeps them from rewriting narrative facts between stages.

## Installation

Inspect, install one skill, or install all of them:

```bash
npx skills add zhangzhangco/film-production-skills --list
npx skills add zhangzhangco/film-production-skills --skill structure-screenplay
npx skills add zhangzhangco/film-production-skills --skill '*'
```

Target a specific agent with `--agent codex` or `--agent claude-code`. The repository also ships `.codex-plugin/plugin.json` and `.claude-plugin/plugin.json` for plugin discovery, and supports a local Claude Code checkout via `claude --plugin-dir ./film-production-skills`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| structure-screenplay | 66 | Break a screenplay, treatment or scene draft into scenes, units, beats and production facts. |
| plan-camera-shots | 58 | Turn beats into shot segments with framing, movement, blocking and continuity checks. |
| design-production-assets | 51 | Define character, location and prop identities with variants and continuity locks. |
| shape-story-blueprint | 47 | Turn story evidence into a creative brief and a traceable narrative plan. |
| compile-generation-prompts | 44 | Compile story, asset and shot artifacts into provider-neutral generation requests. |
| review-and-assemble | 43 | Review takes, assemble a non-destructive timeline and run delivery checks. |
| execute-media-generation | 40 | Submit, resume and reconcile media generation jobs with cost records and lineage. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

Film generation usually fails between stages, not inside one: a screenplay breakdown renames a character, an asset prompt invents a detail, a shot plan loses spatial continuity, or a provider adapter rewrites the action. This suite makes those transitions explicit contracts, so a Hermes agent can run a long pipeline without silently corrupting the story along the way.

The traceability is the hard part to reproduce by hand. Decisions keep source, beat, shot and asset IDs; partial output and targeted retries are first-class states; and uncertainty surfaces as structured diagnostics instead of hidden assumptions. That makes the pipeline resumable and auditable.

The skills are agent instructions, not a rendering service. A Hermes agent must provide the source material and drive each stage, and the shared JSON envelopes mean a builder can validate every handoff before the next skill runs.

## Usage

| You say | What happens |
|---|---|
| "Break this screenplay into beats and production facts" | Loads structure-screenplay and produces scenes, units and beats. |
| "Plan the camera shots for this scene" | Loads plan-camera-shots and writes shot segments with continuity. |
| "Design consistent characters and locations" | Loads design-production-assets and defines stable asset identities. |
| "Compile generation prompts for this shot list" | Loads compile-generation-prompts and writes generation-ready requests. |
| "Generate the media for this package" | Loads execute-media-generation and runs the jobs with cost records. |
| "Review and assemble these takes" | Loads review-and-assemble and builds a non-destructive timeline. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/zhangzhangco/film-production-skills/main/skills/structure-screenplay/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/zhangzhangco/film-production-skills/main/skills/execute-media-generation/SKILL.md | head -8
```

After installing, confirm the skill appears in the agent's skills directory and read its SKILL.md frontmatter for trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| structure-screenplay | Pass | Pass | Warn |
| plan-camera-shots | Pass | Pass | Pass |
| design-production-assets | Pass | Pass | Pass |
| shape-story-blueprint | Pass | Pass | Pass |
| compile-generation-prompts | Pass | Pass | Warn |
| review-and-assemble | Pass | Pass | Pass |
| execute-media-generation | Pass | Pass | Pass |

The sample covers all 7 indexed listings, with 19 Pass, 2 Warn and 0 Fail across the three scanners. The two Warn cells land in structure-screenplay and compile-generation-prompts (both Snyk). The repository states it contains only instructions, schemas and local validators, with no credentials and no automatic calls to external providers.

## Limitations

- Snapshot data, verified 2027-01-01: 349 combined installs across 7 indexed listings; 11 GitHub stars; MIT; last pushed 2026-07-30. Counts drift over time.
- The skills are agent instructions, not a rendering service; they produce specifications, plans and requests but do not call generation models themselves.
- The suite is small in installs and has only 11 GitHub stars, so treat it as a young project pending your own review.
- The repository description says five skills while the README and tree list seven; the repository itself is authoritative at seven.
- Media generation still needs a separate provider with its own cost and safety policies.

## Related

- [Film Production Team Skills - AI Film Pipeline Setup](/hermes/skills/catalog/changhochien-film-production-team-skills-setup)
- [AI Storyboard - Film Storyboarding Agent Skills Setup](/hermes/skills/catalog/rainlib-ai-storyboard-setup)
- [OpenFilm - AI Video Agent for Coding Agents Setup](/hermes/skills/catalog/openfilm-setup)
- [Talking Head Skills - AI Presenter Film Setup](/hermes/skills/catalog/talking-head-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the whole pipeline with `--skill '*'` or pull single stages; the shared contract keeps them interoperable either way.
- Read `docs/contract.md` and `workflow.yaml` before wiring the pipeline into your own tooling.
- Run `python3 scripts/validate_repo.py` in a checkout to confirm the repository is internally consistent.
- Review generated provider requests before sending them; the compile step adapts parameters but does not execute them.
- Preserve request IDs and business IDs across retries so the resume path stays valid.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
