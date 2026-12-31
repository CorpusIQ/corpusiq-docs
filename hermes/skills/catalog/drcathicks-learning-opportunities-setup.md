---
title: "Learning Opportunities - Deliberate Skill Development Setup"
description: "drcathicks/learning-opportunities: 1.7K combined installs across 2 listings; deliberate skill development for Claude Code and Codex agentic coding."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/drcathicks-learning-opportunities-setup/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["hermes skill", "agent skill", "skill setup", "learning science", "deliberate practice", "agentic coding"]
---

# Learning Opportunities - Setup Guide

**Source:** [drcathicks/learning-opportunities](https://www.skills.sh/drcathicks/learning-opportunities) via skills.sh - 1.7K combined installs across 2 indexed listings; first seen Dec 30, 2026 (evening sweep)
**GitHub:** 2,668 stars, CC-BY-4.0 license, `main` branch, last pushed 2026-12-20, one skill per plugin folder (`learning-opportunities/skills/learning-opportunities/SKILL.md`, `orient/skills/orient/SKILL.md`), 22 files.
**Category:** Deliberate skill development and repo onboarding during agentic coding
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

Learning Opportunities, by Dr. Cat Hicks, is a Claude Code and Codex skill for deliberate skill development during AI-assisted coding. After significant architectural work (new files, schema changes, refactors), it offers optional 10-15 minute learning exercises built on evidence-based learning science, using prediction, generation, retrieval practice and spaced repetition. The companion skill, orient by Dr. Michael Mullarkey, generates a repo-specific orientation.md to onboard into an unfamiliar codebase.

The suite targets a known failure mode: AI coding tools can reduce user engagement in learning through the generation effect, fluency illusion and spacing effect. The exercises reintroduce active generation, retrieval practice, deliberate pauses and explicit metacognition, and the repository also ships a team experiment playbook (MEASURE-THIS.md).

## Installation

`npx skills add drcathicks/learning-opportunities` is the skills.sh listing command; the GitHub README itself carries no skills CLI line. The README documents Claude Code and Codex plugin marketplaces instead.

```bash
# Codex plugin marketplace
codex plugin marketplace add https://github.com/DrCatHicks/learning-opportunities.git
```

```text
/plugin marketplace add https://github.com/DrCatHicks/learning-opportunities.git
/plugin install learning-opportunities@learning-opportunities
```

Restart Claude Code after installing. For repo orientation, install the companion plugin with `/plugin install orient@learning-opportunities`, then run `/orient` (or `/orient showboat`) in the target repository and call `/learning-opportunities orient` to get two orientation lessons. Linux and macOS users can also install `learning-opportunities-auto` for a post-commit prompting hook; Windows needs extra setup.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| learning-opportunities | 901 | Deliberate skill development after architectural work: interactive exercises using prediction, generation, retrieval practice and spaced repetition, offered after new files, schema changes or refactors. |
| orient | 779 | Generates a repo-specific orientation.md with suggested lessons to onboard into an unfamiliar codebase; invoked directly when asked, not automatically. |

No indexed listings fall below the table cutoff; all 2 appear above.

## Why This Matters for Hermes Agents

Fast agentic coding optimizes for finished code, not for the human's growing understanding. The documented risks are specific: the generation effect (accepting generated code instead of generating your own), the fluency illusion (clean generated code reads as understood), and the spacing effect (machine velocity crowds out reflection). An agent that only ships output quietly makes its human operator worse over time.

This skill interrupts that pattern with short, opt-in exercises after real architectural work, and it pauses for the user's input rather than answering its own questions. For builders, that is a small, installable counterweight to the default always-produce-the-full-answer behavior, with a suppression rule that keeps it quiet after a declined exercise or two completed exercises in a session. The orient companion turns the same idea on codebase onboarding, sampling strategically instead of reading exhaustively.

## Usage

| You say | What happens |
|---|---|
| "Offer a learning exercise after this refactor" | Loads learning-opportunities and proposes a 10-15 minute exercise on the work just completed. |
| "Help me understand the design choices here" | Runs a generation or prediction exercise that surfaces why a design landed the way it did. |
| "Orient me to this new repository" | Generates an orientation.md with suggested lessons, then offers two lessons on core features. |
| "Walk me through this execution step by step" | Runs a trace-the-path exercise, predicting each transition before it happens. |
| "Give me a retrieval check-in" | Opens a spaced-retrieval check on what you remember from the last session. |

## Verification

Confirm the two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/drcathicks/learning-opportunities/main/learning-opportunities/skills/learning-opportunities/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/drcathicks/learning-opportunities/main/orient/skills/orient/SKILL.md | head -8
```

After installing, check the skill is present in the agent's plugin directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| learning-opportunities | Pass | Pass | Pass |
| orient | Warn | Pass | Pass |

Both sampled skills clear the Socket and Snyk scanners; orient carries a single Warn from the Gen Agent Trust Hub. There are no Fail cells, and both indexed listings are sampled, so coverage is complete for this small suite.

## Limitations

- Snapshot data, verified 2026-12-30: 1,680 combined installs across 2 indexed listings; 2,668 GitHub stars; CC-BY-4.0; last pushed 2026-12-20. Counts drift over time.
- The author tests and maintains Claude Code support; Codex and other runtimes are community-maintained and not independently verified.
- The skill prompts for learning rather than doing: it adds deliberate pauses, which can feel slower than default agentic coding by design.
- The install index uses lowercase `drcathicks` while the GitHub README links use `DrCatHicks`; GitHub resolves both.
- The MEASURE-THIS.md playbook measures are CC-BY-SA 4.0, separate from the repository's CC-BY-4.0 code license.

## Related

- [Education Agent Skills - 165 Teaching Skills](/hermes/skills/catalog/education-agent-skills-setup)
- [Kevintsai1202 Teaching Site Skills - Course Site Setup](/hermes/skills/catalog/kevintsai1202-teaching-site-skills-setup)
- [AI Engineering from Scratch - Course Tutor Skills Setup](/hermes/skills/catalog/ai-engineering-from-scratch-setup)
- [Learning Commons Agent Skills - K-12 Lesson Workflows Setup](/hermes/skills/catalog/learning-commons-org-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the plugins you need: the core skill, the optional auto-prompting hook, and orient are separate installs.
- Restart Claude Code after installing a plugin, or the skill will not activate.
- Add your known languages and learning goals so exercises start at the right level.
- Adjust the per-session exercise cap (default 2) and the trigger conditions in SKILL.md to match your workflow.
- Layer on MEASURE-THIS.md when you want to make a team experiment visible to leadership.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
