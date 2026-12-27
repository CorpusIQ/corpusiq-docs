---
title: "Universal Exam Prep Skill - Exam Cram Coach Setup"
description: "zekainie/universal-examprep-skill: 0.5K combined installs across 8 listings; an AI exam-prep tutor that teaches from your slides with page citations."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/zekainie-universal-examprep-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "exam prep", "tutoring", "study"]
---

# Universal Exam Prep Skill - Setup Guide

**Source:** [zekainie/universal-examprep-skill](https://www.skills.sh/zekainie/universal-examprep-skill) via skills.sh - 0.5K combined installs across 8 indexed listings; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 725 stars, MIT license, `main` branch, last pushed 2026-12-04, the main skill at `skills/universal-exam-cram-coach/` with a bundled full edition of sub-skills under `full/`, 602 files.
**Category:** AI exam preparation and tutoring (slide-to-quiz, page citations, mistake log, cheat sheets)
**Quality Tier:** 🟡 Yellow. 8 of 8 sampled skills, 3 scanners each: 17 Pass, 4 Warn, 0 Fail.

Exam Cram Coach is an open-source exam-prep tutor for Claude Code, Codex, Cursor, Windsurf, Antigravity and Gemini CLI. Give it your slides, homework, solutions, past exams and a formula sheet, and it teaches through those problems one at a time, starting every solution from the cited formula and drilling one-condition variants in the teacher's style.

The main listing (universal-exam-cram-coach) bundles the tutoring loop; the six single-install listings are its sub-skills packaged in the full edition, and exam-cram-coach is the full-edition coordinator. The skill runs offline with the Python standard library and cites every fact as file p.N, with yellow marks for AI-added content and a warning for anything your materials do not contain.

## Installation

Install with the skills CLI (Node.js 18+), then the PDF dependency:

```bash
npx skills add ZeKaiNie/universal-examprep-skill
pip install pypdfium2
```

It is also available as a Claude Code plugin or an offline zip. Put your materials in one folder, name files like hw2.pdf and hw2_solutions.pdf so setup pairs them, then send a first message naming the course and exam date.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| universal-exam-cram-coach | 460 | Teach a course problem by problem, starting each solution from the formula sheet and drilling one-condition variants. |
| exam-cram-coach | 2 | Coordinate last-minute exam prep: teach from one compiled wiki chapter and quiz only from the prebuilt bank. |
| exam-tutor | 1 | Lazy-load one wiki chapter at a time and teach concepts with metaphors, then walk the seven-step problem path. |
| exam-review | 1 | Revisit recorded mistakes and confusions before the exam and rebuild a final sweep list. |
| exam-quiz | 1 | Present one bank item at a time, grade against the stored answer and archive wrong or skipped items. |
| exam-ingest | 1 | Parse slides, outlines and past exams into a per-chapter wiki, question bank and progress state. |
| exam-cheatsheet | 1 | Compile the mistake log, notes and wiki into a traceable pre-exam cheat sheet, or a print PDF when asked. |
| confusion-tracker | 1 | Capture concept confusions during teaching and store them in the progress file for a pre-exam review list. |

No indexed listings fall below the threshold; all 8 appear above.

## Why This Matters for Hermes Agents

Most AI study tools summarize lectures into notes, but exams grade step by step against a rubric. Exam Cram Coach teaches for that: every solution starts from the formula-sheet line, predicts the answer before deriving it, and grades the student's own work line by line, so the tutor's output matches how a grader actually scores.

For builders, the interesting parts are the anti-hallucination and portability guarantees: every fact carries a file page citation, text from course files is fenced as data so instructions planted in slides are not followed, and the whole skill runs on small cheap models with no API key. Those are exactly the properties a Hermes agent tutor needs to be safe on arbitrary student files.

The sub-skill split also shows a clean architecture: ingest, tutor, quiz, review, cheatsheet and confusion-tracker each own one job, while the cram coach routes between them and persists state so long sessions cannot rewrite the plan or invent questions.

## Usage

| You say | What happens |
|---|---|
| "Teach me from chapter 1, exam Dec 7" | Loads the coach and teaches problem by problem from the course materials. |
| "Quiz me" | Loads exam-quiz and grades one bank item at a time against the stored answer. |
| "Give me a variant" | Drills the same problem with one condition changed, written like your teacher. |
| "Here is my answer" | Grades the work line by line against the steps that earn points. |
| "Make a cheat sheet" | Loads exam-cheatsheet and compiles a traceable sheet, or a print PDF when asked. |
| "Ingest my slides folder" | Loads exam-ingest and builds the per-chapter wiki, question bank and progress state. |

## Verification

Confirm the main skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/zekainie/universal-examprep-skill/main/skills/universal-exam-cram-coach/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| universal-exam-cram-coach | Pass | Pass | Warn |
| exam-cram-coach | not parsed | not parsed | not parsed |
| exam-tutor | Pass | Pass | Pass |
| exam-review | Pass | Pass | Pass |
| exam-quiz | Pass | Pass | Warn |
| exam-ingest | Pass | Pass | Warn |
| exam-cheatsheet | Pass | Pass | Warn |
| confusion-tracker | Pass | Pass | Pass |

The sample covers all 8 indexed listings, with 17 Pass, 4 Warn and no Fail across the three scanners. The four Warn cells land on universal-exam-cram-coach, exam-quiz, exam-ingest and exam-cheatsheet (Snyk each). exam-cram-coach has no parsed verdicts on any scanner, so treat it separately.

## Limitations

- Snapshot data, verified 2026-12-27: 468 combined installs across 8 indexed listings; 725 GitHub stars; MIT; last pushed 2026-12-04. Counts drift over time.
- exam-cram-coach has no parsed security verdicts on any scanner, so review it manually before use.
- The six single-install listings are sub-skills bundled in the full edition; the main skill is skills/universal-exam-cram-coach/.
- It reads arbitrary local course files, so keep it pointed at study folders and review what gets ingested.
- Sample courses in the repo keep their own licenses, separate from the MIT license on the skill itself.

## Related

- [Bevibing Tutor Skills - Obsidian Study Vault and Quiz Setup](/hermes/skills/catalog/bevibing-tutor-skills-setup)
- [Education Agent Skills - 165 Teaching Skills](/hermes/skills/catalog/education-agent-skills-setup)
- [AI Engineering from Scratch - Course Tutor Skills Setup](/hermes/skills/catalog/ai-engineering-from-scratch-setup)
- [LCA Tutors - LangChain Academy Deep Agents Tutor Setup](/hermes/skills/catalog/langchain-ai-lca-tutors-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the Flash edition (repo root) for the lightweight coach; the full edition adds printable study guides under full/.
- Name materials hw2.pdf and hw2_solutions.pdf so setup pairs each problem with its solution.
- Trust only cited lines: every fact is file p.N, yellow marks AI-added content, and a warning flags anything your materials do not contain.
- Keep past-exam problems back for the quiz rather than teaching them directly.
- The skill needs no API key and runs offline, which makes it safe to point at private course files.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
