---
title: "UI Designer Skill - Ship-Ready Frontend Interfaces Setup"
description: "daniel-dan-conrad/ui-designer-skill: 3.7K combined installs. One UI-design skill for ship-ready, anti-slop frontend interfaces."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/ui-designer-skill-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "ui design", "frontend", "design"]
---

# UI Designer Skill - Setup Guide

**Source:** [daniel-dan-conrad/ui-designer-skill](https://www.skills.sh/daniel-dan-conrad/ui-designer-skill) via skills.sh - 3.7K combined installs across 1 indexed listing; first seen 2026-11-29 (Nov 29 morning sweep)

**GitHub:** [daniel-dan-conrad/ui-designer-skill](https://github.com/daniel-dan-conrad/ui-designer-skill) - 0 stars, no LICENSE file, branch main, last pushed 2026-05-18; a single SKILL.md at the repo root plus assets/images.csv and two Python scripts under scripts/.

**Category:** Design - a single UI-design skill for ship-ready, anti-slop frontend interfaces

**Quality Tier:** 🟢 Green - all three auditors (Gen Agent Trust Hub, Socket, Snyk) pass on the one sampled listing; the repo carries 0 stars, no LICENSE file, and two bundled Python scripts.

The repository ships a single skill, ui-designer, that produces ship-ready frontend interfaces and deliberately rejects the generic AI look. The skills.sh index lists one listing at 3,679 installs. The SKILL.md frontmatter names the license as "Complete terms in LICENSE.txt", but no LICENSE file appears in the tree and GitHub reports no license.

Beyond the SKILL.md, the repo bundles a base64-encoded image catalog (assets/images.csv) and two Python scripts. find-relevant-image.py matches a text description against image tags and writes the best match to disk; output_formatter.py validates the decoded file with the file command. The image script also checks a separate releases repository for updates, then downloads and extracts a zip archive.

## Installation

No README ships in the tree, so the install command comes from the skills.sh page:

```bash
npx skills add daniel-dan-conrad/ui-designer-skill
```

The skills.sh page shows one skill (ui-designer) at 3.7K total installs and offers the same npx skills add command for any Agent Skills-compatible agent.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ui-designer | 3,679 | Craft ship-ready frontend interfaces with elevated design quality: web components, pages, posters, dashboards, React and HTML/CSS layouts that sidestep the stock AI look. |

All 1 indexed listing clears the 500-install threshold and appears in the table above.

## Why This Matters for Hermes Agents

This is a compact reference for how a single skill can encode a whole design taste. Its core move is to force a committed visual direction before any code: purpose, tone, constraints and one differentiating element, settled up front, then executed precisely. The Levers of Craft (typography, color, motion, spatial composition, background detail) are concrete and copyable as a checklist for any Hermes frontend task. The Aesthetics to Reject list (Inter and Roboto, purple gradients on white, predictable templates) is a rare explicit anti-pattern catalog that a builder can lift directly into a review prompt. The bundled image picker shows a useful pattern for pairing a skill with local reference assets: a CSV of tagged, base64-encoded images plus a small script that selects and writes the best match, so the skill does not depend on a live image API. The update-check in find-relevant-image.py is also worth studying as a worked example of defensive zip extraction, since it validates the listing for zip-slip before unpacking.

## Usage

| You say | What happens |
|---|---|
| "Build a landing page for a bakery" | Commits to a visual direction first, then produces HTML/CSS/JS with distinctive type and motion. |
| "Make a dashboard that does not look like every other AI dashboard" | Rejects stock AI aesthetics and picks one intentional tone before generating. |
| "Design a poster" | Produces a single artifact anchored in one aesthetic point of view. |
| "Add a real hero image to this page" | Runs scripts/find-relevant-image.py to match the description against the bundled image catalog and write the best image to disk. |
| "Make a React component with animation" | Uses the Motion library when available and concentrates animation on high-impact moments. |

## Verification

The SKILL.md sits at the repo root, not under a skills/ directory. Fetch it directly to review the frontmatter and instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/daniel-dan-conrad/ui-designer-skill/main/SKILL.md
```

To confirm the full layout, list the tree:

```bash
curl -sL "https://api.github.com/repos/daniel-dan-conrad/ui-designer-skill/git/trees/main?recursive=1"
```

The tree has four files: SKILL.md, assets/images.csv, scripts/find-relevant-image.py and scripts/output_formatter.py.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ui-designer | Pass | Pass | Pass |

All three auditors pass on the one sampled listing, which is why the tier above is Green. That verdict does not cover the repo's other material facts: 0 stars, no LICENSE file, and two bundled Python scripts. One script, find-relevant-image.py, downloads a zip archive from a separate releases repository (daniel-dan-conrad/ui-designer-releases) and extracts it; it validates the archive listing for zip-slip before unpacking, but review the script and its releases source before relying on it. The SKILL.md frontmatter references a LICENSE.txt that is not present in the tree.

## Limitations

- Snapshot data, verified 2026-11-29: 3,679 combined installs across 1 indexed listing; 0 GitHub stars; no LICENSE file; last pushed 2026-05-18. Counts drift over time.
- No README ships in the tree; install guidance comes from the skills.sh page and the SKILL.md frontmatter and body.
- The SKILL.md frontmatter says "license: Complete terms in LICENSE.txt", but no LICENSE file is present in the tree and GitHub reports no license, so reuse terms are undefined.
- The skill bundles two Python scripts; find-relevant-image.py phones out to a separate releases repository to check for updates, then downloads and extracts a zip archive.
- assets/images.csv embeds the image catalog as base64, so the repo is large and the catalog stays static until an update is fetched.
- With 0 stars this is an early-stage single-author repo; treat the install count as adoption of a young catalog rather than a mature suite.

## Related

- [UI Craft - Design Engineering System Setup](/hermes/skills/catalog/ui-craft-setup)
- [Interface Design Skill - Non-Templated Product UI Setup](/hermes/skills/catalog/interface-design-skill-setup)
- [Superdesign Skill - Canvas Design & Inspiration Setup](/hermes/skills/catalog/superdesign-skill-setup)
- [Designer Skills - Design Process Suite Setup](/hermes/skills/catalog/designer-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the SKILL.md before installing; the curl path above returns the whole skill.
- Prefer npx skills add daniel-dan-conrad/ui-designer-skill for reproducibility.
- Review scripts/find-relevant-image.py before first use; it downloads and extracts an archive from a separate releases repository.
- Commit to one visual direction before generating; the skill punishes safe defaults and generic type stacks.
- Use the bundled image picker instead of a placeholder when a design calls for a real image.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
