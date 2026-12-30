---
title: "CS Basics - Algorithm and System Design Skills Setup"
description: "yennanliu/cs_basics: 0.4K combined installs across 18 listings; algorithm, data structure and system design skills for interview prep."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/yennanliu-cs_basics-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "algorithms", "system design", "interview prep"]
---

# CS Basics - Setup Guide

**Source:** [yennanliu/cs_basics](https://www.skills.sh/yennanliu/cs_basics) via skills.sh - 0.4K combined installs across 18 indexed listings; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 143 stars, no LICENSE file, `master` branch, last pushed 2026-12-28, skills live under `.claude/skills/<name>/SKILL.md` and are invoked as Claude Code slash commands, 15,518 files.
**Category:** Computer science fundamentals (algorithms, data structures, system design, interview prep)
**Quality Tier:** 🟠 Orange. 18 of 18 sampled skills, 3 scanners each: 50 Pass, 3 Warn, 1 Fail.

yennanliu/cs_basics is a large personal computer science study repository, described in its README as algorithm, data structure and system design learning material. It ships 18 indexed skill listings, most of them Claude Code slash-command skills under `.claude/skills/` that file LeetCode solutions, maintain the cheatsheet and FAQ trees, and coach FAANG-style interview prep.

Installs concentrate in five skills, while 13 listings sit at 1 install each, most of them the `lc-*` LeetCode maintenance skills. Two of the top five (java-python-code-reviewer and java-developer) are indexed by skills.sh but have no matching folder in the current repository tree.

## Installation

The GitHub README carries no `npx skills add` line. The skills.sh listing command is `npx skills add yennanliu/cs_basics`, and the skills themselves are Claude Code slash commands stored under `.claude/skills/`. The README shows them invoked from within Claude Code:

```bash
claude
/add-time-space BinarySearch
/add-time-space BFS
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| system-architecture | 86 | System design and architecture expert for scalable distributed systems, covering design interviews and case studies like Netflix, Twitter and Uber. |
| markdown-doc-writer | 78 | Technical documentation writer for clear, well-structured markdown on algorithms, system design, interview prep and code documentation. |
| java-python-code-reviewer | 77 | Listed by skills.sh but absent from the current repository tree; no SKILL.md or README entry describes it. |
| code-refactor-master | 75 | Code refactoring expert for Java and Python, eliminating code smells and applying clean code principles. |
| java-developer | 57 | Listed by skills.sh but absent from the current repository tree; no SKILL.md or README entry describes it. |

The remaining 13 indexed listings range from 1 to 1 installs.

## Why This Matters for Hermes Agents

Coding interview prep is a content-heavy workflow with a lot of mechanical upkeep: filing solutions, keeping cheatsheets in sync, tracking a spaced-repetition log, and re-translating notes into Traditional Chinese. This suite hands those chores to small, well-scoped skills, so a Hermes agent can file a LeetCode solution in the repo's exact layout, update a cheatsheet without breaking heading anchors, and log practice in the format the review planner reads. The heavier skills cover system design and code review, giving an agent grounded templates and interview rubrics instead of generic advice. The system-architecture and markdown-doc-writer skills are the most installed, and they map to the parts of the workflow a builder uses every day.

## Usage

| You say | What happens |
|---|---|
| "Add LC 239 in Java" | Loads lc-java and files the solution in the package its pattern owns, with the javadoc header and README link. |
| "File this problem into the cheatsheet" | Loads lc-cheatsheet and adds the problem to the right sheet, then re-translates the changed sections. |
| "Mock interview me on my solution" | Loads lc-coach and scores the solution on the six-point interviewer scale with a debrief packet. |
| "Log today's practice" | Loads lc-log and appends the session to the progress log the spaced-repetition schedule reads. |
| "Refactor this Java class" | Loads code-refactor-master and applies Java and Python refactoring patterns and clean code principles. |
| "Design a scalable system" | Loads system-architecture and works through architecture patterns and real-world case studies. |

## Verification

Confirm two skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/yennanliu/cs_basics/master/.claude/skills/system-architecture/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/yennanliu/cs_basics/master/.claude/skills/markdown-doc-writer/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| system-architecture | Pass | Pass | Pass |
| markdown-doc-writer | Pass | Pass | Pass |
| java-python-code-reviewer | Pass | Pass | Pass |
| code-refactor-master | Pass | Pass | Pass |
| java-developer | Fail | Pass | Pass |
| lc-zh-translate | Pass | Pass | Pass |
| lc-site-data | Pass | Pass | Pass |
| lc-python | Warn | Pass | Pass |
| lc-log | Pass | Pass | Pass |
| lc-java | Pass | Pass | Pass |
| lc-faq-add | Pass | Pass | Pass |
| lc-discussion | Pass | Pass | Warn |
| lc-coach | Pass | Pass | Pass |
| lc-cheatsheet | Pass | Pass | Pass |
| lc-algo-demo | Pass | Pass | Pass |
| lc-again | Pass | Pass | Pass |
| l3-core | Pass | Pass | Pass |
| add-time-space | Warn | Pass | Pass |

The sample covers all 18 indexed listings, with 50 Pass, 3 Warn and 1 Fail across the three scanners. java-developer fails the Gen Agent Trust Hub, lc-python and add-time-space carry Gen Agent Trust Hub warnings, and lc-discussion carries a Snyk warning. Re-check the skills.sh security pages before relying on any of these in production.

## Limitations

- Snapshot data, verified 2026-12-29: 386 combined installs across 18 indexed listings; 143 GitHub stars; no LICENSE file; last pushed 2026-12-28. Counts drift over time.
- The repository has no LICENSE file, so treat it as source-available rather than under a standard permissive license.
- Two indexed listings (java-python-code-reviewer and java-developer) have no matching folder in the current tree, so the install index outruns the tree.
- The tree also holds skill folders that are not in the install index (for example lc-sql, system-design-master and tech-doc-writer).
- The branch is `master`, not `main`, so keep `master` in any raw file URL.

## Related

- [ML System Design - Agent Review Skills Setup](/hermes/skills/catalog/ml-systemdesign-mlsystemdesign-setup)
- [Interview Coach - Job Search Coaching Skill Setup](/hermes/skills/catalog/noamseg-interview-coach-skill-setup)
- [The Job Interview Guide - Interview Prep Skills Setup](/hermes/skills/catalog/proyecto26-thejobinterviewguide-setup)
- [Cracked - Interview and Job Hunt Skills Setup](/hermes/skills/catalog/nishant-tiwari24-cracked-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Invoke the skills as slash commands (`/lc-java`, `/add-time-space`) inside Claude Code rather than by name.
- Ask for the result, not the skill name, and let the agent pick the right filing skill.
- Read a skill's trigger list in its SKILL.md, since many only fire on specific phrasings.
- Keep `master` in raw file URLs; the repository has not renamed its default branch.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
