---
title: "DeepSeek Harness - Everything-is-a-Plugin Setup"
description: "deepseek-ai/deepseek-harness: 1.8K combined installs across 42 indexed listings; agent skills from DeepSeek's everything-is-a-plugin harness."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/deepseek-ai-deepseek-harness-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "agent harness", "code review", "developer workflow"]
---

# DeepSeek Harness - Setup Guide

**Source:** [deepseek-ai/deepseek-harness](https://www.skills.sh/deepseek-ai/deepseek-harness) via skills.sh - 1.8K combined installs across 42 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 299,097 stars, MIT license, `master` branch, last pushed 2026-12-23, skills under `.agents/skills/<name>/SKILL.md` plus `packages/preset/agent-preset/skills/dsh-doc/SKILL.md`, 26,276 files.
**Category:** Agent harness / developer workflow (code review, CI, docs, UI)
**Quality Tier:** 🟠 Orange. 20 of 42 sampled skills, 3 scanners each: 53 Pass, 6 Warn, 1 Fail.

DeepSeek Harness (dsh) is DeepSeek AI's open-source agent harness, built on an everything-is-a-plugin architecture powered by Cordis. The indexed skills are the harness's own internal engineering skills: code review, prose standards, CI test reliability, stacked-PR merging, documentation, UI/UX and performance work.

These skills ship inside the harness repository and encode that codebase's own standards, ADRs and quality gates, which makes them most useful to contributors to deepseek-harness itself rather than as a general-purpose skill set.

## Installation

The README documents how to run the harness, not how to install the skills, so it carries no `npx skills add` line to copy. The skills.sh listing command is:

```bash
npx skills add deepseek-ai/deepseek-harness
```

To run the harness itself from npm, the README uses:

```bash
npx @deepseek-ai/dsh web
```

From a source checkout: `git clone https://github.com/deepseek-ai/deepseek-harness.git`, then `pnpm install`, `pnpm run build` and `pnpm dsh web`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| dsh-code-review | 167 | Orient a pull-request reviewer to the deepseek-harness standards: AGENTS.md conventions, defensive patterns, ADRs and quality gates. |
| dsh-find-simplifications | 148 | Find evidence-backed simplifications in code, APIs, config, tests and prose, and write or consolidate proposals to remove dead or duplicated behavior. |
| dsh-prose-standard | 136 | Write, review, trim or audit prose across Markdown, JSDoc, comments, prompts, diagnostics and UI strings. |
| dsh-trim-cot-leakage | 131 | Audit and fix prose that reads like leaked reasoning: dead citations, change narration, stack vantage and hedged planning residue. |
| dsh-pre-push-checks | 121 | Select the smallest tests and checks that cover an outgoing diff before pushing, instead of running the full suite. |
| dsh-translate-docs | 107 | Run the bilingual-document workflow: generated briefings, delegated translation and scoped pairing verification. |
| dsh-archive-agent-notes | 107 | Add, audit, prune, archive and restore Agent Notes, applying the archived/{kind} triplet and manifest rules. |
| record-browser-gif | 103 | Record browser or Web UI demos as optimized GIFs and attach them to a pull request with gh --attach. |
| dsh-merging-stacked-prs | 101 | Land a stack of dependent GitHub PRs onto master using GitHub's official stacked-PR feature. |
| dsh-doc | 92 | Answer facts about DeepSeek Harness itself: features, settings, plugins, agent presets, tools and Cordis APIs. |
| dsh-ci-test-reliability | 66 | Design, review and diagnose tests that can fail nondeterministically under CI concurrency, clocks, state, subprocesses or teardown. |
| dsh-client-ui-ux | 61 | Design and review user-visible UI: alignment, spacing, icons, geometry and interaction. |
| dsh-speed-up-perf | 58 | Investigate and optimize performance, and turn PR evidence into measured, behavior-preserving fixes. |
| dsh-create-upgrade-guide | 44 | Write or update docs/upgrade-guide entries when a change breaks an externally perceptible surface. |
| dsh-responsive-ui | 39 | Design, implement or review responsive client layouts, mobile and touch detection, truncation, tooltips and focus. |
| agent-experience | 37 | Make tool definitions and skills discoverable and context-efficient when writing model-facing tools or multi-step workflows. |

The remaining 26 indexed listings range from 1 to 35 installs.

## Why This Matters for Hermes Agents

This suite is a worked example of how a serious agent-harness team encodes its own engineering standards into skills, so it reads as both tooling and reference. The review, prose and simplification skills show a pattern worth copying: each skill is one narrow responsibility with an explicit trigger and a concrete standard, not a vague style guide. dsh-pre-push-checks and dsh-merging-stacked-prs target two of the most error-prone agent workflows, selecting minimal test coverage and landing dependent PRs correctly. The skills are honest about scope, too: dsh-doc grants facts but no permission to change files. Note that these are internal skills for the harness repo, so a Hermes agent will find the most direct value in the patterns rather than the repo-specific rules.

## Usage

| You say | What happens |
|---|---|
| "Review this deepseek-harness PR" | dsh-code-review orients the reviewer to the repo's standards, ADRs and quality gates. |
| "What checks should I run before pushing?" | dsh-pre-push-checks selects the smallest tests that cover the outgoing diff. |
| "Is there a simpler way to write this?" | dsh-find-simplifications hunts for dead, duplicated or speculative code and writes a proposal. |
| "Record a GIF of this UI flow" | record-browser-gif captures an optimized GIF and attaches it to the PR. |
| "Land this stack of PRs" | dsh-merging-stacked-prs uses GitHub's stacked-PR feature to merge the chain onto master. |
| "Trim the AI tells from this doc" | dsh-trim-cot-leakage removes leaked-reasoning residue and hedged planning text. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/deepseek-ai/deepseek-harness/master/.agents/skills/dsh-code-review/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/deepseek-ai/deepseek-harness/master/packages/preset/agent-preset/skills/dsh-doc/SKILL.md | head -20
```

Most skills live under `.agents/skills/<name>/SKILL.md`; dsh-doc lives under `packages/preset/agent-preset/skills/`. Confirm the directory before relying on a listing.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| dsh-code-review | Pass | Pass | Warn |
| dsh-find-simplifications | Pass | Pass | Pass |
| dsh-prose-standard | Pass | Pass | Pass |
| dsh-trim-cot-leakage | Pass | Pass | Pass |
| dsh-pre-push-checks | Pass | Pass | Warn |
| dsh-translate-docs | Pass | Pass | Pass |
| dsh-archive-agent-notes | Pass | Pass | Pass |
| record-browser-gif | Pass | Pass | Pass |
| dsh-merging-stacked-prs | Pass | Pass | Warn |
| dsh-doc | Pass | Pass | Fail |
| dsh-ci-test-reliability | Pass | Pass | Warn |
| dsh-client-ui-ux | Pass | Pass | Pass |
| dsh-speed-up-perf | Pass | Pass | Warn |
| dsh-create-upgrade-guide | Pass | Pass | Pass |
| dsh-responsive-ui | Pass | Pass | Pass |
| agent-experience | Pass | Pass | Pass |
| dsh-error-handling | Pass | Pass | Pass |
| dsh-session-projection | Pass | Pass | Pass |
| dsh-official-plugin-artwork | Pass | Pass | Pass |
| cordis-styling-nitpicking | Pass | Pass | Warn |

The sample covers 20 of 42 indexed listings. One skill carries a Snyk Fail (dsh-doc) and six carry a Snyk Warn (dsh-code-review, dsh-pre-push-checks, dsh-merging-stacked-prs, dsh-ci-test-reliability, dsh-speed-up-perf, cordis-styling-nitpicking); the rest pass. The other 22 indexed listings have no parsed verdicts.

## Limitations

- Snapshot data, verified 2026-12-23: 1,827 combined installs across 42 indexed listings; 299,097 GitHub stars; MIT; last pushed 2026-12-23. Counts drift over time.
- Only 20 of 42 listings have skills.sh security verdicts; the other 22 carry no parsed verdicts.
- The harness is in developer preview with documented compatibility-breaking changes; treat these skills as internal tooling, not stable.
- Most of the 42 listings carry no per-skill description in the repository tree, and the skills are internal engineering skills for the deepseek-harness repo itself.
- The skills live in two places (.agents/skills/ and packages/preset/agent-preset/skills/), so a single skills add may not surface every listing.

## Related

- [Anthropic Skills - Official Agent Skills Repository](/hermes/skills/catalog/anthropics-skills-setup)
- [Dotneet Claude Code Marketplace - Plugin Collection Setup](/hermes/skills/catalog/dotneet-claude-code-marketplace-setup)
- [Agent Flywheel Mega-Toolkit Setup Guide](/hermes/skills/catalog/agent-flywheel-setup)
- [Claude Night Market - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/athola-claude-night-market-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- These are the harness's own engineering skills; they are most valuable if you contribute to deepseek-harness.
- Prefer dsh-pre-push-checks before any push to avoid reflexively running the full repository suite.
- For PRs that change user-visible UI, record-browser-gif expects a GIF recorded from the PR's real server and model flow.
- Read each SKILL.md frontmatter before relying on a skill; 22 listings have no parsed security verdicts.
- Expect the layout to drift in developer preview; confirm the skill path in the current tree before installing.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
