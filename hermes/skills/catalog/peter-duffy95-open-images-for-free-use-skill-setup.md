---
title: "Open Images for Free Use - Licensed Image Sourcing Setup"
description: "peter-duffy95/open-images-for-free-use-skill: 1.4K installs; finds pre-vetted images and verifies each license before returning a URL."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/peter-duffy95-open-images-for-free-use-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "images", "licensing", "creative commons"]
---

# Open Images for Free Use - Setup Guide

**Source:** [peter-duffy95/open-images-for-free-use-skill](https://www.skills.sh/peter-duffy95/open-images-for-free-use-skill) via skills.sh - 1.4K combined installs across 1 indexed listing; first seen Dec 15, 2026 (morning sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-06-05, the SKILL.md at the repo root with a bundled index.json and a licenses/ directory
**Category:** Licensed image sourcing
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

`peter-duffy95/open-images-for-free-use-skill` is a single-skill repo that sources images an agent can use without worrying about licensing. The skill pulls from a bundled, pre-vetted catalog, fetches each image from a pinned commit, and confirms its license from the image's own embedded metadata before returning a URL.

The single indexed listing carries 1,387 installs. There is no README, so the root SKILL.md is the actual skill content. Its safety argument rests on two choices: the catalog ships inside the skill rather than being fetched, and the only runtime-fetched value is a license identifier allow-listed against eight known IDs, so no third-party free text can enter context.

## Installation

There is no README install block. Install through the generic skills.sh CLI:

```bash
npx skills add peter-duffy95/open-images-for-free-use-skill
```

The skill is self-contained: it bundles an index.json catalog, a licenses/ directory with eight license files, and its verification script. Run it from the skill's own directory so the relative ./licenses/ path resolves.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| open-images-for-free-use | 1,387 | Find pre-vetted images for any use case and verify each image's license from its embedded metadata before returning a URL. |

No indexed listings fall below the threshold; all 1 appear above.

## Why This Matters for Hermes Agents

For any agent that generates UI, blog posts, presentations or marketing assets, image sourcing is a place where a wrong guess is expensive: a misattributed or non-commercial image can be a legal problem. This skill makes the license check part of the pipeline instead of an afterthought.

Its design is a useful template for safety-conscious skills: the catalog is reviewed content shipped inside the skill, fetches are pinned to an immutable commit SHA, and the only value extracted from fetched bytes is a license identifier matched against a fixed allow-list before it is ever used as a filename. That structure is why the skill argues no third-party free text reaches context at runtime.

The bundled license set spans the Creative Commons family (CC0, CC-BY, CC-BY-SA, CC-BY-NC, CC-BY-NC-SA, CC-BY-NC-ND, CC-BY-ND) plus GFDL, and the skill walks through the commercial-use, derivative and attribution implications of each before returning a URL.

## Usage

| You say | What happens |
|---|---|
| "Find me an image for this blog post" | The skill reads the local catalog and picks the entry that best matches the intended use. |
| "Is this image safe for a commercial project?" | The skill resolves the license and flags NC (non-commercial) and ND (no-derivatives) terms. |
| "Get a photo for a UI hero" | The skill picks from the catalog, fetches the pinned image and verifies its license before returning the URL. |
| "What attribution does this image need?" | The skill reads the resolved license file and communicates any required credit. |

## Verification

Probe the skill before installing. The root SKILL.md and the bundled index.json both return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/peter-duffy95/open-images-for-free-use-skill/main/SKILL.md | head -40
curl -fsSL https://raw.githubusercontent.com/peter-duffy95/open-images-for-free-use-skill/main/index.json | head -20
```

The repo has only ten files: the root SKILL.md, index.json, and a licenses/ directory holding eight license files. The images themselves are fetched at runtime from a separate free-use-images repo, pinned to commit e40900d.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| open-images-for-free-use | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings. The single skill passes all three scanners, so there are no flags in the sample.

## Limitations

- Snapshot data, verified 2026-12-15: 1,387 combined installs across 1 indexed listing; 0 GitHub stars; no LICENSE file; last pushed 2026-06-05. Counts drift over time.
- There is no README and no LICENSE file, so the repo's own licensing is unstated even though the skill's job is license checking.
- The image catalog is fixed at the pinned SHA e40900d; adding images requires bumping the SHA and re-reviewing the new catalog and licenses.
- The repo has not been pushed since 2026-06-05, so the catalog will not grow without a maintainer update.
- License terms carry obligations (attribution, share-alike, non-commercial, no-derivatives) that the user must honor after the URL is returned.

## Related

- [Krea AI Skills - Image and Video Generation Setup](/hermes/skills/catalog/krea-ai-skills-setup)
- [Steroids OpenAI Image Gen - Hermes Plugin Setup Guide](/hermes/skills/catalog/steroids-openai-image-gen-setup)
- [Social Media Image Sizes - Check and Resize Setup](/hermes/skills/catalog/social-media-image-sizes-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the verification block from the skill's own directory so the relative ./licenses/ path resolves regardless of install location.
- Treat the catalog as a suggestion only; the license verdict comes from the image metadata, not the catalog entry.
- Check NC and ND terms before using an image in a commercial or edited context, and note any attribution requirement.
- If the catalog has no good fit, the skill picks the closest match and flags it as approximate.
- When bumping the pinned SHA to add images, re-ship the matching index.json and re-review the new licenses.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
