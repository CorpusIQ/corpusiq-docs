---
title: "Niekcandaele Skills - Development Flow Suite Setup"
description: "niekcandaele/skills: 3.6K combined installs across 48 listings; a development-flow suite spanning design, review, research, planning and release."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/niekcandaele-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "code review", "root cause analysis", "research", "planning"]
---

# Niekcandaele Skills - Setup Guide

**Source:** [niekcandaele/skills](https://www.skills.sh/niekcandaele/skills) via skills.sh - 3.6K combined installs across 48 indexed listings; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 6 stars, MIT license, `main` branch, last pushed 2026-12-20, one skill per `<group>/<skill>/SKILL.md` folder (design, investigate, plan, quality, session, ship, write), 98 files.
**Category:** Development workflow and code quality (planning, review, research, root cause analysis, release)
**Quality Tier:** 🟠 Orange. 20 of 48 sampled skills, 3 scanners each: 42 Pass, 13 Warn, 5 Fail.

niekcandaele/skills is one developer's coding workflow written down as agent skills. The 48 indexed listings span seven groups: design, investigate, plan, quality, session, ship and write. Together they cover the loop from research and planning through review, verification, shipping and release notes.

The suite is runtime-agnostic in prose: skills that need a real capability such as spawning sub-agents or running background commands say so and name a concrete binding as an example. Frontmatter keys like `allowed-tools` and `context` are each harness's own interface, so harnesses ignore keys they do not recognize, and the tool names inside them stay harness-specific.

## Installation

Install every skill, or list what is available first:

```bash
npx skills add niekcandaele/skills --list
npx skills add niekcandaele/skills
```

Take one skill, take the lot, or copy the files straight into your own repo and edit them. The repository also ships a Justfile: `just validate` checks layout, frontmatter, groupings and declared dependencies (needs `python3` with `pyyaml` plus `jq`), and `just structure` prints the tree.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| catchup | 91 | Summarize all changes in the current branch compared to the base branch. |
| research | 90 | Multi-source research with dated citations; "deep research" fans out parallel sub-agents and renders a rich HTML page. |
| grill-me | 90 | Stress-test a plan against the project's domain language and documented decisions, updating CONTEXT.md and ADRs inline. |
| comment-review | 90 | Comment-hygiene review of a scoped diff that flags stale comments and redundancy into the verify pipeline format. |
| static-analysis | 89 | Run pre-discovered linter and type-checker commands on scoped files and report findings. |
| wayfinder | 88 | Plan work larger than one session as a shared map of decision tickets, resolved one at a time. |
| visual-verify | 88 | Screenshot rendered output and inspect it for the layout defects a human catches instantly. |
| verify | 88 | Triage files to relevant skills, run analysis and parallel review, exercise the app, and emit one unified report. |
| technical-writer | 88 | Edit technical documentation following Google and Grafana style guides. |
| root-cause-analysis | 88 | Investigate a failure in main context, then invoke a coach skill for adversarial review. |
| rich-page | 88 | Build one self-contained HTML page that walks a reader through findings, conclusion first. |
| check-ci | 88 | Monitor CI/CD pipeline status after pushes and investigate failures. |
| to-tickets | 88 | Break a plan or spec into tracer-bullet tickets with blocking edges, published to the tracker. |
| improve-codebase-architecture | 88 | Find deepening opportunities and refactoring ideas informed by CONTEXT.md and ADRs. |
| codebase-design | 88 | Shared vocabulary for designing deep modules, finding seams and deciding where a boundary goes. |

The remaining 33 indexed listings range from 3 to 87 installs.

## Why This Matters for Hermes Agents

Review and verification are where agent output silently drifts: code that runs, but misses the domain model, or a fix that never checked CI. This suite packages the discipline as small, task-scoped skills a Hermes agent picks per job, from comment hygiene to a full triage-first verification pipeline that routes files to the right reviewers and produces one unified report.

The suite is cheap to adopt because each skill is plain markdown in a folder, installable one at a time or as a set. The research and root-cause skills carry their own adversarial review step, so a conclusion is stress-tested by a second pass before anyone acts on it. That pattern matters for builders who hand an agent a bug report and need the answer, not just the first plausible cause.

## Usage

| You say | What happens |
|---|---|
| "Review my PR before I merge" | Loads review-pr, which fetches PR details, checks CI and runs verification skills on the changes. |
| "What changed since my last release" | Loads catchup or release-notes to summarize branch changes or draft user-facing release notes. |
| "Dig into why this build is red" | Loads root-cause-analysis, then invokes root-cause-coach to review the report with fresh eyes. |
| "Plan a feature that spans sessions" | Loads wayfinder to map the work into decision tickets and resolve them one at a time. |
| "Run the full verification pipeline on this change" | Loads verify to triage, analyze, review and exercise the app, then emit one report. |
| "Turn this research into something visual" | Loads research in deep mode, then rich-page to render findings as a self-contained HTML page. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/niekcandaele/skills/main/skills/quality/verify/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/niekcandaele/skills/main/skills/design/codebase-design/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| catchup | Fail | Pass | Warn |
| research | Pass | Pass | Warn |
| grill-me | Pass | Pass | Pass |
| comment-review | Pass | Pass | Warn |
| static-analysis | Pass | Pass | Pass |
| wayfinder | Pass | Pass | Warn |
| visual-verify | Pass | Pass | Warn |
| verify | Pass | Pass | Fail |
| technical-writer | Pass | Pass | Pass |
| root-cause-analysis | Pass | Pass | Fail |
| rich-page | Pass | Pass | Fail |
| check-ci | Pass | Pass | Warn |
| to-tickets | Pass | Pass | Warn |
| improve-codebase-architecture | Pass | Pass | Warn |
| codebase-design | Pass | Pass | Pass |
| ux-reviewer | Pass | Pass | Warn |
| tester | Pass | Pass | Warn |
| root-cause-coach | Pass | Pass | Fail |
| review-pr | Pass | Warn | Warn |
| release-notes | Pass | Pass | Warn |

The sample covers 20 of 48 indexed listings, with 42 Pass, 13 Warn and 5 Fail across the three scanners. The five Fail cells land in catchup (Gen Agent Trust Hub) and verify, root-cause-analysis, rich-page and root-cause-coach (Snyk). The other 28 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-29: 3,649 combined installs across 48 indexed listings; 6 GitHub stars; MIT; last pushed 2026-12-20. Counts drift over time.
- Only 20 of the 48 indexed listings carry a sampled security verdict above; the rest are unreviewed here.
- Frontmatter keys such as `allowed-tools` and `context` are harness-specific, so the files are not runtime-agnostic all the way down.
- Some skills ask more of the harness than others: `verify` and `epic-runner` are faster where sub-agents run in parallel, and `second-model-reviewer` needs a second model CLI installed and logged in (Antigravity or Codex).
- The install dump lists 48 listings grouped under seven directories, so the listing count and the folder count differ by grouping.

## Related

- [Grill Me Skill - Plan Interview and Stress-Test](/hermes/skills/catalog/robmitt-grill-me-skill-setup)
- [Hyfdev Skills - Adversarial Review and Dev Workflows Setup](/hermes/skills/catalog/hyfdev-skills-setup)
- [Tech Lead Skills - Idea to Reviewed Code Setup](/hermes/skills/catalog/snowfluke-tech-lead-skills-setup)
- [Cadence - PR Review and Issue Triage Setup](/hermes/skills/catalog/cadence-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; a short skill list loads faster and routes more reliably.
- Ask for the result, not the skill name; the agent picks the right skill from its description.
- Run `just validate` locally before contributing; it runs in CI on every pull request.
- Pair `verify` with `visual-verify` so a rendered result is checked by both text and screenshot before it ships.
- Keep `second-model-reviewer` logged into one CLI per machine; it picks and remembers the choice.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
