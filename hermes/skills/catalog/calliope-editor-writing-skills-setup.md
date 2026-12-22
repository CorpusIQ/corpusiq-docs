---
title: "Calliope Writing Skills - Fiction Editor Agent Suite Setup"
description: "calliope-editor/writing-skills: 1.6K combined installs across 13 listings; fiction editors, critique simulators and drills that never ghostwrite."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/calliope-editor-writing-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "writing", "fiction", "editing"]
---

# Calliope Writing Skills - Setup Guide

**Source:** [calliope-editor/writing-skills](https://www.skills.sh/calliope-editor/writing-skills) via skills.sh - 1.6K combined installs across 13 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 22 stars, MIT license, `main` branch, last pushed 2026-07-16, 13 skills across four folders under `skills/<category>/<name>/SKILL.md` (27 files).
**Category:** Writing / fiction editing
**Quality Tier:** 🟡 Yellow. 13 of 13 sampled skills, 3 scanners each: 32 Pass, 7 Warn, 0 Fail.

Calliope Writing Skills is an augmentation-only collection of Claude Agent Skills for fiction writers, maintained by the team behind the Calliope writing app. Each skill reads your manuscript, critiques it, simulates a room it will face, or drills you on craft, then returns diagnosis, reaction and ranked feedback.

The design law is short and public: no skill may write or rewrite the author's prose. The 13 skills split across four categories (editorial, character, critique simulators, craft drills) and can connect to a real manuscript over the Calliope MCP connector.

## Installation

Install the whole catalog, or a single skill:

```bash
npx skills add calliope-editor/writing-skills
npx skills add calliope-editor/writing-skills --skill line-editor
```

No installer is required for a single skill: every skill is self-contained, so you can drop its SKILL.md into any Agent-Skills-capable client and paste or attach text. To work on a whole book, connect a skill to a Calliope manuscript over the MCP connector.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| continuity-editor | 137 | Reads a manuscript against its own facts, world rules and timeline and flags contradictions. |
| developmental-editor | 134 | The big-picture read: structure, pacing, arc and stakes, before any line edits. |
| beta-reader-panel | 130 | A panel of distinct reader personas reacting chapter by chapter. |
| line-editor | 129 | Sentence craft: rhythm, clarity and voice, showing the weak line and why. |
| dialogue-gym | 118 | Dialogue craft drills, ranked against criteria. |
| reverse-character-cards | 117 | Reverse-engineers a character card per major player from what is on the page. |
| prose-rhythm | 116 | Sentence variety, sound and cadence, drilled and scored. |
| scene-architecture | 115 | Scene structure drills (goal, conflict, disaster; scene and sequel). |
| copy-editor | 114 | Grammar, punctuation, spelling and consistency, each flagged with the rule. |
| character-card-builder | 114 | Interview-style character card building, one question at a time. |
| psychic-distance | 112 | The five rungs of narrative distance, drilled and ranked. |
| workshop-critique | 111 | A Milford/Clarion-style multi-voice critique round. |
| agent-first-pages | 109 | A literary agent's slush-pile read of the opening pages. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

This is the clearest worked example of an agent-skill family with a firm boundary. Every skill is designed to read, analyze, critique and teach, and to refuse to draft, ghostwrite or rewrite, which keeps the author's words on the page and the agent in an editorial role. That single rule, enforced across 13 skills, is a useful template for any suite that must stay advisory rather than generative.

The categories mirror a real editorial pipeline: developmental, line and copy editing, continuity checking, character documentation, and the rooms a manuscript will face (beta readers, a workshop, an agent's slush pile). For an agent that supports authors, loading the right skill turns a generic writing assistant into a professional-grade read without the agent ever touching the prose.

## Usage

| You say | What happens |
|---|---|
| "Read my manuscript like a developmental editor" | developmental-editor produces an edit letter with structure, pacing and stakes. |
| "Flag the continuity errors in my draft" | continuity-editor cites both passages where facts, timeline or world rules collide. |
| "Show me my weak sentences" | line-editor names the craft principle behind each weak line without rewriting it. |
| "Give me a beta reader's reaction" | beta-reader-panel reacts chapter by chapter as distinct reader personas. |
| "Drill my dialogue" | dialogue-gym sets a drill, ranks the attempt and assigns the next one. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/calliope-editor/writing-skills/main/skills/editorial/line-editor/SKILL.md | head -20
```

After installing, attach a manuscript file or paste a chapter and ask for a critique; confirm the matching skill returns diagnosis and feedback rather than rewritten prose.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| continuity-editor | Pass | Pass | Pass |
| developmental-editor | Pass | Pass | Warn |
| beta-reader-panel | Pass | Pass | Warn |
| line-editor | Pass | Pass | Pass |
| dialogue-gym | Pass | Pass | Warn |
| reverse-character-cards | Pass | Pass | Pass |
| prose-rhythm | Pass | Pass | Pass |
| scene-architecture | Pass | Pass | Warn |
| copy-editor | Pass | Pass | Pass |
| character-card-builder | Pass | Pass | Pass |
| psychic-distance | Pass | Pass | Warn |
| workshop-critique | Pass | Pass | Warn |
| agent-first-pages | Pass | Pass | Warn |

The sample covers all 13 indexed listings. Every skill carries a Pass on the Gen Agent Trust Hub and Socket; Snyk returns 6 Pass and 7 Warn with no Fails. Review the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-21: 1,556 combined installs across 13 indexed listings; 22 GitHub stars; MIT license; last pushed 2026-07-16. Counts drift over time.
- The skills are augmentation-only by design and will not draft or rewrite prose; that refusal is the intended behavior, not a defect.
- Over MCP, some skills can write findings back to a Calliope Map or marginalia, which needs a Calliope subscription.
- The skills are built as Claude Agent Skills and made to connect to a Calliope manuscript over MCP; a single SKILL.md works in any client, but the whole-book workflow is Calliope-specific.

## Related

- [Creative Writing Skills - Fiction Agent Suite Setup](/hermes/skills/catalog/creative-writing-skills-setup)
- [Coralogix cx CLI - Observability Agent Skills Setup](/hermes/skills/catalog/coralogix-cx-cli-setup)
- [Astro Skills - Island Architecture for Agents](/hermes/skills/catalog/astrolicious-astro-setup)
- [Author Toolkit - Fiction and Nonfiction Writing Setup](/hermes/skills/catalog/author-toolkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the skill's output out of the draft: these skills are readers, not writers.
- Install the single skill you need with `--skill line-editor` rather than the whole catalog when the task is narrow.
- Run developmental-editor before line or copy editing; the README orders them that way.
- Use continuity-editor on long or multi-thread drafts before readers catch the errors.
- Connect over the Calliope MCP connector when you need the real manuscript rather than a pasted snippet.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
