---
title: "Pixel Point Animate Text - Text Animation Catalog Setup"
description: "pixel-point/animate-text: 3.0K combined installs across 5 indexed listings, a curated text animation catalog with exact JSON specs and named effects."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pixel-point-animate-text-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "text animation", "motion", "animation", "frontend"]
---

# Pixel Point Animate Text - Setup Guide

**Source:** [pixel-point/animate-text](https://www.skills.sh/pixel-point/animate-text) via skills.sh - 3.0K combined installs across 5 indexed listings; first seen Dec 3, 2026 (Dec 3, 2026 morning sweep)

**GitHub:** [pixel-point/animate-text](https://github.com/pixel-point/animate-text), 152 stars, no LICENSE file, branch main, last pushed 2026-04-24, not archived. The animate-text skill ships under skills/; four additional skills live under .agents/skills/.

**Category:** Frontend motion - a curated text animation catalog with exact JSON specs that agents can translate into WAAPI, Motion, Framer Motion, GSAP, CSS, Lottie, or Rive

**Quality Tier:** 🟠 Orange. 5 of 5 skills sampled: 15 Pass, 0 Warn, 0 Fail verdicts across all three scanners, but the repository ships no LICENSE file, so reuse terms are unstated.

Pixel Point's animate-text is a curated catalog of text animation effects with exact JSON specs. Each effect (soft blur in, typewriter, shared axis, line reveal, stagger, crossfade, kinetic builds, and more) is described as a machine-readable spec that an agent can pick or translate into a target animation stack. The flagship animate-text skill drives this, and it is generated from the catalog/text-animations/ source of truth in the same repository.

The four smaller listings (tailwind-design-system, vitest, next-best-practices, and git-commit) are vendored skills committed under .agents/skills/ and tracked in skills-lock.json. They are indexed separately on skills.sh but are not the focus of this repository, which is a Next.js site and skill generator built around the animation catalog.

## Installation

Install the flagship skill from skills.sh:

```bash
npx skills add pixel-point/animate-text --skill animate-text
```

The README writes this install form generically as npx skills add <owner>/<repo> --skill animate-text; the owner/repo for this repository is pixel-point/animate-text. The catalog is generated: edit catalog/text-animations/ by hand, then rebuild the skill with pnpm generate:animate-text-skill. The four vendored skills under .agents/skills/ are copied from other repositories (see skills-lock.json) rather than installed from this repo.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| animate-text | 2,878 | Pick or translate named text effects into WAAPI, Motion, Framer Motion, GSAP, CSS, Lottie, or Rive |
| tailwind-design-system | 26 | Build scalable design systems with Tailwind CSS v4, design tokens, and component libraries |
| vitest | 23 | Apply Vitest testing patterns for setup, async testing, mocking, and snapshots |
| next-best-practices | 22 | Follow Next.js conventions for file layout, RSC boundaries, data patterns, and error handling |
| git-commit | 22 | Commit changes with conventional commit analysis, staging, and message generation |

All 5 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

The flagship skill is a good model for giving an agent a spec-first, stack-agnostic catalog instead of hard-coded animation code. Each effect lives as a JSON spec, so the agent can translate the same named effect (a typewriter or shared-axis reveal, for example) into WAAPI, Framer Motion, GSAP, CSS, or Lottie depending on the project. Keeping the catalog machine-readable means the agent can enumerate, search, and validate effects with the bundled helper scripts (find-spec, get-spec, list-specs) rather than guessing from prose. The generator pattern is also worth copying: the installable skill and the site's generated data both come from one catalog/ source of truth, with a validation step to keep them in sync. For Hermes builders, this is a clean separation of curation (the JSON specs) from rendering (the per-stack runtimes). The four vendored skills under .agents/skills/ show how a project can carry a small toolbox of borrowed skills alongside its own flagship skill.

## Usage

| You say | What happens |
|---|---|
| "Pick a text reveal effect for my hero heading" | /animate-text lists named effects and returns the JSON spec for the one you choose |
| "Translate a typewriter effect to Framer Motion" | /animate-text maps the typewriter spec onto Framer Motion properties |
| "What text animations do I have available" | The bundled list-specs script enumerates every effect in the catalog |
| "Give me the spec for a shared axis transition" | The get-spec script returns the shared-axis-x or shared-axis-y JSON spec |
| "Validate my animation catalog changes" | pnpm validate:animate-text-catalog checks the canonical inputs and generated outputs |
| "Write me a Vitest test" | /vitest applies setup, async, mocking, and snapshot patterns to the test |
| "Commit my changes" | /git-commit analyzes the diff, stages logically, and generates a conventional commit message |

## Verification

After install, confirm the skill registered:

```bash
npx skills list
```

Review the flagship SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/pixel-point/animate-text/main/skills/animate-text/SKILL.md
```

The vendored skills live in a separate directory, so review them there:

```bash
curl -sL https://raw.githubusercontent.com/pixel-point/animate-text/main/.agents/skills/vitest/SKILL.md
```

Both raw paths above return 200 on the main branch.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-03) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| animate-text | Pass | Pass | Pass |
| tailwind-design-system | Pass | Pass | Pass |
| vitest | Pass | Pass | Pass |
| next-best-practices | Pass | Pass | Pass |
| git-commit | Pass | Pass | Pass |

Across the 5 sampled skills there are 15 Pass cells and no Warn or Fail cells, but the repository ships no LICENSE file, so treat it as source-available rather than under a standard open source license.

## Limitations

- Snapshot data, verified 2026-12-03: 2,971 combined installs across 5 indexed listings; 152 GitHub stars; no LICENSE file; last pushed 2026-04-24. Counts drift over time.
- The repository ships no LICENSE file, so reuse terms are unstated; treat the code as source-available rather than under a standard open source license.
- The four non-animate-text listings are vendored skills from other repositories (git-commit from awesome-copilot, next-best-practices from vercel-labs/next-skills, tailwind-design-system from wshobson/agents, vitest from pproenca/dot-skills), committed under .agents/skills/ and tracked in skills-lock.json.
- The animate-text skill and the site's generated data are downstream outputs; edit catalog/text-animations/ and regenerate rather than hand-editing skills/animate-text/.
- The repository has not been pushed since 2026-04-24, several months before this sweep, so the catalog is unlikely to gain new effects quickly.

## Related

- [Framer Motion Skills - React Animation Suite Setup](/hermes/skills/catalog/framer-motion-skills-setup)
- [GSAP Skills - GreenSock Animation Platform Setup](/hermes/skills/catalog/greensock-gsap-skills-setup)
- [Awwwards Animations - Web Animation Skill Setup](/hermes/skills/catalog/awwwards-animations-setup)
- [Text-to-Lottie - Animation Generation Setup](/hermes/skills/catalog/text-to-lottie-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Edit catalog/text-animations/ only, then run pnpm generate:animate-text-skill and pnpm validate:animate-text-catalog to rebuild the skill.
- Use the bundled helper scripts (list-specs, get-spec, find-spec) to enumerate and fetch effect specs instead of opening JSON files by hand.
- Pick an effect by name first, then translate it; the spec is stack-agnostic, so the same name works across WAAPI, Motion, GSAP, CSS, and Lottie.
- Treat the four .agents/skills/ entries as borrowed toolbox skills; check their source repos in skills-lock.json before assuming they are maintained here.
- Review the skill's references/ (selection-guide, implementation-notes, catalog) for guidance beyond the raw specs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
