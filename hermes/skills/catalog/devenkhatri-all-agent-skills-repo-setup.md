---
title: "All Agent Skills - Deven Khatri Skill Collection Setup"
description: "devenkhatri/all-agent-skills-repo: 0.6K combined installs across 21 listings; Claude Code skills for courses, demos, slides, video and research."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/devenkhatri-all-agent-skills-repo-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "content creation", "slides", "video"]
---

# All Agent Skills - Setup Guide

**Source:** [devenkhatri/all-agent-skills-repo](https://www.skills.sh/devenkhatri/all-agent-skills-repo) via skills.sh - 0.6K combined installs across 21 indexed listings; first seen Dec 27, 2026 (evening sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-12-19, one skill per top-level folder (`<skill>/SKILL.md` with optional README, references and scripts), 212 files.
**Category:** Content creation skills (interactive courses, demo decks, carousels, slides, video, research, diagrams, visa tools)
**Quality Tier:** 🟠 Orange. 20 of 21 sampled skills, 3 scanners each: 48 Pass, 8 Warn, 4 Fail.

devenkhatri/all-agent-skills-repo is a collection of Claude Code skills for various use cases, installed individually or as a whole repository. The highest-installed skills turn codebases into interactive HTML courses and demo decks, while the rest cover carousels, slides, video generation, research, diagrams, presentations and visa paperwork.

The suite is young and low-star (0 GitHub stars, 21 indexed listings ranging from 2 to 131 installs), and the repository carries no root LICENSE file even though its README ends with an MIT License section. Treat licensing as unconfirmed before shipping anything downstream.

## Installation

Install every skill, or one skill by name:

```bash
npx skills add devenkhatri/all-agent-skills-repo
npx skills add devenkhatri/all-agent-skills-repo/codebase-to-course
```

The README lists an individual `npx skills add devenkhatri/all-agent-skills-repo/<skill>` command for each of the documented skills, and its Quick Start shows the same repo-level command as the recommended path.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| codebase-to-course | 131 | Turn any codebase into an interactive single-page HTML course that teaches how the code works to non-technical people. |
| ui-ux-auditor | 42 | Audit an app's design, usability and launch-readiness from a video recording, URL or screenshots. |
| codebase-to-demo | 42 | Turn a codebase or automation into an interactive HTML demo deck for non-technical buyers. |
| carousel-creator | 41 | Premium SVG carousel posts for Instagram and LinkedIn with caption and hashtag generation. |
| skill-builder | 38 | Create, optimize or audit Claude Code skills against official best practices. |
| frontend-slides | 38 | Zero-dependency, animation-rich HTML presentations that run entirely in the browser. |
| excalidraw-diagram | 38 | Generate editable Excalidraw diagrams as JSON from natural language descriptions. |
| visa-validator | 34 | Scan a folder of visa documents, validate against country checklists, and score approval odds. |
| visa-doc-translate | 30 | Translate visa document images to English and build a bilingual PDF. |
| generate-video | 27 | Convert text, HTML, YouTube URLs, PDFs or images into video via the Hyperframes framework. |
| storm-research | 24 | Multi-perspective, citation-verified HTML research briefings via the STORM method. |
| short-form-studio | 24 | End-to-end short-form talking-head video production with Hyperframes. |
| content-pipeline | 24 | Repurpose one idea into a multi-platform package across eight social channels. |
| pptx-custom | 22 | Academic and corporate PPTX presentations with content, structure and design guidance. |
| raw-video-editor | 20 | Edit a raw recording level by level into a new file without touching the original. |
| fable-mode | 19 | Apply a five-gate task loop and standing habits to hard multi-step work. |

The remaining 5 indexed listings range from 2 to 15 installs.

## Why This Matters for Hermes Agents

The two flagship skills solve a real builder problem: explaining a codebase to people who do not read code. codebase-to-course produces a self-contained HTML course with side-by-side code and plain-English translations, and codebase-to-demo turns the same material into a buyer-facing demo deck. Both are single HTML files, so the deliverable travels anywhere.

The video cluster is the second useful theme. generate-video, short-form-studio, raw-video-editor and carousel-creator cover the full short-form pipeline from a prompt or a raw clip to a rendered video, all grounded in the Hyperframes framework rather than a paid generation API.

For agent work specifically, skill-builder and fable-mode are meta-skills worth knowing about: one guides skill authoring against Claude Code best practices, the other enforces a five-gate discipline loop on any hard multi-step task. The visa tools show the suite's breadth but are the most niche, targeting a specific paperwork workflow.

## Usage

| You say | What happens |
|---|---|
| "Turn this codebase into a course" | Loads codebase-to-course and builds an interactive HTML course with code explanations. |
| "Make a demo deck for a non-technical client" | Loads codebase-to-demo and produces a buyer-facing HTML demo. |
| "Create an Instagram carousel about our launch" | Loads carousel-creator and exports SVG slides plus PDF and MP4 versions. |
| "Audit this app before we launch" | Loads ui-ux-auditor and returns a scored report with prioritized fixes. |
| "Generate a video from this PDF" | Loads generate-video and renders a video sequence with Hyperframes. |
| "Storm research this topic" | Loads storm-research and produces a multi-perspective, citation-verified briefing. |
| "Make slides for my conference paper" | Loads pptx-custom and builds an academic deck with action titles and citations. |

## Verification

Confirm the flagship skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/devenkhatri/all-agent-skills-repo/main/codebase-to-course/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| codebase-to-course | Pass | Pass | Warn |
| ui-ux-auditor | Pass | Pass | Warn |
| codebase-to-demo | Fail | Pass | Warn |
| carousel-creator | Pass | Pass | Fail |
| skill-builder | Pass | Pass | Pass |
| frontend-slides | Pass | Pass | Pass |
| excalidraw-diagram | Pass | Pass | Pass |
| visa-validator | Pass | Pass | Pass |
| visa-doc-translate | Pass | Pass | Pass |
| generate-video | Pass | Pass | Warn |
| storm-research | Pass | Pass | Warn |
| short-form-studio | Pass | Pass | Pass |
| content-pipeline | Pass | Pass | Fail |
| pptx-custom | Pass | Pass | Pass |
| raw-video-editor | Pass | Pass | Warn |
| fable-mode | Pass | Pass | Pass |
| silk-design | Pass | Pass | Pass |
| readme-to-presentation | Pass | Pass | Warn |
| youtube-video-generator | Pass | Pass | Fail |
| case-study-generator | Pass | Pass | Warn |

The sample covers 20 of 21 indexed listings (jira-deven-intake was not sampled), with 48 Pass, 8 Warn and 4 Fail across the three scanners. The four Fail cells land in codebase-to-demo (Gen Agent Trust Hub) and carousel-creator, content-pipeline and youtube-video-generator (all Snyk). Check the unsampled listing's skills.sh security page before relying on it.

## Limitations

- Snapshot data, verified 2026-12-27: 647 combined installs across 21 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-12-19. Counts drift over time.
- The repository has no root LICENSE file even though the README ends with an MIT License section; treat licensing as unconfirmed.
- Only 20 of the 21 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- Install counts are small and flat (2 to 131 per skill), consistent with a single-author repo at 0 stars.
- Several video and slides skills depend on the local Hyperframes framework and helper scripts, so they need that toolchain present.

## Related

- [Codebase - Agent Skill Suite for Code Quality Setup](/hermes/skills/catalog/organizzolini-codebase-setup)
- [skill-creator - Anthropic's Skill Creation Framework](/hermes/skills/catalog/skill-creator-setup)
- [DemoLab - Gemini Demo Build Skills Setup](/hermes/skills/catalog/demolab-setup)
- [OpenScreen - Demo Recording Skills Setup](/hermes/skills/catalog/openscreen-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with the `<skill>` suffix; a short skill list loads faster and routes more reliably.
- Start with codebase-to-course or codebase-to-demo, which are the most-installed and the clearest value.
- Treat the repo as unlicensed for now: clear licensing before shipping generated output downstream.
- Pair fable-mode with any of the multi-step video or research skills to keep the pipeline honest.
- Check the skills.sh security pages for the skills that carry a Fail or Warn before production use.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
