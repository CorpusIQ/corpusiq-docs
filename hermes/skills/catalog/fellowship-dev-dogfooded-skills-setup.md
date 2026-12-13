---
title: "Dogfooded Skills - Agent Skill Library Setup"
description: "Setup guide for fellowship-dev/dogfooded-skills: 7.3K combined installs across 61 listings; a dogfooded, battle-tested agent skill library."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/fellowship-dev-dogfooded-skills/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "skill library", "runbooks", "devops"]
---

# Dogfooded Skills - Setup Guide

**Source:** [fellowship-dev/dogfooded-skills](https://www.skills.sh/fellowship-dev/dogfooded-skills) via skills.sh - 7.3K combined installs across 61 indexed listings; first seen December 2026 (Dec 12, 2026 evening sweep)

**GitHub:** 3 stars, no LICENSE file, `main` branch, last pushed 2026-10-18. Skills live in three namespaces (meta/, product/, ops/) at `skills/<namespace>/<name>/SKILL.md`.

**Category:** Cross-platform agent skill library (product, ops, and CI runbooks)

**Quality Tier:** 🟠 Orange. 20 of 61 sampled skills, 3 scanners each: 33 Pass, 23 Warn, 4 Fail.

dogfooded-skills is a cross-platform agent skill library compatible with 41+ agents via the Vercel `npx skills` ecosystem, built and battle-tested internally at fellowship-dev. Established skills come from real production workflows, and new experimental entries are identified explicitly and do not inherit those usage claims. Skills here are runbooks, not prompts: structured, concrete instructions with real commands, decision tables, and explicit gotchas, loaded into the agent's context only when invoked.

Skills are organized into three namespaces: meta (building and managing skills), product (PRDs, planning, requirements), and ops (CI, auditing, evidence capture). Each lives at `skills/<namespace>/<skill-name>/SKILL.md`, which is why the `--full-depth` flag is required for bulk installs.

## Installation

Install all skills:

```bash
npx skills add fellowship-dev/dogfooded-skills --full-depth --skill '*' -y
```

Install specific skills by name (repeat `--skill` per skill, not comma-separated):

```bash
npx skills add fellowship-dev/dogfooded-skills --full-depth --skill 'entropy-check' --skill 'hookshot' -y
```

`--full-depth` is required because skills sit in namespace subdirectories (ops/, product/, meta/); without it only top-level skills are discovered. Single-skill installs can use the subpath syntax with the full `skills/` prefix, for example `fellowship-dev/dogfooded-skills/skills/ops/entropy-check`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| double-check | 232 | Standalone PR double-check in a clean context: review, fix, and post. |
| create-compelling-prs | 230 | Prepare a PR that convinces in two minutes: body templates, visual evidence, and a self-audit checklist. |
| cto-review | 229 | CTO-level PR review with owner gate, CI and merge-authority checks, and a non-blocking visual-evidence notice for UI PRs. |
| review-pr | 224 | First-pass, read-only PR review in a clean isolated context. |
| issue-to-prd | 224 | Turn a GitHub issue into a spec before implementation: writes `specs/<issue>-<slug>/spec.md` with a PRD and a mandatory "Questions for the owner" section. |
| speckit-runner | 221 | Implement a GitHub issue end to end: runs speckit with an independent advisory review before one PR. |
| deps-runner | 221 | Run the full dependency update pipeline: scan, risk-eval, build-test, and merge-decision. |
| flowchad-runner | 202 | Verify local, preview, production, or recurring critical user flows with browser evidence and selective on-demand deployments. |
| fly-io | 201 | Deploy to Fly.io or configure flyctl, fly.toml, Fly.io secrets, databases, or GitHub Actions. |

The remaining 52 indexed listings range from 1 to 199 installs.

The four review-chain listings above (double-check, cto-review, review-pr, speckit-runner) were retired from the current tree and survive only as skills.sh index entries.

## Why This Matters for Hermes Agents

A runbook beats a prompt when the work repeats: a skill that carries the real command, the decision table, and the explicit gotcha makes an agent behave like a domain expert instead of a guesser. dogfooded-skills earns that claim by running its own workflows in production first, so the PR, review, deploy, and evidence skills encode what actually shipped rather than what a doc writer hoped would ship. For a Hermes agent, the install is one `npx skills` command with `--full-depth`, and the result is a namespaced library you can pull from piecemeal. The enforcement value is concrete: hookshot generates agent enforcement hooks that check a session against its outcome contract, entropy-check computes doc-freshness grades without making fixes, and issue-to-prd turns a loose issue into a spec with a mandatory owner-questions section before any implementation. The four review-chain skills form a ladder from first-pass read-only review up to a CTO-level gate with merge authority.

## Usage

| You say | What happens |
|---|---|
| "Install the full library" | `npx skills add fellowship-dev/dogfooded-skills --full-depth --skill '*' -y` installs every namespaced skill. |
| "Set up enforcement hooks" | hookshot generates doc-coverage reminders, skill-drift and markdown-lint warnings, plus session preflight and delivery-gate hooks. |
| "Check doc freshness" | entropy-check computes domain quality grades and updates QUALITY_SCORE.md without making fixes. |
| "Turn this issue into a spec" | issue-to-prd writes `specs/<issue>-<slug>/spec.md` with a PRD and a "Questions for the owner" section. |
| "Review this PR" | review-pr runs a first-pass, read-only review in a clean isolated context. |
| "Deploy to Fly.io" | fly-io configures flyctl and fly.toml for the deployment. |
| "Write today's rollcall report" | daily-report formats the standard 5-section team report. |

## Verification

Install one skill, confirm it landed in the agent skills directory, then probe a shipped SKILL.md on the `main` branch before reviewing (returns 200):

```bash
npx skills add fellowship-dev/dogfooded-skills --full-depth --skill 'entropy-check' -y
ls -l .claude/skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/fellowship-dev/dogfooded-skills/main/skills/ops/entropy-check/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 12, 2026) - re-check the security pages on skills.sh before production use:

The sample covers 20 of the 61 indexed listings; the four Fail cells all fall on the Gen Agent Trust Hub column (review-pr, fly-io, hookshot, visual-evidence).

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| double-check | Pass | Warn | Warn |
| create-compelling-prs | Pass | Pass | Warn |
| cto-review | Pass | Warn | Warn |
| review-pr | Fail | Pass | Warn |
| issue-to-prd | Pass | Warn | Warn |
| speckit-runner | Pass | Warn | Warn |
| deps-runner | Pass | Pass | Warn |
| flowchad-runner | Pass | Pass | Warn |
| fly-io | Fail | Pass | Pass |
| daily-report | Pass | Pass | Warn |
| write-report | Warn | Pass | Pass |
| entropy-check | Pass | Warn | Warn |
| hookshot | Fail | Pass | Pass |
| skill-builder | Pass | Pass | Pass |
| popsicle | Pass | Warn | Pass |
| trash-truck | Pass | Pass | Warn |
| playwright | Pass | Pass | Warn |
| spec-plan | Pass | Pass | Warn |
| setup-harness | Pass | Warn | Warn |
| visual-evidence | Fail | Pass | Warn |

## Limitations

- Snapshot data, verified December 12, 2026: 7,318 combined installs across 61 indexed listings; 3 GitHub stars; no LICENSE file; last pushed 2026-10-18. Counts drift over time.
- No open-source license is declared in the repo; treat the library as source-available unless the owner clarifies.
- The install index outruns the shipped skill set: 61 listings are indexed on skills.sh, but the current tree holds 35 SKILL.md files. double-check, cto-review, review-pr, and speckit-runner were retired (commit eaa6a4848dfc) and have no counterpart in the current tree.
- Only 20 of 61 listings were sampled for security verdicts; the other 41 have no published verdicts here.
- Experimental entries (jev-label-and-act, jev-search-and-rerank) are flagged experimental and do not inherit the production usage claims. jev-label-and-act was renamed from label-and-act, and existing installs are not auto-migrated.

## Related

- [testbud Skills - Agent Harness Testing Setup](/hermes/skills/catalog/zernie-testbud-setup)
- [DonnFelker Plugin Marketplace - Dev Workflow Skills Setup](/hermes/skills/catalog/donnfelker-plugin-marketplace-setup)
- [Fugazi QA Skills - Test Automation Setup](/hermes/skills/catalog/fugazi-test-automation-skills-agents-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always pass `--full-depth` on bulk installs; namespaced skills under ops/, product/, and meta/ are silently skipped without it.
- Repeat `--skill` per skill rather than comma-separating: `--skill 'entropy-check' --skill 'hookshot'`, not `--skill 'entropy-check,hookshot'`.
- Use `--skill '*'` to install all discovered skills in one command.
- Run meta/skill-builder before writing a new skill for this library so it meets the authoring standard and frontmatter spec.
- Check QUALITY_SCORE.md after entropy-check runs to see the current domain quality grades.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
