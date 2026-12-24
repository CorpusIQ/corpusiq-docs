---
title: "Windyd Skills - Real Engineering Workflow Setup"
description: "windyd/skills: 8.0K combined installs across 45 listings; engineering and productivity skills for TDD, code review, grilling and domain modeling."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/windyd-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "software engineering", "tdd", "code review", "claude code"]
---

# Windyd Skills - Setup Guide

**Source:** [windyd/skills](https://www.skills.sh/windyd/skills) via skills.sh - 8.0K combined installs across 45 indexed listings; first seen Dec 24, 2026 (morning sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-12-17, one skill per folder under `skills/<category>/<name>/SKILL.md` across engineering, productivity, misc and in-progress groups, 694 files.
**Category:** Software engineering and product workflow skills (test-driven development, code review, issue triage, domain modeling, grilling and handoff).
**Quality Tier:** 🟠 Orange. 20 of 45 sampled skills, 3 scanners each: 49 Pass, 9 Warn, 2 Fail.

windyd/skills is a catalog of small, composable agent skills for real engineering rather than vibe coding, taken from the author's own daily `.claude` directory. The skills split into engineering (code work) and productivity (general workflow) groups, and each one is designed to be small, easy to adapt, and model-agnostic, working with any coding agent.

Two threads stand out. The grilling family (grill-me, grilling, grill-with-docs) runs a relentless interview that aligns the agent with the user before any code is written, and setup-matt-pocock-skills configures a repo for the rest of the engineering skills. The author targets Claude Code and Codex, with a Claude Code plugin and a skills.sh route.

## Installation

Install the skills from the skills.sh listing:

```bash
npx skills@latest add windyd/skills
```

The installer lets you choose which skills to take; make sure setup-matt-pocock-skills is one of them. As a Claude Code plugin, run `claude plugin marketplace add windyd/skills` then `claude plugin install windyd-skills@windyd`, or the same two steps as `/plugin marketplace add windyd/skills` and `/plugin install windyd-skills@windyd` from inside a session. Pick one route rather than both, since installing both leaves every skill present twice. Pull newer versions later with `npx skills update`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| tdd | 324 | Test-driven development: build features and fix bugs test-first with a red-green-refactor loop. |
| grill-me | 324 | A relentless interview to sharpen a plan or design before you build it. |
| to-tickets | 323 | Break a plan or spec into tracer-bullet tickets that each declare their blocking edges. |
| grilling | 323 | The reusable interview primitive behind the other grilling skills. |
| grill-with-docs | 323 | A grilling session that also writes ADRs and glossary entries as it goes. |
| codebase-design | 323 | Shared vocabulary for designing deep modules behind a small, clean interface. |
| ask-matt | 323 | Router that says which skill or flow fits the situation. |
| wayfinder | 322 | Plan work too big for one session as a shared map of decision tickets. |
| triage | 322 | Move issues and PRs through a triage state machine and write agent-ready briefs. |
| domain-modeling | 322 | Build and sharpen the project domain model, glossary and ADRs. |
| code-review | 322 | Two-axis review of changes since a fixed point: Standards and Spec. |
| to-spec | 322 | Turn the current conversation into a spec and publish it to the issue tracker. |
| teach | 322 | Teach a new skill or concept over multiple sessions in the current workspace. |
| setup-matt-pocock-skills | 322 | Configure the repo for the engineering skills: tracker, labels, domain docs. |
| improve-codebase-architecture | 322 | Scan for deepening opportunities, show an HTML report, then grill through one. |
| prototype | 321 | Build a throwaway prototype to answer a design question. |
| handoff | 321 | Compact the conversation into a handoff document for another agent. |
| research | 321 | Investigate a question against primary sources into a cited Markdown file. |
| implement | 321 | Build the work described by a spec or set of tickets. |
| diagnosing-bugs | 321 | Disciplined diagnosis loop for hard bugs and performance regressions. |

The remaining 25 indexed listings range from 1 to 197 installs.

## Why This Matters for Hermes Agents

Agents make two classic failure modes worse: they build what they think you want, and they accelerate how fast a codebase turns into a ball of mud. These skills package the countermeasures as loadable discipline instead of a process that owns the whole session. The grilling family aligns the agent with the user before any code is written, while codebase-design and improve-codebase-architecture attack entropy directly.

The split between user-invoked skills (reachable only when typed, like grill-me) and model-invoked skills (loadable automatically, like tdd and diagnosing-bugs) maps onto how a Hermes agent should budget context: carry the router plus the specialists a task needs, not all forty-five at once. Every skill is small and composable, so a project can copy only what it uses and pull updates with one command.

## Usage

| You say | What happens |
|---|---|
| "Review my branch against the spec" | code-review runs the Standards and Spec reviews in parallel and reports them side by side. |
| "Grill me before I build this" | grill-me interviews you relentlessly until every branch of the design tree is resolved. |
| "Break this plan into tickets" | to-tickets splits the plan into tracer-bullet tickets with blocking edges, on your tracker. |
| "Debug this flaky test" | diagnosing-bugs runs the minimise, hypothesise, instrument, fix and regression-test loop. |
| "Design a deep module for this" | codebase-design applies the deep-module vocabulary to the interface and the seam. |
| "Hand off this session to another agent" | handoff compacts the conversation into a document the next agent can pick up. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/windyd/skills/main/skills/engineering/tdd/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/windyd/skills/main/skills/productivity/grill-me/SKILL.md | head -8
```

After installing, run setup-matt-pocock-skills once per repo to configure the issue tracker and labels, then confirm the skills appear under `.claude/skills/` or `.agents/skills/`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| tdd | Pass | Pass | Pass |
| grill-me | Pass | Pass | Pass |
| to-tickets | Pass | Pass | Warn |
| grilling | Pass | Pass | Warn |
| grill-with-docs | Pass | Pass | Pass |
| codebase-design | Pass | Pass | Pass |
| ask-matt | Pass | Pass | Warn |
| wayfinder | Pass | Pass | Warn |
| triage | Warn | Pass | Warn |
| domain-modeling | Pass | Pass | Pass |
| code-review | Pass | Pass | Warn |
| to-spec | Pass | Pass | Pass |
| teach | Pass | Pass | Pass |
| setup-matt-pocock-skills | Pass | Pass | Pass |
| improve-codebase-architecture | Pass | Pass | Fail |
| prototype | Pass | Pass | Pass |
| handoff | Pass | Pass | Pass |
| research | Pass | Pass | Warn |
| implement | Pass | Pass | Warn |
| diagnosing-bugs | Pass | Pass | Fail |

The sample covers 20 of 45 indexed listings: 49 Pass, 9 Warn and 2 Fail across the three scanners. Two skills carry a Snyk Fail (improve-codebase-architecture and diagnosing-bugs), so read their skills.sh security pages before relying on them. The remaining 25 listings were not sampled.

## Limitations

- Snapshot data, verified 2026-12-24: 8,007 combined installs across 45 indexed listings; 0 GitHub stars; MIT; last pushed 2026-12-17. Counts drift over time.
- The repository has no stars yet, and the security verdicts cover only 20 of 45 listings.
- The verification and formal-verification skills come from Lauren Tan's pstack, pinned to a specific commit, so upstream fixes do not arrive automatically.
- The install index outruns the visible categories: several in-progress and misc skills sit outside the main engineering and productivity groups.
- statechart ships a large Lean and TLA+ test corpus, so the repository is heavier than a pure skill set.

## Related

- [Matt Pocock Skills - Engineering Workflows Setup](/hermes/skills/catalog/timschoch-mattpocock-skills-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [codebase-design - Deep Module Design Vocabulary](/hermes/skills/catalog/codebase-design-setup)
- [rar-skills (robsonrung) - Agent Engineering Skills Setup](/hermes/skills/catalog/rar-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run setup-matt-pocock-skills once per repo before using the other engineering skills.
- Load grill-with-docs instead of grill-me when you also want the glossary and ADRs built as you go.
- Copy only the skills a project needs; each is small and composable, and `npx skills update` pulls newer versions.
- Pick one install route (the Claude Code plugin or skills.sh), not both, to avoid every skill appearing twice.
- Treat codebase-design and domain-modeling as a pair: the vocabulary feeds the glossary and the ADRs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
