---
title: "Hash OpenSpec Schema - tempa-spec Workflow Setup"
description: "hash-id/openspec-schema: 1.6K combined installs across 20 listings; a custom OpenSpec schema with human-gated review and TDD discipline for agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/hash-id-openspec-schema-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "openspec", "code review", "tdd", "specification"]
---

# Hash OpenSpec Schema - Setup Guide

**Source:** [hash-id/openspec-schema](https://www.skills.sh/hash-id/openspec-schema) via skills.sh - 1.6K combined installs across 20 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 2 stars, MIT license, `master` branch, last pushed 2026-11-30, local `hrt-*` skills at `skills/<name>/SKILL.md` plus vendored skills under `skills/vendor/` (105 files).
**Category:** OpenSpec schema and software review workflow (tempa-spec)
**Quality Tier:** 🟡 Yellow. 20 of 20 sampled skills, 3 scanners each: 59 Pass, 1 Warn, 0 Fail.

This repo ships tempa-spec, a custom OpenSpec schema for teams who do not take an agent's word that a phase is done. The default OpenSpec pipeline (proposal, specs, design, tasks, apply) trusts the agent's self-report; tempa-spec adds a capped interview before anything is proposed, a human-gated consistency pass before implementation, and strict TDD-plus-review before a task counts as done.

The 20 indexed listings are the workflow's skills: local `hrt-*` skills (adversarial authoring, consistency review, artifact lint, merge-request brief, security pass) plus four vendored external skills (grilling, tdd, research, diagnosing-bugs). The name comes from the Indonesian word for forging: heating, hammering and folding a blade until the pattern proves the work was done right.

## Installation

The README's primary install is a local installer that drops tempa-spec into the current repo and provisions its skills:

```bash
curl -fsSL https://raw.githubusercontent.com/hash-id/openspec-schema/master/scripts/install-schema.sh | bash
```

Windows (PowerShell):

```powershell
irm https://raw.githubusercontent.com/hash-id/openspec-schema/master/scripts/install-schema.ps1 | iex
```

The installer defaults to the latest git tag; pass a tag or ref (for example 2026.7.6) to pin a specific version. It provisions both the local `hrt-*` skills and the vendored external ones into `skills/`. The skills.sh listing command is `npx skills add hash-id/openspec-schema`. tempa-spec requires the opengrep scanner installed separately; the review does not finish without it, and there is no skip or waiver.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| hrt-align-consistency-review | 161 | Cross-artifact consistency review: checks proposal, specs, design and tasks agree before any code is written. |
| hrt-adversarial-authoring | 161 | Author-then-adversarial-review pass: a subagent drafts, lint clears structure, two reviewers critique in fresh contexts. |
| hrt-apply-code-review | 160 | Code-vs-artifacts review once tasks complete: up to 3 fresh-context passes gated on passing tests and lints. |
| plain-language-writing | 113 | Two writing rule sets for readers who may not read English fluently: COMMS for chat text, ARTIFACT for specs. |
| hrt-artifact-lint | 89 | Deterministic structural lint over tempa-spec artifacts: hashtags, checkbox format, delta headers, seam and threat-chain coverage. |
| tdd | 88 | Test-driven development for features and fixes, red-green-refactor and integration tests (vendored). |
| research | 88 | Investigate a question against high-trust primary sources and capture findings as a Markdown file (vendored). |
| grilling | 88 | Stress-test a plan, decision or idea with relentless questions (vendored). |
| diagnosing-bugs | 88 | Diagnosis loop for hard bugs and performance regressions (vendored). |
| hrt-dark-mode-decision-gate | 78 | Indexed listing with no counterpart in the current repo tree; not described in the repository. |
| hrt-dark-mode-routing | 77 | Indexed listing with no counterpart in the current repo tree; not described in the repository. |
| hrt-dark-mode-opt-in | 77 | Indexed listing with no counterpart in the current repo tree; not described in the repository. |
| hrt-mr-brief | 58 | Writes the mr-brief.md brief (Summary, Evidence, Merge Danger) from a change's own artifacts and test runs. |
| threat-mitigation-mapping | 51 | Indexed listing with no counterpart in the current repo tree; hrt-artifact-lint's threat-chain check references this mapping. |
| hrt-security-pass | 50 | Trust-boundary gate that points to the OWASP and MITRE reference lists when a change touches a trust boundary. |
| security-requirement-extraction | 48 | Indexed listing with no counterpart in the current repo tree; not described in the repository. |

The remaining 4 indexed listings range from 41 to 47 installs.

## Why This Matters for Hermes Agents

The core lesson of tempa-spec is that an agent's self-report is not a completion signal. Every phase in the default OpenSpec pipeline produces an artifact and checks a box; tempa-spec inserts three places where the agent must show its work: a capped interview before a proposal, a human walkthrough before implementation, and TDD-plus-review before a task closes. For builders wiring review into their own agents, that three-gate shape is directly portable.

The review design is adversarial on purpose. hrt-adversarial-authoring drafts with one subagent and reviews with two more in fresh, isolated contexts, so the author and the critic never share memory. hrt-apply-code-review re-reads the spec against the code up to three times, each in a fresh subagent session. The floor guard then flags suppressed lints, deleted tests and stubs, closing the usual ways an agent games a green check.

The vendored skills matter too. grilling, tdd, research and diagnosing-bugs come from mattpocock/skills and are pinned by a vendor-lock.json, which is the honest way to depend on another publisher's skills without forking them silently.

## Usage

| You say | What happens |
|---|---|
| "Create a new change proposal" | The proposal phase runs the capped interview, then the lint and your read-and-confirm. |
| "Run the align pass before I code" | hrt-align-consistency-review checks the artifacts agree and answers HIGH decisions one by one. |
| "Review my implementation against the spec" | hrt-apply-code-review runs up to 3 fresh-context passes gated on tests and lints. |
| "Grill me on this architecture decision" | grilling stress-tests the plan with relentless questions. |
| "Diagnose this flaky test failure" | diagnosing-bugs walks a diagnosis loop for hard bugs and regressions. |
| "Write the merge-request brief" | hrt-mr-brief emits a Summary, Evidence and Merge Danger brief from the change's artifacts. |

## Verification

Confirm two core skills exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/hash-id/openspec-schema/master/skills/hrt-artifact-lint/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/hash-id/openspec-schema/master/skills/hrt-security-pass/SKILL.md | head -12
```

The vendored skills live under `skills/vendor/` with their own LICENSE, VENDOR.md and agent config, and `scripts/vendor-skills.cjs` refreshes them from upstream.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| hrt-align-consistency-review | Pass | Pass | Pass |
| hrt-adversarial-authoring | Pass | Pass | Pass |
| hrt-apply-code-review | Pass | Pass | Pass |
| plain-language-writing | Pass | Pass | Pass |
| hrt-artifact-lint | Pass | Pass | Pass |
| tdd | Pass | Pass | Pass |
| research | Pass | Pass | Warn |
| grilling | Pass | Pass | Pass |
| diagnosing-bugs | Pass | Pass | Pass |
| hrt-dark-mode-decision-gate | Pass | Pass | Pass |
| hrt-dark-mode-routing | Pass | Pass | Pass |
| hrt-dark-mode-opt-in | Pass | Pass | Pass |
| hrt-mr-brief | Pass | Pass | Pass |
| threat-mitigation-mapping | Pass | Pass | Pass |
| hrt-security-pass | Pass | Pass | Pass |
| security-requirement-extraction | Pass | Pass | Pass |
| stride-analysis-patterns | Pass | Pass | Pass |
| humanizer | Pass | Pass | Pass |
| hrt-change-size-gate | Pass | Pass | Pass |
| hrt-backlog-reconcile | Pass | Pass | Pass |

The sample covers 20 of 20 indexed listings. Every skill passes the Gen Agent Trust Hub and Socket, and all but one pass Snyk; the single Warn is research. These are instruction files with little executable code beyond the two bundled scripts, so the attack surface is small.

## Limitations

- Snapshot data, verified 2026-12-21: 1,645 combined installs across 20 indexed listings; 2 GitHub stars; MIT license; last pushed 2026-11-30. Counts drift over time.
- Nine of the 20 indexed listings have no counterpart in the current repo tree: the three hrt-dark-mode skills, threat-mitigation-mapping, security-requirement-extraction, and the four lower-install skills (stride-analysis-patterns, humanizer, hrt-change-size-gate, hrt-backlog-reconcile).
- The repo's default branch is `master`, not `main`; keep that in every raw URL when reviewing skills.
- tempa-spec requires opengrep and does not install it; without it, reviews stay release blockers.

## Related

- [Multi-Agent Review - Adversarial Code Review Setup](/hermes/skills/catalog/multi-agent-review-setup)
- [Adjfks Corner Skills - Xiaohongshu and Debug Skills Setup](/hermes/skills/catalog/adjfks-corner-skills-setup)
- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)
- [Claude Code OWASP Security - Secure Review Setup](/hermes/skills/catalog/claude-code-owasp-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install opengrep before your first apply pass; the review stops until it is present.
- Run hrt-security-pass early in specs and design; it fires only when a change touches a trust boundary, so a silent pass is normal.
- Pin the installer to a tag for reproducible setups instead of following the latest tag.
- Do not silence a check to get green; the floor guard in hrt-apply-code-review flags suppressed lints, skips, deleted tests and stubs.
- Refresh vendored skills with `scripts/vendor-skills.cjs` using its check and apply modes, and keep vendor-lock.json committed.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
