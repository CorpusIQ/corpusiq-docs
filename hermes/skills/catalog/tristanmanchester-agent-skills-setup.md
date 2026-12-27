---
title: "Tristan Manchester Agent Skills - Web and Mobile Setup"
description: "tristanmanchester/agent-skills: 7.3K combined installs across 46 listings; skills for web design, Expo and React Native, plus agent workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tristanmanchester-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "web design", "react native", "expo", "agent workflows"]
---

# Tristan Manchester Agent Skills - Setup Guide

**Source:** [tristanmanchester/agent-skills](https://www.skills.sh/tristanmanchester/agent-skills) via skills.sh - 7.3K combined installs across 46 indexed listings; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 5 stars, no LICENSE file, `main` branch, last pushed 2026-11-07, one skill per top-level folder (each a `SKILL.md` entry point with references, assets and scripts), 553 files.
**Category:** Web design, Expo and React Native development, plus task-focused agent workflows.
**Quality Tier:** 🟠 Orange. 20 of 46 sampled skills, 3 scanners each: 50 Pass, 8 Warn, 2 Fail.

tristanmanchester/agent-skills is a catalog of task-focused agent skills, each a directory with a `SKILL.md` entry point plus references, templates and scripts. The indexed listings span web design, Expo and React Native development, Reddit research, presentations, documentation and a range of API integrations. The README counts 37 active skill directories; skills.sh indexes 46 listings.

There is no blanket repository licence: licences apply per skill, and several skills ship their own LICENSE or LICENSE.txt. The top listing, designing-beautiful-websites, is a design and critique skill with reference material for accessibility, responsive layout and visual design.

## Installation

Install the set with the skills CLI, then read the entry point of each skill you plan to use:

```bash
npx skills add tristanmanchester/agent-skills
```

The README advises reading each selected skill's entry point, licence, dependencies and account requirements before use, keeping each entry point with its relative supporting files, and recording the source revision.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| designing-beautiful-websites | 2,968 | Design, implement or critique website and web-app UX/UI: structure, user flows, responsive layouts, visual systems, content and interaction states. |
| styling-nativewind-v4-expo | 441 | Configure and use the explicitly versioned NativeWind v4 styling stack in Expo apps. |
| animating-react-native-expo | 438 | Build native animations and gestures on a compatible Expo stack. |
| reddit-readonly | 432 | Read-only Reddit research: browse communities, search posts, read thread context and return source-linked findings. The current tree names this skill reddit. |
| nextjs-framer-motion-animations | 196 | Implement and debug Motion for React in Next.js: presence, layout, shared elements, scroll, reduced motion and router integration. |
| react-native-skia | 159 | Build, debug or profile React Native Skia canvases, paths, rich text, shaders, images, snapshots and animated graphics. |
| relationship-science-coach | 123 | Practical adult relationship coaching for communication, conflict, trust, dating and breakups, with safety triage. |
| track17 | 109 | Track parcels and ingest authenticated 17TRACK updates. |
| ios-simulator | 109 | Run and inspect an app on an iOS Simulator: choose a target, install and launch, capture evidence and diagnose failures. |
| auditing-appstore-readiness | 105 | Assess source, archive, runtime and store submission evidence separately for App Store readiness. |
| tracking-pettracer-location | 102 | Retrieve an authorised owner's PetTracer collar inventory, latest GPS fix or bounded location history. |
| optimising-expo-react-native-performance | 102 | Diagnose and fix measured startup, rendering, scrolling, memory, media or network regressions in Expo React Native apps. |
| extracting-mistral-ocr | 101 | Extract scanned documents or images with Mistral OCR and export page Markdown, tables, figures and annotations. |
| parallel-ai-search | 100 | Use the official Parallel CLI for selected web search, extraction, research, enrichment and monitoring workflows. |
| audit-openclaw-security | 99 | Audit an OpenClaw deployment's gateway exposure, authentication, channel access, tool permissions and secret handling. |
| ai-codebase-deep-modules | 97 | Design or refactor cohesive modules with small public contracts and enforceable dependency boundaries. |

The remaining 30 indexed listings range from 1 to 93 installs.

## Why This Matters for Hermes Agents

Web and mobile work is full of small, high-friction decisions: which layout pattern, which animation primitive, which performance fix. These skills package that craft as task-scoped instructions, so an agent applies a known recipe instead of improvising per project.

The suite is strongest on Expo and React Native: styling, animation, Skia drawing and a full performance playbook cover the most common mobile regressions. The design and critique skills give an agent a repeatable standard for accessibility, responsive layout and visual systems rather than a one-off opinion.

Several listings are deliberately narrow and safe by design: read-only Reddit research, an explicit iOS Simulator runner, and OCR that refuses to send ordinary PDFs to a paid service when embedded text is enough. For builders who want their agents to stay within explicit bounds, those guardrails matter.

## Usage

| You say | What happens |
|---|---|
| "Design a landing page for my product" | Loads designing-beautiful-websites for structure, layout, visual system and interaction states. |
| "Animate my Expo screen" | Loads animating-react-native-expo, or react-native-skia when custom drawing is needed. |
| "What does Reddit say about this niche?" | Loads reddit-readonly for browse, search and source-linked findings, with no posting or voting. |
| "Check my app before App Store submission" | Loads auditing-appstore-readiness to assess source, archive, runtime and store evidence. |
| "My Expo app scrolls slowly" | Loads optimising-expo-react-native-performance against a measured baseline. |
| "Extract text from this scanned contract" | Loads extracting-mistral-ocr and exports page Markdown, tables and annotations. |
| "Split this module so an agent can edit it" | Loads ai-codebase-deep-modules for cohesive modules with enforceable boundaries. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/tristanmanchester/agent-skills/main/designing-beautiful-websites/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/tristanmanchester/agent-skills/main/ai-codebase-deep-modules/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| designing-beautiful-websites | Pass | Pass | Pass |
| styling-nativewind-v4-expo | Pass | Pass | Pass |
| animating-react-native-expo | Pass | Pass | Pass |
| reddit-readonly | Fail | Pass | Warn |
| nextjs-framer-motion-animations | Pass | Pass | Pass |
| react-native-skia | Pass | Pass | Pass |
| relationship-science-coach | Pass | Pass | Pass |
| track17 | Pass | Pass | Warn |
| ios-simulator | Pass | Pass | Pass |
| auditing-appstore-readiness | Pass | Pass | Pass |
| tracking-pettracer-location | Pass | Pass | Pass |
| optimising-expo-react-native-performance | Pass | Pass | Pass |
| extracting-mistral-ocr | Pass | Pass | Warn |
| parallel-ai-search | Fail | Pass | Warn |
| audit-openclaw-security | Warn | Pass | Pass |
| ai-codebase-deep-modules | Pass | Pass | Pass |
| assemblyai-transcribe | Pass | Pass | Warn |
| nature-article-writer | Warn | Pass | Pass |
| generating-novel-ideas | Pass | Pass | Pass |
| fabric-api | Pass | Pass | Warn |

The sample covers 20 of 46 indexed listings, with 50 Pass, 8 Warn and 2 Fail across the three scanners. The two Fail verdicts are Gen Agent Trust Hub results on reddit-readonly and parallel-ai-search; the eight Warns split between Gen Agent Trust Hub (audit-openclaw-security, nature-article-writer) and Snyk (track17, extracting-mistral-ocr, parallel-ai-search, assemblyai-transcribe, fabric-api, reddit-readonly). The other 26 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-27: 7,340 combined installs across 46 indexed listings; 5 GitHub stars; no LICENSE file; last pushed 2026-11-07. Counts drift over time.
- Only 20 of the 46 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- The README counts 37 active skill directories while skills.sh indexes 46 listings, so the exact catalog size differs by source.
- The install index lists reddit-readonly and reddit as separate entries, but the current tree has a single reddit directory; reddit-readonly carries an install count with no matching directory in the tree.
- There is no blanket repository licence; licences apply per skill, and the instructions do not install dependencies or authorise live mutations.

## Related

- [Expo Skills - React Native App Development Suite](/hermes/skills/catalog/expo-skills-setup)
- [React Native Community Skills - Upgrade and Strict API Setup](/hermes/skills/catalog/react-native-community-skills-setup)
- [Reddit Research Skills - Market Research Setup Guide](/hermes/skills/catalog/reddit-research-skills-setup)
- [Framer Motion Skills - React Animation Suite Setup](/hermes/skills/catalog/framer-motion-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the full set, then read only the entry points your current job needs; each skill is self-contained with its own references.
- Ask for the outcome, not the skill name, and let the agent pick from the skill descriptions.
- Keep one skill's changes in one PR if you contribute back; catalogue and maintenance changes go in a separate PR.
- Record the source revision when you install, so a later skills.sh update is easy to diff against.
- Prefer the read-only skills (Reddit research, simulator, OCR) for bounded tasks that should not mutate anything.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
