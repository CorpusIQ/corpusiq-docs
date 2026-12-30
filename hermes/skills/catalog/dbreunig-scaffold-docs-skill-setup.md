---
title: "Scaffold Docs - Technical Documentation Skill Setup"
description: "dbreunig/scaffold-docs-skill: 0.2K combined installs across 1 listing; a skill for writing technical docs for human readers in reviewable passes."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/dbreunig-scaffold-docs-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "documentation", "technical writing", "docs generation", "content workflow"]
---

# Scaffold Docs - Setup Guide

**Source:** [dbreunig/scaffold-docs-skill](https://www.skills.sh/dbreunig/scaffold-docs-skill) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 29, 2026 (evening sweep)
**GitHub:** 101 stars, no LICENSE file, `main` branch, last pushed 2026-06-23, SKILL.md at the repo root with `phases/` and `references/`, 15 files.
**Category:** Technical documentation (three-tier docs, audience-first writing, iterative review passes)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

scaffold-docs is a single skill by dbreunig for writing technical documentation for human readers. It builds a three-tier documentation set (Getting Started, Diving Deeper, Reference) in passes: structure first, then headers and topic sentences, then full prose, pausing for the author's review between each pass.

The skill bakes in audience-first writing, building the reader's mental model before enumerating API surface, explaining why over what, and applying Strunk & White prose standards. A .scaffold-docs.yml file records the audience and the commit the docs were last synced to, so later refreshes diff the code since that commit.

## Installation

The GitHub README carries no `npx skills add` line; it documents copying or symlinking the folder into the Claude Code skills directory:

```
~/.claude/skills/scaffold-docs/
```

skills.sh lists the skill under `npx skills add dbreunig/scaffold-docs-skill`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| scaffold-docs | 217 | Write technical documentation for human readers in passes, with author review between each pass. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

For Hermes agents, documentation is one of the harder tasks to get right because structure, empathy and quality writing do not come from a model alone. scaffold-docs encodes the process as passes with human approval gates, so an agent does not dump a full reference manual in one shot; it builds structure, gets review, then fills in prose.

The skill records what matters for maintenance: the target audience and the last commit the docs were synced to. When code changes, the refresh pass diffs since that commit and proposes doc edits in order, so documentation stays aligned with the code rather than rotting.

## Usage

| You say | What happens |
|---|---|
| "Write the docs for my library" | Starts scaffold-docs and builds Getting Started, Diving Deeper and Reference in reviewable passes. |
| "Refresh the docs after the API changed" | Loads scaffold-docs and diffs the code since the last synced commit, proposing edits per section. |
| "Write for API users, not contributors" | Sets the primary audience and shapes narrative, framing and what to skip around it. |
| "Explain why this works the way it does" | Uses code comments, naming and code smells as evidence of design intent in the prose. |
| "Just get me started" | Loads scaffold-docs and prioritises the Getting Started tutorial, where agents need the most help. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/dbreunig/scaffold-docs-skill/main/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| scaffold-docs | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings, with 3 Pass, 0 Warn and 0 Fail across the three scanners.

## Limitations

- Snapshot data, verified 2026-12-29: 217 combined installs across 1 indexed listing; 101 GitHub stars; no LICENSE file; last pushed 2026-06-23. Counts drift over time.
- The repository has no LICENSE file, so treat it as unreviewed for redistribution until you confirm terms with the author.
- The skill is process guidance only; prose quality still depends on human discernment and style, especially in Getting Started.
- Installation is documented as a manual copy or symlink into the Claude Code skills directory; there is no packaged install route.

## Related

- [Documentation Governance - Docs Skill for Agents Setup](/hermes/skills/catalog/mercatorproj-documentation-governance-setup)
- [Compare Docs - Document Comparison Skill Setup](/hermes/skills/catalog/lennonli-compare-docs-setup)
- [Mintlify Docs Skills - Documentation Platform Setup](/hermes/skills/catalog/mintlify-docs-skills-setup)
- [Callicrate Skills - AGENTS.md & Documentation Authoring](/hermes/skills/catalog/callicrate-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Spend most of your review time on Getting Started; that is where agents need the most help.
- Ask the skill to update the docs after a code change so it diffs from the recorded commit instead of rewriting.
- Name a primary audience up front; secondary audiences are kept in mind but never outrank the primary.
- Treat the .scaffold-docs.yml file as the source of truth for audience and last-synced commit.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
