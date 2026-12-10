---
title: "Liuchiawei Agent Skills - Frontend and 3D Craft Setup"
description: "liuchiawei/agent-skills on skills.sh: 2.3K combined installs across 40 listings; frontend, 3D and design skills for React, Next.js and Three.js."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/liuchiawei-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-10"
tags: ["hermes skill", "agent skill", "skill setup", "react", "nextjs", "threejs", "frontend"]
---

# Liuchiawei Agent Skills - Setup Guide

**Source:** [liuchiawei/agent-skills](https://www.skills.sh/liuchiawei/agent-skills) via skills.sh - 2.3K combined installs across 40 indexed listings; surfaced in the December 10, 2026 sweep

**GitHub:** [liuchiawei/agent-skills](https://github.com/liuchiawei/agent-skills), 3 stars, no LICENSE file, branch main, last pushed 2026-02-17, not archived. Skills live under skills/<category>/<name>/SKILL.md across 3d, frontend, design, refactor, review, content, backend, analytics, debug and mobile categories.

**Category:** Frontend, 3D, design and code-quality skills for React, Next.js and Three.js agents.

**Quality Tier:** 🟠 Community. ui-ux-pro-max carries a Fail in the sampled verdicts, and the repo has no LICENSE file.

liuchiawei/agent-skills is a curated collection of agent skills aimed at frontend craft, 3D and real-time work, code quality and design intelligence. The README frames it as a set of Markdown skill bundles that teach an agent domain-specific know-how, with metadata and trigger conditions that Cursor loads automatically.

The collection is organized by theme: frontend skills for React, Next.js, Tailwind and i18n, 3D skills for Three.js, React Three Fiber, MediaPipe and WebGL, design skills for UI/UX, mobile and scroll-driven experiences, plus refactoring, code review, backend, analytics and debugging groups. The README ships in English, Simplified Chinese and Japanese, and several skills carry reference files and rules alongside their SKILL.md.

## Installation

The README documents a manual install path:

```bash
git clone https://github.com/liuchiawei/agent-skills
```

Then copy or symlink the skills/ folder into your project's .cursor/skills/, or put the repo under ~/.cursor/skills/ for global use. To install through skills.sh, use the generic skills.sh installer form:

```bash
npx skills add liuchiawei/agent-skills --all -g
```

Or add selected skills only:

```bash
npx skills add liuchiawei/agent-skills --skill next-intl-app-router -g
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| next-intl-app-router | 636 | Configuring and using next-intl for the Next.js App Router with locale-based routing, middleware and message files. |

The remaining 39 indexed listings range from 32 to 91 installs.

## Why This Matters for Hermes Agents

The collection spans the full frontend stack, so an agent can move from a React component to a Three.js scene to a code review without leaving one skill set. The 3D group covers Three.js, React Three Fiber, Google 3D Tiles and MediaPipe, which gives an agent concrete references for real-time and body-tracking work that most general coding guidance lacks. The design group is opinionated, with a UI/UX skill that carries style, palette, typography and stack data files, and a scroll-experience skill tuned for cinematic storytelling. The code-quality and review groups pair clean-code and refactoring skills with checklist-driven review skills, so the collection doubles as a self-review loop. The caveat is packaging: the repo is small and unmaintained by the metrics (3 stars, last pushed early 2026), so treat the guidance as reference material rather than a supported product.

## Usage

| You say | What happens |
|---|---|
| Add i18n to my Next.js app | next-intl-app-router loads locale routing, middleware and message-file guidance. |
| Build a 3D product configurator | 3d-web-experience and threejs-skills load Three.js and React Three Fiber patterns. |
| Track hand gestures in the browser | mediapipe-usage loads the MediaPipe Pose Landmarker setup and landmark indices. |
| Design a landing page | ui-ux-pro-max loads styles, palettes, typography and stack-specific guidance. |
| Review my UI for accessibility | web-design-guidelines runs a Web Interface Guidelines compliance check. |
| Refactor this component | clean-code and code-refactoring-refactor-clean load the refactoring playbook. |
| Review my pull request | code-reviewer and code-review-checklist load the review checklist. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/liuchiawei/agent-skills/main/skills/frontend/next-intl-app-router/SKILL.md | head -20
```

The SKILL.md fetch returned HTTP 200. After a manual install, confirm the skills landed with:

```bash
ls ~/.cursor/skills/skills
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-10) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| next-intl-app-router | Pass | Pass | Pass |
| mediapipe-usage | Pass | Pass | Pass |
| 3d-web-experience | Pass | Pass | Pass |
| frontend-developer | Pass | Pass | Pass |
| scroll-experience | Pass | Pass | Pass |
| threejs-skills | Pass | Pass | Pass |
| ui-ux-pro-max | Fail | Pass | Pass |
| frontend-patterns | Pass | Pass | Pass |
| web-design-guidelines | Pass | Pass | Pass |
| react-ui-patterns | Pass | Pass | Pass |

All 10 sampled listings carry real verdicts; ui-ux-pro-max is the only sampled skill with a Fail (Gen Agent Trust Hub). 10 of 40 listings sampled.

## Limitations

- Snapshot data, verified 2026-12-10: 2,256 combined installs across 40 indexed listings; 3 GitHub stars; no LICENSE file; last pushed 2026-02-17. Counts drift over time.
- The repo has no root LICENSE file; the README notes that skills may carry their own licenses, such as MIT for Vercel-derived content.
- ui-ux-pro-max carries a Fail from the Gen Agent Trust Hub in the sampled verdicts, so review it before unattended use.
- One dominant listing, next-intl-app-router at 636 installs, outweighs the rest of the collection, where installs range from 32 to 91.
- The README install path is manual (copy or symlink the skills/ folder into .cursor/skills/), so skills.sh installation uses the generic npx form.

## Related

- [Open 3D Skills - 3D and Animated Website Skills Setup](/hermes/skills/catalog/open-3d-skills-setup)
- [Three.js Awesome Graphics - Procedural Rendering Setup](/hermes/skills/catalog/threejs-awesome-graphics-setup)
- [Frontend Design - Dark-First UI Aesthetic Skill](/hermes/skills/catalog/frontend-design-setup)
- [Lingui Skills - i18n Workflows for JavaScript Agents](/hermes/skills/catalog/lingui-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load next-intl-app-router first if your project uses the App Router with locale routing; it is the highest-traffic skill in the set.
- Pair threejs-skills with 3d-web-experience for scene building plus overall 3D direction.
- Treat ui-ux-pro-max as the design routing gate, but review its Fail verdict before relying on it.
- The review skills are checklist-driven, so load code-review-checklist when you want a fixed pass over a PR.
- Pin or vendor the skills you depend on; the repo is not actively maintained.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
