---
title: "Chinese Novelist - AI Fiction Writing Skill Setup"
description: "zh30/chinese-novelist-skill: 0.3K combined installs across 1 listing; an AI-driven Chinese fiction system for chapters and short stories."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/zh30-chinese-novelist-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "fiction writing", "chinese content", "novel"]
---

# Chinese Novelist - Setup Guide

**Source:** [zh30/chinese-novelist-skill](https://www.skills.sh/zh30/chinese-novelist-skill) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 5 stars, no LICENSE file, `main` branch, last pushed 2026-10-17, skill at `.agents/skills/chinese-novelist-skill/SKILL.md` plus a root SKILL.md, a large references/ tree and check scripts, 133 files.
**Category:** Chinese fiction writing / long-form narrative (novel and short-story generation)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Chinese Novelist (zh30/chinese-novelist-skill) is a Chinese-language fiction creation and editing system. It starts from a one-line premise, compares three genuinely different story directions, builds a creation charter and causal spine, then writes chapter by chapter with independent revision and long-form state management, ending in EPUB export and optional adaptive English translation.

The system also supports a short-story mode (a complete story of at least 6,000 Chinese characters) and batch production of multiple books with atomic per-chapter transactions and cross-book similarity checks. Its Python scripts only flag mechanical risks such as word count, timeline and AI-style patterns; they deliberately do not act as aesthetic judges.

## Installation

The README installs by cloning the repository once, then copying or symlinking it into each agent's skill directory; it carries no `npx skills add` line. The skills.sh listing command is `npx skills add zh30/chinese-novelist-skill`.

```bash
git clone https://github.com/zh30/chinese-novelist-skill.git
cd chinese-novelist-skill
PYTHONPATH=scripts python3 -m unittest discover tests/ -v
```

The README lists per-agent skill paths, for example `~/.claude/skills/chinese-novelist-skill` for Claude Code, `~/.codex/skills/chinese-novelist-skill` or `.agents/skills/` for Codex, and `~/.cursor/skills/chinese-novelist-skill` for Cursor, with symlink examples for each.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| chinese-novelist-skill | 284 | Create, continue, revise and batch-produce Chinese fiction, from chapters to short stories, EPUB export and translation. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Long-form fiction is the stress test for agent memory: an agent must hold characters, foreshadowing, timelines and voice consistent across dozens of chapters. This skill encodes that as a working system, with a progress dashboard, per-chapter task cards and a character sandbox where each character speaks from their own limited knowledge.

The evidence-based quality gate is the transferable idea: instead of scoring a chapter with a total, it asks for concrete evidence of uniqueness, character depth and completion, then names the strongest and weakest points. Scripts stay heuristic, flagging AI-style patterns and mechanical risks without pretending to judge literary merit.

For builders shipping Chinese-language creative products, the per-agent install matrix and the manuscript-plus-workspace file layout are a ready blueprint for a multi-agent writing pipeline that survives interruption and batch production.

## Usage

| You say | What happens |
|---|---|
| "Write me a mystery novel, 20 chapters" | The skill compares three story directions, builds a charter and starts the first chapter. |
| "Continue writing" | Loads progress from the dashboard and advances the next chapter through the full revision loop. |
| "Write a complete short story, at least 6000 characters" | Switches to short-story mode and writes a finished story to a dated file. |
| "Batch-write 3 novels in different genres" | Registers the batch task list and advances each book by atomic chapter transactions. |
| "Check my chapter for AI writing patterns" | Runs the AI-style heuristic scan and reports which passages to review. |
| "Export my novel to EPUB" | Generates the EPUB from the manuscript directory. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/zh30/chinese-novelist-skill/main/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/zh30/chinese-novelist-skill/main/.agents/skills/chinese-novelist-skill/SKILL.md | head -20
```

After installing, run the test suite (`PYTHONPATH=scripts python3 -m unittest discover tests/ -v`) to confirm the check scripts work, then read SKILL.md and QUICK_START.md for the workflow.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| chinese-novelist-skill | Pass | Pass | Pass |

The single sampled skill passes all three scanners with no warnings or failures. The check scripts are local Python with no third-party dependencies, so the risk surface is small, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 284 combined installs across 1 indexed listing; 5 GitHub stars; no LICENSE file; last pushed 2026-10-17. Counts drift over time.
- The README states "MIT License" but the repository has no LICENSE file; treat licensing as unclear until one is added.
- The README's example clone URL uses "henry" as the owner while the published source is zh30/chinese-novelist-skill.
- The interface, prompts and generated output are Chinese-language oriented, though an English translation workflow is included.
- Scripts are smoke alarms, not judges: they flag mechanical risks and never assess literary quality or authorship.

## Related

- [Product Launch Motion - Launch Video Skill Setup](/hermes/skills/catalog/abubakrchan-product-launch-motion-setup)
- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)
- [Debug Skill - Interactive Debugger for Coding Agents](/hermes/skills/catalog/almogbaku-debug-skill-setup)
- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read QUICK_START.md and SKILL.md once before writing, then just say "continue writing" to advance.
- Let the check scripts catch word count, timeline and AI-style issues instead of eyeballing them.
- Keep the manuscript clean: Chinese text lives in manuscript/zh/ and workspace notes live separately.
- Run check_cross_book_similarity.py after batch production to catch books drifting alike.
- Treat the scripts as review-priority signals, not verdicts, and keep correct flagged passages when they read right.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
