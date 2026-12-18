---
title: "LCA Tutors - LangChain Academy Deep Agents Tutor Setup"
description: "langchain-ai/lca-tutors: 0.7K combined installs across 1 listing; Socratic tutor skills for the LangChain Academy Deep Agents course."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/langchain-ai-lca-tutors-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "langchain", "education", "tutor", "deep agents"]
---

# LCA Tutors - Setup Guide

**Source:** [langchain-ai/lca-tutors](https://www.skills.sh/langchain-ai/lca-tutors) via skills.sh - 0.7K combined installs across 1 indexed listing; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 22 stars, no LICENSE file, main branch, last pushed 2026-11-24, one skill at lca-deepagents/SKILL.md with a references/ folder of course modules (28 files).
**Category:** Education / AI agent tutoring
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

langchain-ai/lca-tutors is a small collection of skill-based tutors for LangChain Academy courses, each course living in its own subdirectory as a self-contained Claude Code skill. The indexed listing, lca-deepagents, is an active Socratic teacher for the Deep Agents course.

The tutor is notable for its interaction design: it drives the session once teaching starts, presenting material and advancing the curriculum rather than waiting for questions, but it lets the student pick the mode first (teach a lesson, run a lab, take a quiz, ask a question, or set up an environment). It reserves stop-and-check dialogue for load-bearing ideas and targets misconception-focused questioning instead of reciting lessons.

## Installation

Install Node.js first, then add a course's skill by directory name:

```bash
npx skills add langchain-ai/lca-tutors/lca-deepagents
```

The generic form in the README is `npx skills add langchain-ai/lca-tutors/<directory-name>`; the repo currently has one course directory, lca-deepagents.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| lca-deepagents | 742 | Active, Socratic tutor for the LangChain Academy Deep Agents course that drives students through the curriculum. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Skill-based tutors are a clean pattern for turning course content into an agent capability: a SKILL.md holds the teaching strategy, and a references/ folder holds the per-lesson material from the m0.1 Python setup through the m5.5 sandbox async agent lesson. The tutor walks the Deep Agents curriculum from models and tools through MCP, memory, delegation and subagent teams.

The interesting design decision is interaction density. The tutor narrates freely for clarity but reserves stop-and-check questions for load-bearing moments, and it checks for the mental model rather than whether the student read a lesson. That calibrated density is a useful template for any agent that teaches rather than just answers.

For builders, the structure is minimal and copyable: one directory per course, one SKILL.md for the tutor behavior, and a flat references/ tree of numbered lessons. It is a sibling repository to the broader langchain-ai/langchain-skills catalog, not a replacement for it.

## Usage

| You say | What happens |
|---|---|
| "Quiz me on m1.3" | Enters quiz mode for the models lesson and checks understanding. |
| "Walk me through the m2.2 lab" | Runs the lab for filesystem backends with explain-then-check dialogue. |
| "Teach me the whole Deep Agents course" | Starts a curriculum-driven session and advances lesson by lesson. |
| "I have a question about tools" | Switches to question mode and answers with targeted follow-up on misconceptions. |
| "Set up my environment for the course" | Runs the environment setup mode and verifies the required pieces. |

## Verification

Confirm the skill file exists on the main branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/langchain-ai/lca-tutors/main/lca-deepagents/SKILL.md | head -12
```

The SKILL.md is the only in-repo skill file, and its references/ folder mirrors the Deep Agents curriculum; browse the lesson files to confirm the version matches the course you are taking before installing.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| lca-deepagents | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings. The single skill carries Pass on all three scanners, with no Warn or Fail. It is a prompt-and-reference skill with no bundled executable scripts, which keeps the attack surface small.

## Limitations

- Snapshot data, verified 2026-12-17: 742 combined installs across 1 indexed listing; 22 GitHub stars; no LICENSE file; last pushed 2026-11-24. Counts drift over time.
- The repo has no LICENSE file, so reuse terms are not stated.
- The repo currently ships a single course directory, lca-deepagents; the README's generic install pattern suggests more courses may follow.
- lca-tutors is a separate repository from the documented langchain-ai/langchain-skills catalog; the Deep Agents tutor is not part of that skills collection.
- The tutor's value depends on the student bringing the course content knowledge; it teaches process and mental models rather than being a source of truth for LangChain APIs.

## Related

- [LangChain Agent Skills](/hermes/skills/catalog/langchain-skills-setup)
- [Deep Agents Memory - LangChain Persistent Memory](/hermes/skills/catalog/deep-agents-memory-setup)
- [LangSmith Skills - LLM Evaluation & Tracing Setup](/hermes/skills/catalog/langsmith-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let the student pick the mode first; the tutor is designed to follow, not to default into teaching.
- Use the structured choice tool for the startup menu when it is available in your agent.
- Point a bare lesson ID question (like "m2.3") back at the menu with the ID folded in, since it is ambiguous.
- Keep the references/ lesson files as the grounding for answers rather than reciting from memory.
- Run the environment setup mode before the first lab so the labs are not blocked on missing tools.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
