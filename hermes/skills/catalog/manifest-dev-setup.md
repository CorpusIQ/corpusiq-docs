---
title: "Manifest Dev - Spec-Driven Agent Workflow Setup"
description: "Setup guide for doodledood/manifest-dev: 9.4K combined installs across 55 listings; define, do and figure-out workflow skills for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/manifest-dev-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "spec-driven development", "agent workflow", "coding agent"]
---

# Manifest Dev - Spec-Driven Agent Workflow Setup

**Source:** [doodledood/manifest-dev](https://www.skills.sh/doodledood/manifest-dev) via skills.sh - 9.4K combined installs across 55 indexed listings; first seen December 2026 (Dec 14, 2026 morning sweep)

**GitHub:** 80 stars, MIT license, `main` branch, last pushed 2026-12-13. Skills live under `claude-plugins/manifest-dev/skills/<name>/SKILL.md` and `claude-plugins/manifest-dev-tools/skills/<name>/SKILL.md`, with generated Codex copies under `dist/codex/plugins/`.

**Category:** Spec-driven agent workflow

**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 44 Pass, 12 Warn, 4 Fail.

doodledood/manifest-dev is a set of free, open-source skills for coding agents. It works out what you mean, writes down what done means, and requires evidence that the intended result and current checks hold before it reports completion.

The 55 listings span two plugins: manifest-dev, covering inquiry, finite work, project setup, ticket authoring and execution, design and review, and manifest-dev-tools, covering pull-request collaboration, prompt work, teaching, explaining and handoff. Individual skills install into many agents through npx skills add.

## Installation

Any agent via the skills CLI:

```bash
npx skills add doodledood/manifest-dev
```

Or a single skill:

```bash
npx skills add doodledood/manifest-dev --skill define
```

Claude Code (the primary target) via the plugin marketplace:

```
/plugin marketplace add doodledood/manifest-dev
/plugin install manifest-dev@manifest-dev
```

Codex, Pi, OpenCode, Cursor and Grok Bot install it too; see the repo's Other CLIs table for each host's command.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| define | 250 | Manifest builder: turns shared understanding into a verifiable Manifest with Deliverables, Acceptance Criteria, Global Invariants and an Initial Approach. |
| do | 247 | Manifest executor: pursues a Manifest autonomously, achieving the Outcome and every current Acceptance Criterion with fresh evidence. |
| figure-out | 237 | Works through a question, problem or idea by pressing until shared understanding is reached. |
| design | 234 | Guides visual and interaction design from the person, moment and subject with composable guidance. |
| check-pr | 233 | Read-only PR lifecycle check: CI, review feedback, description sync and mergeability, returning PASS or FAIL per gate. |
| eli5 | 233 | Explains a topic like the reader is five: a dead-simple picture explainer of how something works. |
| escalate | 232 | Terminal escalation for do when unresolved blockers need outside intervention and no useful independent work remains. |
| figure-out-team | 231 | Drives multi-party deliberation in a Slack channel or thread, pressing for evidence and surfacing disagreements. |
| done | 231 | Completion marker for the do workflow: a plain-prose summary of what was built. |
| review-prompt | 230 | Reviews LLM prompts against prompt-engineering principles and reports findings without modifying files. |
| prompt-engineering | 230 | Creates, updates, reviews or discusses an LLM prompt, skill or agent. |
| handoff | 229 | Produces a self-contained context payload so a fresh agent continues without re-deriving the session. |
| next-ticket | 227 | Reads the Ticket store, picks the single best Ticket to work now, claims it and presents why it leads. |
| teach-me | 227 | Teaches a body of work in stages, confirming mastery before advancing. |
| walk-pr | 226 | Walks a PR or large diff one sub-changeset at a time, one review topic at a time. |
| run-ticket | 226 | Runs one exact Ticket through recovery and autonomous work to a ready pull request. |
| review-design | 226 | Reviews digital artifacts' UX, usability and visual design against the experience they are meant to give. |
| review-code | 226 | Reviews a code change for what would hurt the people who run, use or maintain it, graded by consequence. |
| poll-slack | 226 | Narrates new Slack messages in a channel or thread since a cursor as a natural-language story. |

The remaining 36 indexed listings range from 1 to 225 installs.

## Why This Matters for Hermes Agents

The manifest-dev loop closes the gap between what a person asks for and what an agent ships. An agent that jumps straight to code guesses at the undecided choices; manifest-dev instead works out what you mean with figure-out, records what done means with define, and requires fresh evidence with do before it can claim completion.

For builders, that shrinks the review surface to the decisions the agent actually made for you: the pull request says what changed and why, shows the change working, and lists the decisions and the debt left behind. Operators get a shared queue too, with Tickets that carry everything an agent needs to do one piece of work and know it is done.

The suite is entry-point driven rather than monolithic. A team can adopt only figure-out for investigation, add define and do for finite work, or reach for orchestrate when a queue of Tickets needs coordinating. Individual skills install into many agents through npx skills add, so a Hermes agent can pull one workflow without adopting the whole plugin.

## Usage

| You say | What happens |
|---|---|
| "Why do half my background jobs stall?" | figure-out reads the code, finds the question that decides the work, and asks only what the code cannot answer. |
| "Define what done means for this refactor" | define writes a Manifest with the Outcome, Deliverables, Acceptance Criteria and Global Invariants. |
| "Build it while I am away" | do pursues the Manifest autonomously, requiring fresh evidence for the Outcome and every current check. |
| "Is this PR ready to merge?" | check-pr inspects CI, review feedback, description sync and mergeability and returns PASS or FAIL per gate. |
| "Teach me what we just changed" | teach-me walks through the work in stages, confirming mastery before advancing. |
| "What should I work on next?" | next-ticket reads the Ticket store, picks the single best Ticket, claims it and presents why it leads. |
| "Review the code for what would hurt us" | review-code grades the change by consequence across bugs, contracts, design, maintainability and operational readiness. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/doodledood/manifest-dev/main/claude-plugins/manifest-dev/skills/define/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| define | Pass | Pass | Fail |
| do | Pass | Pass | Warn |
| figure-out | Pass | Pass | Warn |
| design | Pass | Pass | Warn |
| check-pr | Pass | Pass | Warn |
| eli5 | Pass | Pass | Pass |
| escalate | Pass | Pass | Warn |
| figure-out-team | Pass | Pass | Warn |
| done | Pass | Pass | Pass |
| review-prompt | Pass | Pass | Fail |
| prompt-engineering | Pass | Pass | Warn |
| handoff | Pass | Pass | Pass |
| next-ticket | Pass | Pass | Warn |
| teach-me | Pass | Pass | Warn |
| walk-pr | Pass | Pass | Warn |
| run-ticket | Pass | Pass | Warn |
| review-design | Pass | Pass | Fail |
| review-code | Pass | Pass | Fail |
| poll-slack | Pass | Pass | Warn |
| review-writing | Pass | Pass | Pass |

The sample covers 20 of 55 indexed listings.

## Limitations

- Snapshot data, verified Dec 14, 2026: 9,419 combined installs across 55 indexed listings; 80 GitHub stars; MIT; last pushed 2026-12-13. Counts drift over time.
- Security verdicts cover only 20 of 55 sampled listings; the other 35 are unverified by this snapshot. Four skills carry a Snyk Fail (define, review-prompt, review-design, review-code) and twelve carry a Socket Warn (do, figure-out, design, check-pr, escalate, figure-out-team, prompt-engineering, next-ticket, teach-me, walk-pr, run-ticket, poll-slack).
- Install counts are thin: the top skill has 250 installs and most tail skills sit in single digits, so individual skills carry little community signal on their own.
- The suite targets Claude Code first; other CLIs install it but several features are described against the Claude Code command surface.
- The README notes it is built for the author's own projects and shared as it is used, so support and pacing follow one maintainer rather than a vendor.

## Related

- [Spec Kit Skills - Specify, Plan, Implement](/hermes/skills/catalog/speckit-agent-skills-setup)
- [OpenSpec Skills - Spec-Driven Development Suite Setup](/hermes/skills/catalog/fission-openspec-skills-setup)
- [Open SDD Skills - Spec-Driven Development Setup](/hermes/skills/catalog/open-skilled-sdd-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with one real question via figure-out; it asks only what the code cannot answer and puts its recommendation first.
- Use /auto to run figure-out, define and do in one go when the assignment is clear enough.
- Install a single skill (for example define) rather than both plugins while you learn the loop.
- Pair check-pr before merging with review-code for consequence-graded review before you ship.
- Run /setup-project once per repository to keep a North Star, decisions and checks that every session reads.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
