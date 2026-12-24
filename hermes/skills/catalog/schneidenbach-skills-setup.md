---
title: "Schneidenbach Skills - Reusable Agent Skill Suite Setup"
description: "schneidenbach/skills: 3.8K combined installs across 14 listings; a central collection of reusable skills for grilling, code review and QA."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/schneidenbach-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "code review", "domain modeling", "quality assurance"]
---

# Schneidenbach Skills - Setup Guide

**Source:** [schneidenbach/skills](https://www.skills.sh/schneidenbach/skills) via skills.sh - 3.8K combined installs across 14 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 28 stars, MIT license, `main` branch, last pushed 2026-12-07, one folder per skill under `skills/<name>/SKILL.md` with per-skill agent and reference files, 47 files.
**Category:** Developer workflow skills for grilling, code review, domain modeling and quality assurance
**Quality Tier:** 🟠 Orange. 14 of 14 sampled skills, 3 scanners each: 35 Pass, 5 Warn, 2 Fail.

schneidenbach/skills is a small, central collection of reusable agent skills used almost daily by its author. It clusters around four themes: grilling (relentless interviews that stress-test a plan or design), adversarial code review via the Codex and Claude Code CLIs, domain modeling (sharpening terminology, maintaining a CONTEXT.md, and recording architectural decisions), and relentless quality assurance.

The author's favorites are grill-me and grill-with-docs. The grilling and domain-modeling workflows are derived from Matt Pocock's skills collection, and the repo exists as a convenient single install source for all of them. Several skills are user-invoked only (revu, showoff) and spencer-approved-frontends is explicitly not meant to auto-trigger unless asked.

## Installation

Install from the skills.sh listing:

```bash
npx skills@latest add schneidenbach/skills
```

The README carries no other install command. The repo is a plain collection of skills, so you can also clone it and copy the folders you want into `.claude/skills/` or `.agents/skills/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| grill-me | 457 | Start a grilling session: a relentless interview to sharpen a plan or design. |
| grill-with-docs | 456 | Run a grilling session while maintaining the domain glossary and architectural decisions. |
| grilling | 454 | Stress-test a plan, decision or idea by asking questions in dependency-ready rounds. |
| domain-modeling | 447 | Sharpen domain terminology, maintain CONTEXT.md, and record durable architectural decisions. |
| relentless-quality-assurance | 251 | Relentlessly test recent code changes for edge cases and security issues without fixing them. |
| codex-code-review | 245 | Run an adversarial code review with Codex CLI as the external reviewer. |
| claude-code-review | 243 | Run an adversarial code review with Claude Code CLI as the external reviewer. |
| relentless-quality-assurance-and-fixes | 237 | Run relentless QA, then fix the bugs and critical issues it uncovers. |
| spencer-approved-frontends | 229 | Apply Spencer's dense, neutral, system-font house style to web UI work. |
| prototype | 218 | Build a throwaway logic or UI prototype to answer a focused design question. |
| research | 213 | Investigate a question against high-trust primary sources and capture findings in the repo. |
| wayfinder | 201 | Map work too large for one agent session as a navigable set of decision tickets. |
| revu | 160 | Open a local PR-style review window for the session's changes and send comments back. |
| showoff | 12 | Produce a narrated MP4 presenting the session's changes with UI flows and diagrams. |

No indexed listings fall below the threshold; all 14 appear above.

## Why This Matters for Hermes Agents

The most expensive failure mode in agent work is a plan that survives until someone actually pokes at it. The grilling skills turn that into a repeatable interview: they ask questions in dependency-ready rounds and force the unstated assumptions to the surface before code gets written. For a Hermes agent, that means loading a skill instead of improvising a critique.

The adversarial review pair is notable for being provider-external: codex-code-review and claude-code-review shell out to a different model's CLI to review the code, so the reviewer is not the same model that wrote it. That is a cheap second opinion and a real hedge against same-model blind spots. domain-modeling and wayfinder address the planning half, capturing durable decisions and mapping work too big for one session.

The collection is small enough to be auditable, MIT licensed, and the author's own favorites are flagged in the README, which makes it a reasonable starter kit for a builder who wants a few high-value workflow skills rather than a large catalog.

## Usage

| You say | What happens |
|---|---|
| "Grill me on this plan before I build it." | grill-me loads and starts a relentless interview to sharpen the plan. |
| "Grill me and record ADRs as we go." | grill-with-docs loads and maintains the glossary and decision log during the interview. |
| "Review my PR before I push." | codex-code-review or claude-code-review loads and runs the external CLI as an adversarial reviewer. |
| "Sharpen our domain terms and write the CONTEXT.md." | domain-modeling loads and records durable terminology and decisions. |
| "Test my recent changes for edge cases but do not fix anything." | relentless-quality-assurance loads and reports issues without touching the code. |
| "Map out this large piece of work into decision tickets." | wayfinder loads and breaks the work into a navigable ticket map. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/schneidenbach/skills/main/skills/grill-me/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/schneidenbach/skills/main/skills/domain-modeling/SKILL.md | head -12
```

After installing, read a skill's frontmatter to confirm its trigger wording; revu and showoff are slash-command only and will not fire from prose.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| grill-me | Pass | Pass | Pass |
| grill-with-docs | Pass | Pass | Pass |
| grilling | Pass | Pass | Warn |
| domain-modeling | Pass | Pass | Pass |
| relentless-quality-assurance | Pass | Pass | Pass |
| codex-code-review | Fail | Pass | Pass |
| claude-code-review | Pass | Pass | Warn |
| relentless-quality-assurance-and-fixes | Pass | Pass | Fail |
| spencer-approved-frontends | Pass | Pass | Pass |
| prototype | Pass | Pass | Pass |
| research | Pass | Pass | Pass |
| wayfinder | Pass | Pass | Warn |
| revu | Pass | Pass | Warn |
| showoff | Pass | Pass | Warn |

All 14 indexed listings were sampled: 35 Pass, 5 Warn and 2 Fail across the three scanners. The two Fails are a Gen Agent Trust Hub verdict on codex-code-review and a Snyk verdict on relentless-quality-assurance-and-fixes, both worth reviewing before you let those skills touch production code.

## Limitations

- Snapshot data, verified 2026-12-24: 3,823 combined installs across 14 indexed listings; 28 GitHub stars; MIT; last pushed 2026-12-07. Counts drift over time.
- The code-review skills shell out to external CLIs (Codex or Claude Code), so they need those CLIs installed and authenticated on the machine.
- revu and showoff are user-invoked only: revu needs the revu binary, and showoff needs Node, Playwright and ffmpeg.
- spencer-approved-frontends is a personal house style and is explicitly not meant to auto-trigger; it may not fit other people's taste.
- The grilling and domain-modeling workflows are derived from Matt Pocock's skills, so their behavior overlaps with that upstream collection.

## Related

- [Alexander Zuev Agent Skills - Architecture Setup](/hermes/skills/catalog/alexander-zuev-agent-skills-setup)
- [ARIS Skills - Autonomous ML Research Setup](/hermes/skills/catalog/auto-claude-code-research-in-sleep-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [Macfair - Mac Setup and Claude Skills Suite](/hermes/skills/catalog/cerico-macfair-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with grill-me and grill-with-docs; the author flags them as the favorites and they need no external tools.
- Use codex-code-review or claude-code-review to get a second opinion from a different model than the one that wrote the code.
- Run relentless-quality-assurance first, then relentless-quality-assurance-and-fixes only when you are ready to let it change code.
- Only invoke spencer-approved-frontends when a dense, neutral, system-font UI is actually wanted; it overrides a general frontend style.
- Read the debate-protocol reference inside each review skill to see how the adversarial pass is structured.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
