---
title: "Bostonaholic Skills - Coding Agent Workflow Setup"
description: "bostonaholic/skills: 6.1K combined installs across 79 listings; 79 skills for building software with coding agents, from PR review to token audits."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bostonaholic-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "code review", "prompting", "workflow"]
---

# Bostonaholic Skills - Setup Guide

**Source:** [bostonaholic/skills](https://www.skills.sh/bostonaholic/skills) via skills.sh - 6.1K combined installs across 79 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 5 stars, MIT license, `main` branch, last pushed 2026-12-20, 79 skills under `skills/` each with a `SKILL.md` (1,815 files).
**Category:** Software development workflow skills
**Quality Tier:** 🟠 Orange. 20 of 79 sampled skills, 3 scanners each: 47 Pass, 12 Warn, 1 Fail.

Bostonaholic Skills is a personal skills collection for building software with coding agents. The suite is a large, cohesive workflow library: most of the 79 listings cover the day-to-day mechanics of shipping code with an agent, from reading and explaining diffs to addressing PR feedback, landing merges and trimming the skills themselves.

The collection is notable for its discipline around triggers and scope. Each skill states exactly when it should fire, and many carry explicit "never infer" clauses and cross-references to the neighbouring skill that owns the adjacent job. The skills also self-audit: token usage, security, tech debt, complexity and tests all get their own review skill.

## Installation

The repo README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add bostonaholic/skills
```

The README installs through the Claude Code plugin marketplace instead:

```text
/plugin install bostonaholic --marketplace bostonaholic/skills
```

It also points agents at the repo's `AGENTS.md` and `INSTALL.md` for the full set of instructions.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| auditing-agent-token-usage | 118 | Audits Claude Code and Codex session logs for token and context cost. |
| explaining-code | 114 | Explains code or code changes in plain language. |
| explaining-architecture | 114 | Explains how a subsystem or runtime path works, with a file map. |
| configuring-zsh | 114 | Edits zsh startup files and dotfiles source for env vars, PATH entries, aliases and functions. |
| writing-system-prompts | 112 | Writes and reviews system prompts with a fixed section order and checklist. |
| reviewing-design-docs | 112 | Reviews a design doc or RFC adversarially in fresh-context subagents. |
| drawing-mermaid-diagrams | 112 | Writes, edits and debugs Mermaid diagrams of any type. |
| addressing-pr-comments | 112 | Triages open PR feedback and carries out each recommendation. |
| proving-claims | 110 | Proves or disproves claims by trying to falsify each one. |
| learning-from-mistakes | 110 | Codifies the latest correction as a rule in the skill or plugin that went wrong. |
| landing-prs | 110 | Lands a reviewed PR: rebases, pre-merge steps, then squash-merge. |
| cutting-skills | 110 | Trims a skill to its behavioral core and narrows over-broad triggers. |
| investigating-design-rationale | 109 | Answers why code is shaped as it is, rating each claim's evidence. |
| improving-prompts | 109 | Compresses and clarifies an existing LLM prompt without losing instructions. |
| grooming-backlogs | 109 | Grooms a GitHub Projects backlog, verifying issues against the code. |
| attaching-pr-screenshots | 109 | Uploads images and videos to a PR body through GitHub's attachment pipeline. |

The remaining 63 indexed listings range from 1 to 108 installs.

## Why This Matters for Hermes Agents

Shipping code with an agent still breaks down into the same small jobs: read the diff, explain the change, address the feedback, prove the claim, land the merge. Bostonaholic Skills turns each of those jobs into a named, triggered skill, so the agent reaches for a repeatable procedure instead of improvising.

The trigger discipline is the part worth copying. Every skill declares its own entry conditions and, just as often, the jobs it must not do, with a pointer to the sibling skill that owns that work. That boundary work is what keeps a large suite from firing the wrong skill on the wrong task.

The self-audit set is a second useful pattern: dedicated skills for token usage, repository security, Rails tech debt, complexity and tests make the agent's own output the subject of review. Builders assembling their own skill packs can lift the "never infer" clause pattern directly.

## Usage

| You say | What happens |
|---|---|
| "Explain this PR" | Loads `explaining-code` and breaks the diff down in plain language. |
| "Why is this subsystem built this way?" | Loads `investigating-design-rationale` and rates each claim's evidence. |
| "Address the PR comments" | Loads `addressing-pr-comments`, verifies each thread and applies the recommendations. |
| "Ship it" | Loads `landing-prs` and rebases, runs pre-merge steps and squash-merges. |
| "Audit token usage" | Loads `auditing-agent-token-usage` and reports model routing and context costs. |
| "Cut this skill" | Loads `cutting-skills` and trims the SKILL.md to its behavioral core. |
| "Draw an ERD for this schema" | Loads `drawing-mermaid-diagrams` and writes or fixes the Mermaid source. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/bostonaholic/skills/main/skills/auditing-agent-token-usage/SKILL.md | head -12
```

After installing, confirm the skill directory landed in your agent's skills directory and that the `name` in its frontmatter matches the listing.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| auditing-agent-token-usage | Pass | Pass | Pass |
| explaining-code | Pass | Pass | Warn |
| explaining-architecture | Pass | Pass | Pass |
| configuring-zsh | Pass | Pass | Warn |
| writing-system-prompts | Pass | Pass | Pass |
| reviewing-design-docs | Pass | Pass | Warn |
| drawing-mermaid-diagrams | Pass | Pass | Pass |
| addressing-pr-comments | Pass | Pass | Warn |
| proving-claims | Pass | Pass | Warn |
| learning-from-mistakes | Pass | Pass | Warn |
| landing-prs | Pass | Pass | Fail |
| cutting-skills | Pass | Pass | Warn |
| investigating-design-rationale | Pass | Pass | Warn |
| improving-prompts | Pass | Pass | Warn |
| grooming-backlogs | Pass | Pass | Warn |
| attaching-pr-screenshots | Pass | Pass | Warn |
| simplifying-ruby-code | Pass | Pass | Pass |
| merging-dependabot-prs | Pass | Pass | Warn |
| hillclimbing | Pass | Pass | Pass |
| fixing-root-causes | Pass | Pass | Pass |

The sample covers 20 of 79 listings. Every sampled skill carries a Pass on the Gen Agent Trust Hub and a Pass on Socket; 12 carry a Snyk Warn and `landing-prs` carries a Snyk Fail. The skills that touch GitHub automation, token auditing and shell configuration are the ones to read most closely before production use.

## Limitations

- Snapshot data, verified 2026-12-19: 6,069 combined installs across 79 indexed listings; 5 GitHub stars; MIT license; last pushed 2026-12-20. Counts drift over time.
- The README frames the suite around the Claude Code plugin marketplace; the skills.sh listing covers the same skills but the install paths differ.
- Several skills are repository-specific to the author's Ruby and Rails workflow, so a subset carries limited value outside that stack.
- One sampled skill (`landing-prs`) carries a Snyk Fail; the security verdicts were sampled on 20 of the 79 listings, not the whole suite.

## Related

- [Khasky Agent Skills - Code Review and Debug Suite Setup](/hermes/skills/catalog/khasky-awesome-agent-skills-setup)
- [testbud Skills - Agent Harness Testing Setup](/hermes/skills/catalog/zernie-testbud-setup)
- [Alan Skills - Plan, Test and Review PRs](/hermes/skills/catalog/alan-skills-setup)
- [NestJS Skills - Seven Agent Skills for NestJS Setup](/hermes/skills/catalog/amirtaherkhani-nestjs-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the trigger and "never infer" lines of any skill before wiring it into your workflow; they are the routing logic of the suite.
- Follow the cross-references between skills instead of forcing one skill to do a sibling's job.
- Use `cutting-skills` on your own imported skills to keep their context cost down.
- Pair `proving-claims` with `landing-prs` before merging anything that rests on a claim you have not verified.
- Treat `landing-prs` as a demonstration of workflow, and re-check its Snyk verdict before adopting it verbatim.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
