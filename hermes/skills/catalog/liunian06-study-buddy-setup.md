---
title: "Study Buddy - University Study Companion Skill Setup"
description: "liunian06/study-buddy: 0.3K combined installs across 1 listing; a study companion that turns course slides into per-topic notes and plans a semester."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/liunian06-study-buddy-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "study planning", "exam prep", "course notes"]
---

# Study Buddy - Setup Guide

**Source:** [liunian06/study-buddy](https://www.skills.sh/liunian06/study-buddy) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 119 stars, NOASSERTION (MITNC-1.0) license, `main` branch, last pushed 2026-12-26, skill at `.claude/skills/study-buddy/` with workflows, references, templates and scripts, 99 files.
**Category:** Study planning and exam preparation (course notes, semester planning, cramming, presentations, papers)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

Study Buddy is a Chinese-first study companion for university students juggling several difficult courses. It turns the slides and materials a teacher sends into per-topic notes, plans the whole semester week by week, studies section by section, and before an exam speed-runs every tested point from remaining time and past papers, then finishes presentations, course papers, case studies and other assignments as complete deliverables.

It is a single skill with 11 workflows and a large references directory, plus OCR and VLM integration for image transcription. The default goal is to pass each course with minimal time; individual courses can set a higher target score.

## Installation

Install project-wide or globally with the skills CLI (Node.js 22.20+ for npx):

```bash
npx skills add Liunian06/study-buddy --skill study-buddy
npx skills add Liunian06/study-buddy --skill study-buddy -g
```

Then install the Python dependencies (Windows adds pywin32; macOS and Linux skip it):

```bash
python -m pip install pymupdf==2.0 pywin32==312 requests pillow
python3 -m pip install pymupdf==2.0 requests pillow
```

Ask the agent to initialize the workspace to create the data directory and config. TeX is only needed to compile printed exam outlines. Updates use GitHub Releases zips, not npx.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| study-buddy | 307 | Turn course slides into per-topic notes, plan a semester, cram for exams and complete presentations and papers. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A student facing five courses at once needs planning more than content generation: which course is at risk, what each week must produce, and where to spend the remaining time. Study Buddy encodes that as persistent data files, so a Hermes agent can read a course's score breakdown and deadlines, compute the gap to a target, and drive a weekly plan instead of answering one-off questions.

The workflow split is the reusable part: first-time setup, material organization, semester planning, style design, guided study, staged review, exam cramming, exam outlines, presentations, papers and assignments each have their own workflow file, with the SKILL.md acting as router. That is a clean template for any long-horizon agent that must survive across many sessions.

The guardrails also matter for a tutor: it will not answer during a live exam or timed quiz, and it declines course-selection and career advice, keeping the agent scoped to what a study companion should do.

## Usage

| You say | What happens |
|---|---|
| "I have 5 courses, how do I pass them all?" | Builds a semester overview and a weekly plan from deadlines and score breakdowns. |
| "Organize this pile of slides" | Transcribes materials into per-topic notes with a table of contents. |
| "Teach me the next section" | Walks through the notes section by section with plain explanations and quizzes. |
| "My exam is in 3 days" | Produces a cram plan, a mock paper and a pre-exam memory list. |
| "I have a group presentation next week" | Produces the outline, script, Q&A and a pptx. |
| "Review my mistakes from the last quiz" | Loads the mistake log and updates corrected and to-review status. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/liunian06/study-buddy/main/.claude/skills/study-buddy/SKILL.md | head -8
```

After installing, read references/setup.md and run scripts/check_env.py to verify the environment before first use.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| study-buddy | Pass | Pass | Fail |

The single sampled listing scores Pass on Gen Agent Trust Hub and Socket but Fail on Snyk. Re-check the skills.sh security page before production use.

## Limitations

- Snapshot data, verified 2026-12-27: 307 combined installs across 1 indexed listing; 119 GitHub stars; NOASSERTION (MITNC-1.0); last pushed 2026-12-26. Counts drift over time.
- The single sampled listing scores Fail on Snyk; re-check before production use.
- GitHub reports NOASSERTION; the LICENSE file is MITNC-1.0 (MIT + NO CLAUDE License), which excludes Anthropic and its affiliates from the grant.
- Slides are uploaded to an OCR engine (default Baidu Paddle) unless you configure your own; images go to your configured VLM provider.
- It will not answer during a live exam or timed quiz, and it does not do course-selection or career advice.

## Related

- [Bevibing Tutor Skills - Obsidian Study Vault and Quiz Setup](/hermes/skills/catalog/bevibing-tutor-skills-setup)
- [Vibe Study Skills - Obsidian Study Notes Setup](/hermes/skills/catalog/szeyu-vibe-study-skills-setup)
- [Nihaisha TCM - Ni Haisha Course Study Skill Setup](/hermes/skills/catalog/juneyaooo-nihaisha-nishi-tcm-setup)
- [LCA Tutors - LangChain Academy Deep Agents Tutor Setup](/hermes/skills/catalog/langchain-ai-lca-tutors-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the first-time setup in a long-lived folder, not a temporary chat directory, so the data survives.
- Set a per-course target (the default is pass; name a higher score for a specific course) so the planner allocates remaining time correctly.
- Fill the OCR and VLM keys in config.json only if you need image transcription; text-only materials work without them.
- Install TeX only when you need printed exam outlines such as open-book, cheat-sheet or closed-book recitation copies.
- Updates use GitHub Releases zips, so npx is only needed for the first install.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
