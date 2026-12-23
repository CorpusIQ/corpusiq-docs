---
title: "Hyfdev Skills - Adversarial Review and Dev Workflows Setup"
description: "hyfdev/skills: 0.9K combined installs across 9 listings; reusable skills for Claude Code and Codex, led by an adversarial-review gate."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/hyfdev-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "code review", "adversarial review"]
---

# Hyfdev Skills - Setup Guide

**Source:** [hyfdev/skills](https://www.skills.sh/hyfdev/skills) via skills.sh - 0.9K combined installs across 9 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 1 star, MIT, `main` branch, last pushed 2026-12-10, one skill in the tree (`skills/hyfdev-adversarial-review/SKILL.md`), 6 files.
**Category:** Code review / adversarial review
**Quality Tier:** 🟠 Orange. 9 of 9 sampled skills, 3 scanners each: 19 Pass, 6 Warn, 2 Fail.

hyfdev/skills is a small collection of reusable skills for Claude Code and Codex, led by hyfdev-adversarial-review: an adversarial pass over a finished deliverable before it reaches the user. The skill spawns fresh reviewer subagents briefed to disprove the work from three directions (open, over-engineering, residue), verifies and fixes what holds, then reports.

The skills.sh index lists nine listings, but the current repository tree carries a single skill directory, skills/hyfdev-adversarial-review, with its agents/openai.yaml. The README documents only that skill, so the other eight indexed listings have no counterpart in the current tree and are not documented in the repo.

## Installation

Install the flagship skill globally for Claude Code and Codex:

```bash
npx skills@latest add hyfdev/skills --skill hyfdev-adversarial-review -g -a claude-code -a universal -y
```

The README documents only hyfdev-adversarial-review; the other eight indexed listings have no counterpart in the current repository tree. Invoke the skill as `/hyfdev-adversarial-review strong` in Claude Code or `$hyfdev-adversarial-review strong` in Codex.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| hyfdev-adversarial-review | 837 | Adversarial review of a finished deliverable: reviewer subagents try to disprove it from three directions, then the agent verifies and fixes what holds. |
| optimize-skill | 25 | No counterpart in the current skills/ tree; the README documents only hyfdev-adversarial-review. |
| code | 14 | No counterpart in the current skills/ tree. |
| create-skill | 12 | No counterpart in the current skills/ tree. |
| hyfdev-rolldown-pr-review | 11 | No counterpart in the current skills/ tree. |
| dev-announce | 11 | No counterpart in the current skills/ tree. |
| resolve-pr-comments | 9 | No counterpart in the current skills/ tree. |
| hyfdev-rolldown-trust-review | 3 | No counterpart in the current skills/ tree. |
| adversarial-workflow | 3 | No counterpart in the current skills/ tree. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

The one documented skill encodes a useful discipline for any agent that reports to a user: before declaring done, run a fresh pass that tries to disprove the work rather than confirm it. Reviewer subagents briefed from independent angles catch what a single self-review misses, and the verify-and-fix step turns the critique into action instead of a comment.

For builders, this is a portable gate to bolt onto an existing workflow: wrap a finished PR, investigation or batch edit in an adversarial pass before it ships. The strong and max levels give a dial for how much scrutiny a task warrants.

## Usage

| You say | What happens |
|---|---|
| "Adversarially review this PR before I send it" | Spawns reviewer subagents briefed to disprove it from open, over-engineering and residue angles. |
| "Check this investigation report holds up" | Verifies what holds, fixes what does not, then reports the outcome. |
| "Run the review at max strength" | Escalates to level max, a deeper pass over the deliverable. |
| "Review this batch of record edits" | Treats the batch as the deliverable and disproves it before it reaches the user. |
| "Run it at strong level" | Runs level strong as the default depth. |

## Verification

Confirm the single in-tree skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/hyfdev/skills/main/skills/hyfdev-adversarial-review/SKILL.md | head -12
```

The other eight indexed listings have no SKILL.md in the current tree, so there is nothing further to verify locally.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| hyfdev-adversarial-review | Pass | Pass | Warn |
| optimize-skill | Pass | Pass | Pass |
| code | Fail | Pass | Pass |
| create-skill | Pass | Pass | Pass |
| hyfdev-rolldown-pr-review | Pass | Pass | Warn |
| dev-announce | Pass | Pass | Warn |
| resolve-pr-comments | Pass | Warn | Warn |
| hyfdev-rolldown-trust-review | Pass | Pass | Warn |
| adversarial-workflow | Pass | Pass | Fail |

The sample covers all 9 indexed listings. code carries a Fail on Gen Agent Trust Hub, adversarial-workflow carries a Snyk Fail, and four listings carry Warns. Only hyfdev-adversarial-review exists in the current tree, so the other eight listings cannot be inspected for what triggered their verdicts.

## Limitations

- Snapshot data, verified 2026-12-23: 925 combined installs across 9 indexed listings; 1 GitHub star; MIT; last pushed 2026-12-10. Counts drift over time.
- The install index outruns the tree: eight of nine indexed listings have no matching skill directory in the current repository.
- The README documents a single skill, so there is no in-repo guidance for the other eight listings.
- The skill is a prompt-and-subagent workflow with no installable dependencies, but it is young (one star, one directory) and may change.
- hyfdev-adversarial-review is scoped to finished deliverables; it is not for answers to questions, lookups, or steps inside a task.

## Related

- [Anti-Slop - AI Copywriting Quality Skill](/hermes/skills/catalog/anti-slop-setup)
- [Bug Hunter - Adversarial Code-Audit Setup](/hermes/skills/catalog/codexstar69-bug-hunter-setup)
- [Kanon Repo - PR & Code Review Skills Setup](/hermes/skills/catalog/kanon-repo-setup)
- [n8n Skills - Workflow Automation for Business](/hermes/skills/catalog/n8n-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use hyfdev-adversarial-review on finished deliverables only, not on mid-task questions or lookups.
- Pick the strength level to match the risk: strong for routine work, max for anything high-stakes.
- Treat the three review directions (open, over-engineering, residue) as a checklist even when running the skill by hand.
- Because the other eight listings lack tree counterparts, verify any of them exist upstream before depending on them.
- Fold the review into your own definition of done so a deliverable is disproved before it is reported.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
