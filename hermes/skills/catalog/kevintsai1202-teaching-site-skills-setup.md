---
title: "Kevintsai1202 Teaching Site Skills - Course Site Setup"
description: "kevintsai1202/teaching-site-skills: 0.8K combined installs across 11 listings; a pipeline of 11 skills for building interactive teaching sites end to end."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kevintsai1202-teaching-site-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "teaching site", "course site", "spa", "ebook"]
---

# Kevintsai1202 Teaching Site Skills - Setup Guide

**Source:** [kevintsai1202/teaching-site-skills](https://www.skills.sh/kevintsai1202/teaching-site-skills) via skills.sh - 0.8K combined installs across 11 indexed listings; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 54 stars, MIT license, `main` branch, last pushed 2026-05-15, eleven skills at the repo root (each a `SKILL.md` folder, plus a shared `_shared/domain-primitives.md` file), 25 files.
**Category:** Teaching site building: a pipeline of skills for interactive course websites, from outline to ebook.
**Quality Tier:** 🟡 Yellow. 11 of 11 sampled skills, 3 scanners each: 30 Pass, 3 Warn, 0 Fail.

kevintsai1202/teaching-site-skills is a set of 11 agent skills in the Anthropic Skills format that capture the full workflow of building an interactive teaching site from scratch: outline design, content authoring, a vanilla JS single-page app, interactions, visual assets, corporate-edition compression and ebook delivery, plus three cross-cutting skills for verification, content audit and a visual design system.

One `npx skills add` installs the whole pipeline. Claude Code is the primary development and test platform; the README states that other agents (Codex, Antigravity, Cursor, OpenCode and 55+ more) are statically compatible. The skills are distilled from a four-day workshop site but abstracted to any chaptered, multi-unit teaching site.

## Installation

One-line install via the skills CLI:

```bash
npx skills add kevintsai1202/teaching-site-skills --all
```

The 11 skills cross-reference each other, so the README says to always pass `--all`; cherry-picking breaks dispatch at runtime when a downstream skill is missing. Target one agent with `--agent claude-code`, `--agent codex` or `--agent antigravity`, or install to every supported agent at once with `--agent '*'`. List installable skills without installing using `--list`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| course-outline-design | 93 | Design a course or workshop outline (days, units, learning goals) before any lecture content is written. |
| course-ebook-publishing | 86 | Produce a printable PDF ebook or DOCX from a finished teaching site, with cover, page numbers and table of contents. |
| course-content-authoring | 84 | Fill in lecture notes, sample materials, quiz items and course artifacts once an outline exists. |
| teaching-site | 74 | Super-skill entry that dispatches the right sub-skill for the current stage of a teaching-site build. |
| teaching-site-design-system | 73 | Cross-cutting design authority: colours, fonts, badges, cards, dark-mode tokens and visual consistency. |
| web-visual-assets | 73 | Produce illustrations, screenshots, QR codes and instructor cards for the site. |
| course-corporate-edition | 73 | Condense a multi-day public course into a single-file corporate edition with embedded data and offline assets. |
| web-visual-verification | 71 | Verify a web UI actually works: Playwright flows, console errors and screenshots across viewports. |
| static-spa-interactions | 71 | Add progress persistence, sidebar and scrollspy, dark mode, zoom, keyboard nav and quiz scoring to a vanilla SPA. |
| static-spa-conversion | 71 | Turn markdown course content into a framework-free vanilla HTML and JS single-page app. |
| web-content-audit | 69 | Audit cross-file data and asset consistency (three-way sync) and emit a markdown report. |

No indexed listings fall below the threshold; all 11 appear above.

## Why This Matters for Hermes Agents

Building a course site is a staged pipeline, not one prompt: outline, then content, then a static SPA, then interactions, then visuals, then delivery. This suite encodes that order, so an agent knows which stage it is in and which skill owns the current work instead of flattening everything into one build.

The split is deliberate. Verification and audit are two skills because they fail differently: verification blocks CI on a broken render, while audit always exits clean and emits a report. The design system carries the "why" behind visual choices, so brand coherence survives across the SPA, the corporate edition and the ebook.

For builders, the pipeline is fully local and framework-free: the SPA is vanilla HTML and JS served with `npx serve`, and the ebook uses Playwright's `page.pdf()`. Nothing here needs a build step or a paid service.

## Usage

| You say | What happens |
|---|---|
| "Build me a 4-day workshop site from scratch" | Loads teaching-site, which dispatches outline, content, SPA, interactions and visuals in order. |
| "I have markdown notes, turn them into a site" | Loads static-spa-conversion and extracts structure from the existing markdown. |
| "The site is done, print me a PDF for attendees" | Loads course-ebook-publishing and produces a PDF or DOCX from the composed source. |
| "Compress this open class into a 6-hour corporate edition" | Loads course-corporate-edition and emits a single index.html plus a zippable folder. |
| "The site works but mobile is broken" | Loads static-spa-interactions, then runs web-visual-verification across viewports. |
| "A material link 404s and the quiz score is wrong" | Loads web-content-audit to diff filesystem, course-data.js and the material URL resolver. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/kevintsai1202/teaching-site-skills/main/teaching-site/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/kevintsai1202/teaching-site-skills/main/course-outline-design/SKILL.md | head -8
```

After installing, check the skills are present in the agent's skills directory and read the teaching-site SKILL.md for the dispatch logic and trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| course-outline-design | Pass | Pass | Pass |
| course-ebook-publishing | Warn | Pass | Pass |
| course-content-authoring | Pass | Pass | Pass |
| teaching-site | Pass | Pass | Pass |
| teaching-site-design-system | Pass | Pass | Pass |
| web-visual-assets | Pass | Pass | Warn |
| course-corporate-edition | Pass | Pass | Pass |
| web-visual-verification | Pass | Pass | Pass |
| static-spa-interactions | Pass | Pass | Pass |
| static-spa-conversion | Pass | Pass | Pass |
| web-content-audit | Warn | Pass | Pass |

The sample covers all 11 indexed listings, with 30 Pass, 3 Warn and 0 Fail across the three scanners. The three Warns are Gen Agent Trust Hub results on course-ebook-publishing and web-content-audit, and a Snyk result on web-visual-assets. No skill carries a Fail verdict.

## Limitations

- Snapshot data, verified 2026-12-27: 838 combined installs across 11 indexed listings; 54 GitHub stars; MIT; last pushed 2026-05-15. Counts drift over time.
- The pipeline is tested end to end on Claude Code; other agents are statically compatible but dispatch UX and trigger hit rate vary per agent.
- The 11 skills cross-reference each other, so the README requires installing with `--all`; cherry-picking breaks dispatch at runtime.
- Ebook PDFs rely on Playwright's `page.pdf()`, which needs the Playwright Chromium browser installed.
- The README ships in English plus Traditional and Simplified Chinese and Japanese translations; the skill frontmatter is markdown-only.

## Related

- [Education Agent Skills - 165 Teaching Skills](/hermes/skills/catalog/education-agent-skills-setup)
- [OpenMAIC Skills - Multi-Agent Interactive Classroom Setup](/hermes/skills/catalog/openmaic-setup)
- [AI Engineering from Scratch - Course Tutor Skills Setup](/hermes/skills/catalog/ai-engineering-from-scratch-setup)
- [10x CLI Skills - Course Content for Agents](/hermes/skills/catalog/10x-cli-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always pass `--all`; the skills cross-reference each other and a partial install breaks dispatch.
- On a new agent, run a "build me a course site" happy path once to confirm trigger hit rate before real work.
- Pair web-visual-verification (does it work) with web-content-audit (is the data consistent) before every release.
- Never rename localStorage task-id keys after publishing; it desyncs every attendee's progress checkboxes.
- Touch the design system, not per-stage styles, when the look needs to change; every stage reads tokens from it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
