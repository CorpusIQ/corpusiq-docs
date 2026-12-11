---
title: "PinguApps Skills - PR and Linear Delivery Loop Setup"
description: "pinguapps/skills: 2.0K combined installs; a PR and Linear task delivery loop that implements, reviews, and merges work through isolated branches."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pinguapps-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "pull requests", "linear", "code review"]
---

# PinguApps Skills - Setup Guide

**Source:** [pinguapps/skills](https://www.skills.sh/pinguapps/skills) via skills.sh - 2.0K combined installs across 13 indexed listings; surfaced in the December 11, 2026 morning sweep

**GitHub:** [pinguapps/skills](https://github.com/pinguapps/skills), 0 stars, MIT, branch main, last pushed 2026-12-01, not archived. Skills live under skills/<name>/SKILL.md, with a .agents/skills/writing-for-agents bundle and per-skill references, scripts, and tests.

**Category:** PR and Linear task delivery loop for coding agents, with a shared multi-model review policy, plus manual test instructions and ticket tooling.

**Quality Tier:** 🟠 Community. 8 of 13 listings sampled: complete-work carries a Socket Warn and a Snyk Fail, the only Fail in the set; the rest are Pass or Warn; MIT licensed, 0 stars, last pushed 2026-12-01.

This is an opinionated skill set for closing the loop from a task to a merged pull request. The delivery skills, complete-work, implement-task-linear, and finish-pr, move supplied work through an isolated branch, incremental commits, a pre-PR review gate, CI, and review feedback, then merge when green unless a human hold applies. The review gate is the interesting part: every accepted reviewer is an OpenCode Go model chosen by a deterministic policy, with per-category escalation sequences and per-round token and cost accounting written into the PR body.

Linear is the other half. to-linear breaks a plan or spec into ordered milestones and tracer-bullet tickets, loop-work drives a whole backlog through isolated T3 workers, and plan-cycle selects the next cycle's work within capacity. Standalone review-work applies the same review process to completed work that did not start with a delivery skill, so the quality bar holds across ad hoc work too.

## Installation

The README documents the skills but ships no installer command of its own, so install the collection through the generic skills.sh CLI:

```bash
npx skills add pinguapps/skills
```

The review policy lives in skills/review-work/references/review-policy.json and is the executable source of truth for which reviewers run on which change.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| finish-pr | 605 | Completing the current PR through conflicts, CI, and incoming review feedback, then merging when green unless a human hold applies. |
| implement-task-linear | 347 | Delivering one or more supplied Linear issues together in a single PR through review and CI. |
| to-linear | 340 | Breaking a plan or spec into approved Linear milestones and tracer-bullet tickets in a confirmed project. |
| test-changes | 336 | Explaining how to manually inspect and test the work just completed, with copyable PowerShell commands. |
| complete-work | 318 | Taking supplied work through committed implementation, pre-PR review, and protected PR completion, merging unless review was requested. |

The remaining 8 skills (loop-work, create-pr, plan-cycle, review-work, to-spec-local, linear-ticket, walk-me-through, handle-renovate-prs) each hold between 2 and 16 installs and are not tabled here.

## Why This Matters for Hermes Agents

The loop this collection enforces, branch, implement, review with two independent models, prove it, open the PR, finish CI and feedback, merge, is the discipline most autonomous coding agents are missing. Instead of trusting one pass, the review policy deterministically assigns two reviewers per change category and escales only on unresolved concerns, with the cost and token totals recorded in the PR body. That gives a builder something rare: an auditable, reproducible quality bar rather than a model's self-assessment. The Linear skills extend the same loop across a backlog, so a team can hand the agent a queue of tickets and get verified merges back. For a Hermes builder wiring delivery automation, the review-work policy is the piece to study even if the Linear integration is not needed, since it cleanly separates observed proof from future manual tests.

## Usage

| You say | What happens |
|---|---|
| Finish this PR | finish-pr resolves conflicts, fixes CI, acts on review feedback, and merges when green. |
| Implement these Linear issues | implement-task-linear delivers the issues together in one PR through review and CI. |
| Turn this plan into Linear tickets | to-linear drafts ordered milestones and tickets, then asks for approval before publishing. |
| Do this task end to end | complete-work branches, implements with incremental commits, reviews, and opens a PR. |
| Review what I just did | review-work runs the shared review process on completed ad hoc work without pushing. |
| Explain how to test this change | test-changes maps every changed surface to actions, expected results, and failure signs. |
| Work through the whole backlog | loop-work drives independent tickets through isolated workers and reassesses after merges. |

## Verification

```bash
npx skills add pinguapps/skills
curl -sL https://raw.githubusercontent.com/pinguapps/skills/main/skills/finish-pr/SKILL.md | head -12
```

The raw SKILL.md path returns 200 (probed 2026-12-11). After install, confirm the skills appear in your agent's skills directory; the review policy file is the place to check which reviewer pair a change will get.

## Security

skills.sh verdicts for the 8 sampled skills (verified December 11, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| finish-pr | Pass | Pass | Warn |
| implement-task-linear | Pass | Pass | Warn |
| to-linear | Pass | Pass | Warn |
| test-changes | Pass | Pass | Pass |
| complete-work | Pass | Warn | Fail |
| loop-work | Pass | Pass | Warn |
| create-pr | Pass | Pass | Warn |
| plan-cycle | Pass | Pass | Warn |

All 8 sampled listings carry real verdicts (8 of 13 sampled). The single Fail is complete-work on Snyk, with a Socket Warn on the same skill; the other six are Pass or Warn.

## Limitations

- Snapshot data, verified December 11, 2026: 2,004 combined installs across 13 indexed listings; 0 GitHub stars; MIT; last pushed 2026-12-01. Counts drift over time.
- Only 8 of 13 listings were sampled for security verdicts; the other 5 are unverified.
- The README documents no skill installer, so the generic npx skills add pinguapps/skills command is used here.
- complete-work carries a Snyk Fail and a Socket Warn; review its Snyk report before granting the skill write and merge access.
- test-changes assumes PowerShell for its copyable commands, so other shells need the commands translated.
- The review policy pins specific OpenCode Go models and plan economics that drift as the author's subscription and catalogue change.

## Related

- [Blueprint - Senior Engineering Habits Setup](/hermes/skills/catalog/blueprint-setup/)
- [Cadence - PR Review and Issue Triage Setup](/hermes/skills/catalog/cadence-setup/)
- [dancorreia-swe Skills - Autonomous PR Workflow Setup](/hermes/skills/catalog/dancorreia-swe-skills-setup/)
- [Agent Skills Workflow - Scoped Change Delivery Setup](/hermes/skills/catalog/b-mendoza-agent-skills-setup/)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run review-work standalone to review completed work even when the conversation did not start with a delivery skill.
- Read skills/review-work/references/review-policy.json before relying on the review gate; it is the source of truth for reviewer assignment.
- Skip complete-work until you have read its Snyk report, since it is the one skill with a Fail verdict.
- Note that test-changes gives PowerShell commands; on macOS or Linux, translate the setup and server commands.
- Use finish-pr as the entry point for any PR already in flight; it handles conflicts, CI, and review feedback to merge.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
