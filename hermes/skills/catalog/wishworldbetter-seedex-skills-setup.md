---
title: "Seedex Skills - Spark Brainstorming to Spec Setup"
description: "wishworldbetter/seedex-skills: 0.5K combined installs across 1 listing; the spark skill turns a vague idea into a written spec, then stops."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/wishworldbetter-seedex-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "brainstorming", "spec writing", "claude code"]
---

# Seedex Skills - Setup Guide

**Source:** [wishworldbetter/seedex-skills](https://www.skills.sh/wishworldbetter/seedex-skills) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 50 stars, MIT license, `main` branch, last pushed 2026-05-21, a single skill under `skills/spark/SKILL.md` with scripts and a visual companion, 12 files.
**Category:** Ideation and specification (brainstorming a vague idea into a written spec document, then stopping)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

wishworldbetter/seedex-skills publishes the spark skill, a standalone brainstorming-to-spec workflow. Spark turns a vague idea into a written spec document and then stops, with no auto-chaining into implementation planning or any other skill, so you decide what to do with the spec.

The skill is extracted from obra/superpowers (MIT licensed, original author Jesse Vincent) and modified to stop after delivering the spec, to remove cross-skill dependencies, and renamed to spark to avoid confusion with the original brainstorming skill.

## Installation

```bash
npx skills add wishworldbetter/seedex-skills --skill spark
```

This drops the skill into `~/.claude/skills/spark/`. To uninstall, run `rm -rf ~/.claude/skills/spark`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| spark | 549 | Explore intent and requirements through dialogue, then write a spec document to docs/spark/ and stop. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Most agents jump from a vague idea straight to code, committing to design decisions the user never approved. Spark forces the opposite discipline: ask one question at a time, propose approaches with tradeoffs, present the design in sections for approval, then write the spec and stop.

For builders, that boundary is reusable as a design pattern: separate the spec phase from the implementation phase so expensive or irreversible work only starts once the design is explicit and agreed. The stop-after-spec behaviour is the whole point of the modification over the original superpowers skill.

## Usage

| You say | What happens |
|---|---|
| "brainstorm an idea with me" | Spark asks one clarifying question at a time to pin down the idea. |
| "turn this idea into a spec" | Spark proposes 2 to 3 approaches with tradeoffs and a recommendation. |
| "write the design document" | Spark writes the final spec to docs/spark/YYYY-MM-DD-topic-design.md and commits it. |
| "what next after the spec?" | Spark stops and hands the spec path back; it does not auto-chain to implementation. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/wishworldbetter/seedex-skills/main/skills/spark/SKILL.md | head -20
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| spark | Pass | Pass | Pass |

The single indexed listing was sampled and every scanner returned Pass: 3 Pass, 0 Warn, 0 Fail.

## Limitations

- Snapshot data, verified 2026-12-24: 549 combined installs across 1 indexed listing; 50 GitHub stars; MIT; last pushed 2026-05-21. Counts drift over time.
- Spark deliberately stops after writing the spec; it will not plan or start implementation.
- It is a single-purpose skill, so a full workflow still needs planning and implementation skills downstream.
- The repo has not been pushed since May 2026, so the install count and behaviour may lag newer agent conventions.

## Related

- [Superpowers Skills - Claude Code Workflow Suite Setup](/hermes/skills/catalog/dorucioclea-superpowers-setup)
- [Superpowers ZH - Chinese AI Coding Skills Setup](/hermes/skills/catalog/jnmetacode-superpowers-zh-setup)
- [Claude Code Plugins by jschulte - Agent Skills Setup](/hermes/skills/catalog/jschulte-claude-plugins-setup)
- [KV0906 CC Skills - Design and Diagram Agent Suite Setup](/hermes/skills/catalog/kv0906-cc-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use spark when you want a written spec before any code, and pair it with a separate planning skill for the next phase.
- Expect one question at a time; answer honestly rather than rushing to a design.
- The spec lands at docs/spark/YYYY-MM-DD-topic-design.md and is committed, so it is easy to find and reference later.
- Since spark is extracted from superpowers, expect the dialogue style of that methodology.
- Review the approaches and recommendation before approving; spark waits for your sign-off.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
