---
title: "Vibe Study Skills - Obsidian Study Notes Setup"
description: "szeyu/vibe-study-skills: 2.6K combined installs across 14 indexed listings; AI study notes, quizzes, flashcards and subject tutors for Obsidian."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/szeyu-vibe-study-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "study notes", "obsidian", "education", "flashcards"]
---

# Vibe Study Skills - Setup Guide

**Source:** [szeyu/vibe-study-skills](https://www.skills.sh/szeyu/vibe-study-skills) via skills.sh - 2.6K combined installs across 14 indexed listings; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 36 stars, Apache-2.0 license, `main` branch, last pushed 2026-10-30, one skill at `skills/obsidian-notes-creator/SKILL.md` with `references/` and `scripts/` directories (22 files).
**Category:** Study notes / education
**Quality Tier:** 🟢 Green. 14 of 14 sampled skills, 3 scanners each: 42 Pass, 0 Warn, 0 Fail.

Vibe Study Skills is a study-note suite for agentic AI, published by szeyu. The current repo ships a single consolidated skill, obsidian-notes-creator, which turns lecture slides, PDFs, textbooks and rough notes into polished Obsidian markdown. It writes intuition-first explanations with worked examples, picks ASCII, Mermaid or SVG visuals, and uses Obsidian callouts to keep solutions visible.

The install index carries 14 listings, but the repo tree holds only the one current skill. The other 13 (exam-prep, study-notes-creator, flashcard-creator, quiz-creator, seven subject tutors, problem-solver, concept-explainer and summary-generator) were separate skill directories until a June 2026 commit compiled them into obsidian-notes-creator, so they have no counterpart in the current tree. Every sampled listing passes all three skills.sh scanners, and the README ships a Python checker for validating a notes folder.

## Installation

The README's install command is:

```bash
npx skills add https://github.com/szeyu/vibe-study-skills
```

The repo also drops directly into an agent skills directory: `skills/obsidian-notes-creator/` holds the SKILL.md plus `references/` (syntax, writing and structure guides) and `scripts/check_notes.py`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| obsidian-notes-creator | 771 | Create, improve and audit Obsidian study notes with analogies, ASCII, Mermaid and SVG diagrams, and callouts. |
| exam-prep | 342 | Exam preparation with study schedules, review sheets, practice tests and weak-area identification. |
| study-notes-creator | 333 | Organized visual study notes with folder structures, diagrams and example-based learning from PDFs and lectures. |
| flashcard-creator | 294 | Flashcards for spaced repetition with Anki import, cloze deletions and mnemonic aids. |
| quiz-creator | 174 | Quizzes from study materials with multiple question types and answer keys. |
| chemistry-tutor | 108 | Chemistry notes and worked examples across organic, inorganic, physical and analytical chemistry. |
| physics-tutor | 106 | Physics notes and step-by-step solutions across mechanics, electromagnetism, thermodynamics, waves and modern physics. |
| computer-science-tutor | 89 | Computer science notes on algorithms, data structures, systems and programming, with complexity analysis and code patterns. |
| math-tutor | 84 | Math notes and step-by-step solutions across algebra, calculus, statistics, linear algebra and discrete math. |
| problem-solver | 71 | Structured step-by-step problem solving (identify, plan, execute, verify) with hints before full solutions. |
| concept-explainer | 70 | ELI5-style explanations with analogies at multiple levels, from beginner to graduate. |
| biology-tutor | 68 | Biology notes across cell biology, genetics, ecology, anatomy and evolution. |
| summary-generator | 67 | Condenses textbooks, lectures and articles into bullet summaries, Cornell notes and cheat sheets. |
| economics-tutor | 50 | Economics notes across microeconomics, macroeconomics, international trade and monetary policy. |

No indexed listings fall below the threshold; all 14 appear above.

Thirteen of the 14 indexed listings are historical: exam-prep through economics-tutor were separate skill directories until a June 2026 commit compiled them into the single obsidian-notes-creator skill, so only obsidian-notes-creator exists in the current tree.

## Why This Matters for Hermes Agents

Study-note generation is a pure text-to-text task, which makes it a natural fit for SKILL.md-based agents. A builder wiring a Hermes agent to a knowledge or education workflow gets a tested prompt-and-reference bundle rather than having to encode teaching style, diagram conventions and Obsidian syntax by hand.

The skill's structure is the reusable part: reference files split syntax (callouts, diagrams, wikilinks, frontmatter) from writing style (analogies, examples, intuition-first) from note structure (single note, multi-file, scenario notes), plus a verification guide. That separation is easy to borrow for any domain where output quality depends on both formatting and pedagogy.

The bundled `check_notes.py` script gives the agent a self-verification loop over a folder, checking links, frontmatter, folded answers and Mermaid renders before the notes are handed back.

## Usage

| You say | What happens |
|---|---|
| "Create study notes from this lecture on contrastive learning" | Generates an intuition-first Obsidian note with worked examples and diagrams. |
| "Turn these rough notes on MoCo into an Obsidian note with analogies" | Rewrites raw notes into a structured note with analogies and their limits. |
| "Organize my ML notes into a multi-file structure" | Splits notes into a topic set and builds an index note while preserving existing folders. |
| "Generate a note for self-supervised learning with diagrams and examples" | Produces a note choosing suitable ASCII, Mermaid or SVG visuals with white SVG backgrounds. |
| "Make flashcards from this chapter for Anki" | Creates spaced-repetition cards with cloze deletions and mnemonic aids. |
| "Run the note checker on my vault" | Executes `scripts/check_notes.py` to validate links, frontmatter, folded answers and Mermaid rendering. |

## Verification

Confirm the one current skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/szeyu/vibe-study-skills/main/skills/obsidian-notes-creator/SKILL.md | head -12
```

After generating notes, run the bundled checker on the target folder to validate links, frontmatter, folded answers and Mermaid renders:

```bash
python3 skills/obsidian-notes-creator/scripts/check_notes.py /path/to/vault
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| obsidian-notes-creator | Pass | Pass | Pass |
| exam-prep | Pass | Pass | Pass |
| study-notes-creator | Pass | Pass | Pass |
| flashcard-creator | Pass | Pass | Pass |
| quiz-creator | Pass | Pass | Pass |
| chemistry-tutor | Pass | Pass | Pass |
| physics-tutor | Pass | Pass | Pass |
| computer-science-tutor | Pass | Pass | Pass |
| math-tutor | Pass | Pass | Pass |
| problem-solver | Pass | Pass | Pass |
| concept-explainer | Pass | Pass | Pass |
| biology-tutor | Pass | Pass | Pass |
| summary-generator | Pass | Pass | Pass |
| economics-tutor | Pass | Pass | Pass |

The sample covers all 14 indexed listings, each with three scanners, for 42 Pass and zero Warn or Fail. The skill content is Markdown plus one Python checker script, with no network calls or secrets handling.

## Limitations

- Snapshot data, verified 2026-12-17: 2,627 combined installs across 14 indexed listings; 36 GitHub stars; Apache-2.0 license; last pushed 2026-10-30. Counts drift over time.
- Thirteen of the 14 indexed listings are historical and have no counterpart in the current tree; they were consolidated into obsidian-notes-creator in a June 2026 commit.
- The README's install command points at the GitHub URL rather than the skills.sh owner/repo form.
- The notes are generated by the agent from source material, so output quality depends on the prompt and the source text; the checker validates structure, not factual accuracy.
- The repo carries only one current skill, so the study, quiz and tutor functionality now lives inside obsidian-notes-creator rather than as separately installable units.

## Related

- [Bevibing Tutor Skills - Obsidian Study Vault and Quiz Setup](/hermes/skills/catalog/bevibing-tutor-skills-setup)
- [AiHaoJi Skills - AI Video Notes and Transcription Setup](/hermes/skills/catalog/aihaoji-agent-aihaoji-skills-setup)
- [Dalestudy Skills - Web and DevOps Skill Library](/hermes/skills/catalog/dalestudy-skills-setup)
- [Obsidian Agent Skills - Markdown, Bases and Canvas](/hermes/skills/catalog/obsidian-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for intuition-first explanations with complete worked examples; the skill prefers that style.
- Keep solutions visible in callouts rather than folded away, per the skill's guidance.
- Use white backgrounds for SVG figures so diagrams read correctly in both light and dark themes.
- Run `check_notes.py` on the folder after any bulk generation pass.
- Target obsidian-notes-creator for new work; the 13 other listings are folded into it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
