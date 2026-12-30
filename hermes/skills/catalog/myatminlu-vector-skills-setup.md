---
title: "Vector Skills - Design and NestJS Agent Suite Setup"
description: "myatminlu/vector-skills: 0.3K combined installs across 15 listings; design, mobile, NestJS and engineering-workflow agent skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/myatminlu-vector-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "nestjs", "ui ux", "react native", "video"]
---

# Vector Skills - Setup Guide

**Source:** [myatminlu/vector-skills](https://www.skills.sh/myatminlu/vector-skills) via skills.sh - 0.3K combined installs across 15 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 21 stars, MIT license, `main` branch, last pushed 2026-12-29, one skill per folder under `skills/<name>/SKILL.md` with references, scripts and evals, 689 files.
**Category:** Design, mobile and backend engineering (UI/UX, motion, video, React Native, NestJS, code workflow)
**Quality Tier:** 🟠 Orange. 15 of 15 sampled skills, 3 scanners each: 30 Pass, 10 Warn, 5 Fail.

myatminlu/vector-skills is a personal collection of agent skills distilled from day-to-day engineering work, spanning UI/UX design and audits, graphic and motion design, video making and editing, a React Native and Expo app builder, store submission, NestJS backend guidelines, and engineering workflows for implementing, debugging, reviewing and refactoring. The anchor skill, nestjs-dev-guidelines, is the most-installed by a wide margin.

The suite is unusually evidence-driven: it ships 185 built-in evals across all 15 skills, a weekly Expo SDK canary, and blind-comparison benchmarks where the same requests were answered with and without each skill. Most skills carry their own Node scripts with no npm packages that check the work, and nothing is uploaded anywhere.

## Installation

```bash
npx skills add myatminlu/vector-skills
npx skills add myatminlu/vector-skills --skill ui-ux-audit
npx skills add myatminlu/vector-skills --skill '*' -a claude-code -y
```

Skills also install through plugin marketplaces (Claude Code `/plugin marketplace add myatminlu/vector-skills`, Codex `codex plugin marketplace add myatminlu/vector-skills`), a standalone Expo starter CLI, and a manual symlink.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| nestjs-dev-guidelines | 116 | Production-grade NestJS standards for services, APIs, auth, multi-tenancy and observability. |
| code-implementation | 35 | Architect-grade workflow for features and refactors; read real code, verify end to end. |
| bug-fixing | 34 | Disciplined defect workflow from reproduce to root cause, minimal fix and clone hunt. |
| code-quality-check | 33 | Read-only, severity-ranked code review with a scorecard and ship verdict. |
| codebase-audit | 31 | Forensic whole-codebase audit and staged refactor plan. |
| project-structure-refactoring | 28 | Cross-language folder and module layout with safe staged moves and git mv history. |
| react-native-expo-app-builder | 5 | Build a production React Native app with Expo from a design and an API. |
| decision-making | 5 | Careful, auditable decision making on someone's behalf with confidence and tripwires. |
| app-store-play-store-submission | 5 | Get an Expo or React Native app approved and fix store rejections. |
| ui-ux-designer | 4 | Design app flows and UI to a clickable prototype plus design tokens. |
| graphic-design | 4 | Design still artwork from brief to checked files, logos to store screenshots. |
| video-editing | 3 | Edit real footage into a finished cut with captions and translated subtitles. |
| motion-design | 3 | Build animation from scratch, logo stings to interface motion. |
| ui-ux-audit | 2 | Audit UX and UI without changing the product, to a report that gets fixed. |
| video-maker | 1 | Make a whole video on a subject from nothing, with sources, voice-over and scenes. |

No indexed listings fall below the table cutoff; all 15 appear above.

## Why This Matters for Hermes Agents

This is a broad toolkit where each skill teaches a domain once, so a Hermes agent does not have to be re-explained the rules every session. The engineering-workflow skills (code-implementation, bug-fixing, code-quality-check, codebase-audit, project-structure-refactoring) form a clean division of labor: implementation, defects, review, whole-codebase audit, and structural moves, each handing off to the right neighbor.

For builders shipping mobile or media work, the design and video skills carry their own checkers: scripts measure contrast, tap targets, reflow and WCAG 2.2 AA, and a page of ffmpeg commands flags the ones that finish without error but are still wrong. The suite is explicit that its scripts use plain Node and the browser already installed, and upload nothing.

The NestJS skill is the standout for backend work, evaluated statically against production microservices at roughly 94 percent feature readiness versus 57 percent for a generic baseline. The suite's blind benchmarks are honest about limits, recording cases where the skill did not win.

## Usage

| You say | What happens |
|---|---|
| "Build my React Native app from this design" | Loads react-native-expo-app-builder and scaffolds on the latest Expo SDK. |
| "Fix this bug in my codebase" | Loads bug-fixing and runs the reproduce to root-cause workflow. |
| "Review this PR" | Loads code-quality-check and returns severity-ranked findings and a verdict. |
| "Audit my whole codebase" | Loads codebase-audit and maps duplicated logic and band-aids. |
| "Design an app screen" | Loads ui-ux-designer and produces a clickable prototype plus tokens. |
| "Why did my app get rejected" | Loads app-store-play-store-submission and runs the rejection protocol. |
| "Make a short explainer video" | Loads video-maker and builds it from facts to finished film. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/myatminlu/vector-skills/main/skills/nestjs-dev-guidelines/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| nestjs-dev-guidelines | Pass | Pass | Warn |
| code-implementation | Pass | Pass | Warn |
| bug-fixing | Pass | Pass | Pass |
| code-quality-check | Pass | Pass | Fail |
| codebase-audit | Pass | Pass | Fail |
| project-structure-refactoring | Pass | Pass | Warn |
| react-native-expo-app-builder | Pass | Warn | Fail |
| decision-making | Pass | Pass | Warn |
| app-store-play-store-submission | Pass | Pass | Pass |
| ui-ux-designer | Pass | Pass | Pass |
| graphic-design | Pass | Pass | Warn |
| video-editing | Pass | Pass | Warn |
| motion-design | Pass | Pass | Warn |
| ui-ux-audit | Pass | Pass | Fail |
| video-maker | Fail | Warn | Warn |

The sample covers all 15 indexed listings, with 30 Pass, 10 Warn and 5 Fail across the three scanners. The five Fail cells land on code-quality-check, codebase-audit, ui-ux-audit and react-native-expo-app-builder (all Snyk) and video-maker (Gen Agent Trust Hub).

## Limitations

- Snapshot data, verified 2026-12-29: 309 combined installs across 15 indexed listings; 21 GitHub stars; MIT; last pushed 2026-12-29. Counts drift over time.
- The design and media skills need Node 20 or newer and the already-installed Chrome, Edge, Brave or Chromium; recordings, motion and video also need ffmpeg.
- video-maker also needs Python 3.10 and fetches three.js, Python packages and open fonts when it is set up; a synthetic voice sends text to Microsoft or Google.
- The suite's own benchmarks show the skills do not always win blind comparisons, and quality judgments remain a human task.
- nestjs-dev-guidelines covers NestJS and Nest-style TypeScript, not plain Express, Fastify, Hono or Koa.

## Related

- [NestJS Agent Skills - Nest Framework Agent Setup](/hermes/skills/catalog/nestjs-agent-skills-setup)
- [NestJS Best Practices - 40-Rule Agent Skill Setup Guide](/hermes/skills/catalog/agent-nestjs-skills-setup)
- [NestJS Skills - Seven Agent Skills for NestJS Setup](/hermes/skills/catalog/amirtaherkhani-nestjs-skills-setup)
- [Agent Skills Standard - Coding Standards Suite Setup](/hermes/skills/catalog/hoangnguyen0403-agent-skills-standard-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill`; the collection is large and a short list routes faster.
- Ask for the result, not the skill name; each SKILL.md description is written so the agent triggers it reliably.
- Run the per-skill evals (skills/<skill>/evals/scripts/grade.py) to check the skill is working as intended.
- Use the store-submission skill the moment a rejection appears, not just before release.
- For NestJS work, verify volatile versions and APIs against the official docs and the repository.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
