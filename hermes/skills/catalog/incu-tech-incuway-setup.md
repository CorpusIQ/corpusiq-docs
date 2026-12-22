---
title: "Incuway - Gated Workflow Skills for Coding Agents"
description: "incu-tech/incuway: 1.1K combined installs across 16 listings; gate-driven workflow skills for feature, bug and security work."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/incu-tech-incuway-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "workflow", "security", "sdlc", "code review"]
---

# Incuway - Setup Guide

**Source:** [incu-tech/incuway](https://www.skills.sh/incu-tech/incuway) via skills.sh - 1.1K combined installs across 16 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-12-14, 16 skill directories under `skills/` plus a WayFamily manifest (`way.yaml`, `ways/`) and a behavior eval suite (126 files).
**Category:** Software development workflow / feature, bug and security flows
**Quality Tier:** 🟠 Orange. 16 of 16 sampled skills, 3 scanners each: 45 Pass, 2 Warn, 1 Fail.

Incuway is a set of structured workflow skills for AI coding agents, created by Incu. Each skill implements a gated flow for a slice of software delivery: new features, bug fixing, security remediation and spec extraction. The core design rule is that no flow advances past a phase without the user's explicit approval, and no skill commits, pushes or opens a PR except incu-way-prepare-pr, which only runs on request.

The suite covers the full lifecycle: incu-way-init onboards a repo, incu-way-po turns raw needs into tickets, incu-way-development runs features from PRD to PR, incu-way-bugs runs the bug lifecycle, and incu-way-security-validation reviews code against OWASP and CWE standards. Supporting skills handle threat modeling, DB review, silent-failure hunting, PR tests, code simplification and Snyk SAST and SCA remediation.

Beyond the skills, the repo ships as an installable WayFamily with four member ways (incu/dev, incu/bugs, incu/security, incu/specs-from-code), plus a behavior eval suite that checks isolation choice, no-auto-commit and versioning rules.

## Installation

```bash
npx skills add https://github.com/incu-tech/incuway.git
```

For non-interactive environments, accept the prompts:

```bash
npx skills add https://github.com/incu-tech/incuway.git --yes
```

Install a single skill:

```bash
npx skills add https://github.com/incu-tech/incuway.git --skill incu-way-development
```

The repo is also installable as a WayFamily via the ways CLI:

```bash
npm install -g @incu/ways
ways add github:incu-tech/incuway
ways add github:incu-tech/incuway --members dev,bugs
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| incu-way-threat-model | 108 | Build a small STRIDE threat model for the current work, with assets, entry points and mitigations. |
| incu-way-arch-assessment | 106 | Assess a codebase, module or branch against quality attributes with rated findings and recommendations. |
| incu-way-docs | 105 | Produce or refresh architecture and functional docs for an existing brownfield codebase. |
| incu-way-development | 105 | Run a new feature from discovery and PRD through gated planning, implementation and validation. |
| incu-way-bugs | 105 | Run a bug through documentation, analysis, reproduction test, fix and PR. |
| incu-way-security-validation | 104 | Review code against OWASP Top 10, ASVS and CWE Top 25 control-by-control with evidence. |
| incu-way-po | 104 | Turn a raw need into development-ready tickets, validating feasibility against the codebase. |
| incu-way-init | 104 | Onboard a repo into incu-way: detect greenfield vs brownfield, scaffold CLAUDE.md and docs. |
| snyk-remediation | 104 | Run Snyk SAST and SCA scans, triage findings and produce an approved remediation plan. |
| incu-way-prepare-pr | 103 | The only skill that commits, pushes or opens a PR, and only when explicitly invoked. |
| specs-from-code | 18 | Extract functional specs of existing code, any stack, with evidenced inventory and capability map. |
| incu-way-simplify | 14 | Simplify branch changes without changing behavior, proving equivalence with the tests. |
| incu-way-silent-failures | 14 | Hunt swallowed errors, empty catch blocks and lost propagation in a branch diff. |
| incu-way-pr-tests | 14 | Check that branch tests actually cover the changed behavior before opening a PR. |
| incu-way-pr-radar | 14 | Read-only radar of open PRs and loose branches across a workspace of repos. |
| incu-way-db-review | 14 | Review queries, schema and migrations for indexes, types, constraints and unsafe changes. |

No indexed listings fall below the threshold; all 16 appear above.

## Why This Matters for Hermes Agents

Most coding agents will happily rewrite files and suggest a commit in the same breath. Incuway inverts that default: every flow is gate-driven, work starts by asking whether to branch or use a worktree, and only one skill can touch git history. That discipline is directly portable to any agent that reads SKILL.md instructions.

The flows are also explicitly project-agnostic. Stack-specific conventions live in each project's own CLAUDE.md, which incu-way-init scaffolds, so the same skills drive Kotlin, TypeScript or Python work without retraining.

For builders, the strongest signal is the eval suite. The repo ships tests that verify isolation choice, no-auto-commit and versioning behavior, which means the guarantees are enforced, not just documented.

## Usage

| You say | What happens |
|---|---|
| "Onboard this repo into incuway" | Runs incu-way-init to detect greenfield vs brownfield and scaffold CLAUDE.md, docs and .ways. |
| "Turn this feature idea into tickets" | Uses incu-way-po to validate feasibility and split scope before any development. |
| "Run the feature flow for this PRD" | Uses incu-way-development through PRD, plan, implementation and validation gates. |
| "There is a bug in checkout, fix it" | Uses incu-way-bugs for documentation, analysis, reproduction and fix. |
| "Review this change against OWASP" | Uses incu-way-security-validation for a control-by-control compliance report. |
| "Commit and open the PR" | Uses incu-way-prepare-pr, the only skill allowed to run git commit and gh pr create. |

## Verification

Confirm a sample SKILL.md exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/incu-tech/incuway/main/skills/incu-way-threat-model/SKILL.md | head -12
```

The repo's own evals check the flows' behavior; run the lightweight ones locally:

```bash
bash evals/versioning.sh
bash evals/isolation-choice.sh
bash evals/no-auto-commit.sh
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| incu-way-threat-model | Pass | Pass | Pass |
| incu-way-arch-assessment | Pass | Pass | Pass |
| incu-way-docs | Pass | Pass | Pass |
| incu-way-development | Pass | Pass | Warn |
| incu-way-bugs | Pass | Pass | Pass |
| incu-way-security-validation | Pass | Pass | Fail |
| incu-way-po | Pass | Pass | Pass |
| incu-way-init | Pass | Pass | Pass |
| snyk-remediation | Pass | Pass | Pass |
| incu-way-prepare-pr | Pass | Pass | Pass |
| specs-from-code | Pass | Pass | Pass |
| incu-way-simplify | Pass | Pass | Pass |
| incu-way-silent-failures | Pass | Pass | Pass |
| incu-way-pr-tests | Pass | Pass | Pass |
| incu-way-pr-radar | Pass | Pass | Warn |
| incu-way-db-review | Pass | Pass | Pass |

All 16 indexed listings were sampled. Fourteen pass all three scanners; incu-way-development and incu-way-pr-radar carry a Snyk Warn, and incu-way-security-validation carries a Snyk Fail. Review that last skill's standards rules before trusting its reports.

## Limitations

- Snapshot data, verified 2026-12-22: 1,136 combined installs across 16 indexed listings; 1 GitHub star; MIT license; last pushed 2026-12-14. Counts drift over time.
- The flows are opinionated and gate-heavy; they add process overhead that is overkill for small direct edits.
- incu-way-security-validation carries a Snyk Fail, and incu-way-development plus incu-way-pr-radar carry a Snyk Warn.
- Git persistence is intentionally locked to incu-way-prepare-pr; other flows only suggest it, so automation that expects auto-commit will stall.
- The behavior eval suite ships no runner of its own; a subagent or harness must execute the tasks and report against the rubric.

## Related

- [Bitwarden AI Plugins - Security Review Suite Setup](/hermes/skills/catalog/bitwarden-ai-plugins-setup)
- [Bug Hunter - Adversarial Code-Audit Setup](/hermes/skills/catalog/codexstar69-bug-hunter-setup)
- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)
- [Power BI Agentic Development - Skills and Agents Suite](/hermes/skills/catalog/power-bi-agentic-dev-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run incu-way-init first in any new repo; the other flows depend on the CLAUDE.md and docs it scaffolds.
- Keep `.ways/state.json` tracked so work items resume by branch; ignore only `.ways/cache/` if you use the ways CLI.
- Treat `.claude/` and `.agents/` as generated output and gitignore them, exactly as the repo recommends.
- Pair incu-way-pr-tests with incu-way-silent-failures before incu-way-prepare-pr for a stronger pre-PR pass.
- For legacy or undocumented systems, reach for specs-from-code before planning a migration or rewrite.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
