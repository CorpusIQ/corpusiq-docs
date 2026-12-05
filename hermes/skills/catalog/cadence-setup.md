---
title: "Cadence - PR Review and Issue Triage Setup"
description: "kirkchen/cadence: 2,561 combined installs across 6 indexed listings - a PR review lifecycle plugin for Claude Code and Codex."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cadence-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "code review", "pr review", "claude code"]
---

# Cadence - Setup Guide

**Source:** [kirkchen/cadence](https://www.skills.sh/kirkchen/cadence) via skills.sh - 2,561 combined installs across 6 indexed listings; first seen 2026-12-05 (morning sweep).

**GitHub:** [kirkchen/cadence](https://github.com/kirkchen/cadence), 0 stars, MIT license, branch main, last pushed 2026-11-24, not archived. 4 SKILL.md files under `skills/<name>/` in a 31-file tree.

**Category:** Code Review Skills - PR review lifecycle skills for Claude Code and Codex.

**Quality Tier:** 🟡 Yellow - 6 sampled skills: 12 Pass, 6 Warn, 0 Fail. Snyk returned Warn on pr-review, pr-babysit, triage-issue, investigate-issue, and maintenance-routine, and Gen Agent Trust Hub returned Warn on self-review.

kirkchen/cadence is a PR review lifecycle plugin for Claude Code and Codex. It covers the path from a finished branch to a merged PR through three stages: self-review before push, pr-review on PR open, and pr-babysit until merge, with maintenance-routine joining the same pipeline one stage earlier as scheduled upkeep that produces the PR the review skills then handle.

The repo ships four SKILL.md files in the current tree (self-review, pr-review, pr-babysit, maintenance-routine). The six indexed listings also include triage-issue and investigate-issue, which have no counterpart in the current tree: the README states both were retired in 2026-11 because issue intake moved to `/beat:explore`. The review skills are built around author-bias isolation: the entity finding an issue is never the entity that wrote the code.

## Installation

```bash
# Claude Code, direct (dev):
claude --plugin-dir /path/to/cadence

# Or point ~/.claude/plugins/marketplace.json at this repo
# (the repo ships .claude-plugin/marketplace.json)

# Codex CLI: point the marketplace at this repo
# (the repo ships .agents/plugins/marketplace.json and plugins/cadence/)
```

Skills become `/cadence:self-review`, `/cadence:pr-review`, `/cadence:pr-babysit`, and `/cadence:maintenance-routine`.

Requirements from the README: `gh` (GitHub) or `glab` (GitLab) installed; `codex` CLI installed (only for self-review); a project with `package.json` or `Makefile` for test-command detection in self-review; a committed `.claude/routines.md` in the target repo (only for maintenance-routine); and a scheduler to fire maintenance-routine, since Cadence provides the pass, not the clock.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| self-review | 484 | Dev-stage self-review on the current branch before pushing: an auto-loop of cross-model codex review plus per-finding fix and re-review until findings converge. |
| pr-review | 484 | Review a PR/MR diff for security, logic, performance, cross-file impact, test coverage, or spec compliance findings via 4 role subagents. |
| pr-babysit | 476 | Babysit a PR/MR until CI is green and every valid reviewer feedback is addressed: triages comments, addresses valid items, reports ready-to-merge. |
| triage-issue | 437 | No SKILL.md in the current tree. The README says it was retired in 2026-11; issue intake moved to `/beat:explore`. |
| investigate-issue | 433 | No SKILL.md in the current tree. The README says it was retired in 2026-11; issue intake moved to `/beat:explore`. |
| maintenance-routine | 247 | Scheduled mechanical maintenance pass over a repo: dead code removal, useless-test pruning, layering fixes, duplicate unification, and logic cleanup. Opens PRs, never merges. |

The table covers all 6 indexed listings.

## Why This Matters for Hermes Agents

Cadence gives an agent a complete PR lifecycle as discrete skills, each with its own bias profile and output target. self-review runs a cross-model codex loop so the model grading the diff is never the model that wrote it, which keeps same-model self-review from collapsing into author bias. pr-review dispatches four role subagents (security-reviewer, staff-engineer, sdet, spec-auditor) against the diff in isolated contexts and posts a sticky summary plus inline comments, so perspective diversity is not lost to a polluted main session. pr-babysit turns the long tail of a PR into a wait-loop: it watches CI, triages reviewer feedback into Valid / Discuss / Out-of-scope, addresses valid items with small commits, and reports ready-to-merge without ever auto-merging. maintenance-routine is the one skill with no human at the start, so its design center is refusal rather than detection: it reads per-repo parameters from `.claude/routines.md` and opens nothing when nothing qualifies. For a Hermes agent operating a repo over time, that means pre-push quality, review-time coverage, merge-time persistence, and scheduled upkeep all come from one plugin with a shared convention.

## Usage

| You say | What happens |
|---|---|
| "Self review this branch before I push" | `/cadence:self-review` runs the codex cross-model review loop with per-finding fix and re-review until converged. |
| "Review this PR" | `/cadence:pr-review` dispatches the 4 role subagents and posts a sticky summary plus inline comments. |
| "Babysit this PR until it merges" | `/cadence:pr-babysit` watches CI, triages feedback, addresses valid items, and reports ready-to-merge. |
| "Run a scheduled maintenance pass" | `/cadence:maintenance-routine <archetype>` runs one archetype and opens a PR (or nothing) without merging. |
| "Triage the backlog" | Not handled here: triage-issue and investigate-issue were retired; the README points issue intake at `/beat:explore`. |

## Verification

```bash
# Confirm a skill landed after a plugin-dir install
ls /path/to/cadence/skills/self-review/SKILL.md

# Fetch a raw SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/kirkchen/cadence/main/skills/self-review/SKILL.md | head -n 5

# Confirm the README the install guidance came from
curl -s https://raw.githubusercontent.com/kirkchen/cadence/main/README.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| self-review | Warn | Pass | Pass |
| pr-review | Pass | Pass | Warn |
| pr-babysit | Pass | Pass | Warn |
| triage-issue | Pass | Pass | Warn |
| investigate-issue | Pass | Pass | Warn |
| maintenance-routine | Pass | Pass | Warn |

Of the 18 sampled cells, 12 are Pass, 6 are Warn, and 0 are Fail; no skill carries a Fail. Snyk returned Warn on five skills, and Gen Agent Trust Hub returned Warn on self-review.

## Limitations

- Snapshot data, verified 2026-12-05: 2,561 combined installs across 6 indexed listings; 0 GitHub stars; MIT license; last pushed 2026-11-24. Counts drift over time.
- triage-issue and investigate-issue appear in the 6 listings but have no SKILL.md in the current tree; the README states both were retired in 2026-11, so their installs reflect listings that no longer map to shipped skills.
- self-review requires the codex CLI and cross-model review, so it cannot run in an environment without codex and OpenAI access.
- maintenance-routine requires a committed `.claude/routines.md` in the target repo and an external scheduler; it refuses to run without the repo config.
- pr-review and pr-babysit lean on `gh` or `glab` for GitHub and GitLab interaction, so one of those CLIs must be installed.
- The repo has 0 GitHub stars, so it is a low-visibility source; verify behavior against the SKILL.md files directly before relying on it.

## Related

- [Review Loop Skill - Continuous Code Review Discipline](/hermes/skills/catalog/review-loop-skill-setup) - continuous code review discipline.
- [CodeRabbit Skills - AI Code Review Setup Guide](/hermes/skills/catalog/coderabbit-skills-setup) - AI code review.
- [Code Review Graph - Local Code Intelligence Setup](/hermes/skills/catalog/code-review-graph-setup) - local code intelligence for reviews.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install for Claude Code with `claude --plugin-dir /path/to/cadence` for a fast dev loop, or point `~/.claude/plugins/marketplace.json` at the repo for a persistent install.
- Use self-review before push, pr-review on PR open, and pr-babysit until merge; each targets a distinct stage with its own bias profile.
- For maintenance-routine, commit `.claude/routines.md` first and wire a scheduler, or the skill refuses to run.
- Remember that pr-babysit and maintenance-routine never auto-merge; a human always stands between every diff and the default branch.
- Skip the retired triage-issue and investigate-issue listings; the README points issue intake at `/beat:explore` instead.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
