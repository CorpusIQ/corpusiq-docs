---
title: "Hexsis - Repository Hygiene Skills Setup"
description: "hexsis-llc/skills: 1,871 combined installs across 7 indexed listings; seven skills for git commits, docs governance, PR review."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/hexsis-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "git commits", "docs governance", "code review"]
---

# Hexsis - Setup Guide

**Source:** [hexsis-llc/skills](https://www.skills.sh/hexsis-llc/skills) via skills.sh - 1,871 combined installs across 7 indexed listings; first seen 2026-12-04 (Dec 4, 2026 morning sweep)

**GitHub:** [hexsis-llc/skills](https://github.com/hexsis-llc/skills), 1 star, CC-BY-4.0 license, branch main, last pushed 2026-11-23, not archived. Seven skills each live under a `skills/<name>/SKILL.md` entrypoint.

**Category:** Repository hygiene - seven agent skills that keep git history, docs and PR review tidy.

**Quality Tier:** 🟠 Orange. 7 of 7 skills sampled: 14 Pass, 4 Warn, 1 Fail verdicts across the three scanners. Snyk returned all four Warn and the single Fail cell; Gen Agent Trust Hub and Socket passed every sampled skill.

Hexsis Skills is a reusable agent-skill pack maintained by Hexsis, centred on the mechanical hygiene an agent touches every session: committing, testing, reviewing and documenting. The two most-installed skills are `git-committer` (528 installs) and `gwt-tester` (529 installs), followed by `docs-governance` (432 installs). The pack is local-first and deterministic: each skill is a plain `SKILL.md` plus supporting scripts or references, and `git-committer` reduces a whole diff to one conventional one-line message rather than asking the agent to improvise one.

The credible mechanism is structure over judgement. `docs-governance` keeps docs the product authority through one dated owner-decision register, lasting docs grouped by kind under `docs/`, and scratch in an ignored `.scratch/`; `gwt-tester` standardises tests into Given/When/Then blocks with assertion-only Then clauses and shallow nesting. There is no network dependency and no runtime service to trust, only markdown instructions and a handful of small scripts.

## Installation

```bash
npx -y skills add hexsis-llc/skills
```

This installs all seven skills at once. Each skill has its own `SKILL.md`; reference a skill by name in the assistant and follow its local instructions. The bare form `npx skills add hexsis-llc/skills` also works.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| gwt-tester | 529 | Write or refactor tests into clear Given/When/Then structure |
| git-committer | 528 | Generate a conventional one-line commit message from a git diff |
| docs-governance | 432 | Keep docs the product authority with a dated owner-decision register and grouped docs |
| pair-review | 136 | Review a GitHub PR together with the user and post only the agreed comments |
| wayfinder-pane | 129 | Build a static Glass Page site showing tickets as cards on a dependency map |
| pub-package-explorer | 114 | Find and read Dart/Flutter package source from local deps or pub.dev |
| claude-pr-review | 3 | Set up review-only Claude PR review in GitHub Actions |

The table lists all seven indexed skills.

## Why This Matters for Hermes Agents

Hermes agents produce commits, docs and PRs as a side effect of nearly every task, and the failure modes are exactly the ones this pack addresses: inconsistent commit messages, tests that wander away from a shared shape, and docs that drift from the decisions that made them. Wiring `git-committer` into a Hermes commit flow removes the guess of phrasing a conventional message and keeps the history parseable by tools. `docs-governance` gives a Hermes agent a fixed place to record an owner decision and a rule for where lasting docs versus scratch notes belong, so the agent does not re-read a whole repo to answer "where does this go". The pack fits the local, deterministic lane of the Hermes router: it is markdown and small scripts with no network calls, and every answer is grounded in the repo's own SKILL.md rather than a remote model. The verifiable property that keeps output grounded is the Given/When/Then and conventional-commit shapes, which a Hermes agent can check locally before a commit or PR leaves the machine.

## Usage

| You say | What happens |
|---|---|
| Commit these changes | git-committer turns the diff into one conventional one-line message |
| Write tests for this function | gwt-tester scaffolds a Given/When/Then test with assertion-only Then blocks |
| Record the decision we just made about the API | docs-governance adds a dated entry to the owner-decision register |
| Review PR #12 with me | pair-review shares findings, then posts only the comments you both agreed on |
| Set up Claude to review PRs in this repo | claude-pr-review adds a review-only GitHub Actions workflow |
| Where is the code for this Dart package? | pub-package-explorer resolves and reads the package source |

## Verification

```bash
npx skills add hexsis-llc/skills
curl -s https://raw.githubusercontent.com/hexsis-llc/skills/main/skills/git-committer/SKILL.md | head -n 20
curl -s https://raw.githubusercontent.com/hexsis-llc/skills/main/skills/docs-governance/SKILL.md | head -n 20
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| gwt-tester | Pass | Pass | Pass |
| git-committer | Pass | Pass | Pass |
| docs-governance | Pass | Pass | Warn |
| pair-review | Pass | Pass | Warn |
| wayfinder-pane | Pass | Pass | Fail |
| pub-package-explorer | Pass | Pass | Warn |
| claude-pr-review | Pass | Pass | Warn |

Across the 21 sampled cells there are 14 Pass, 4 Warn and 1 Fail; every Warn and the single Fail come from Snyk, so read Snyk's advisory before adopting wayfinder-pane in a production repo.

## Limitations

- Snapshot data, verified 2026-12-04: 1,871 combined installs across 7 indexed listings; 1 GitHub stars; CC-BY-4.0 license; last pushed 2026-11-23. Counts drift over time.
- `claude-pr-review` has only 3 installs, so its GitHub Actions workflow is the least exercised path in the pack.
- `wayfinder-pane` carries the pack's only Fail verdict, on Snyk.
- The repo is single-star and small, so the maintenance footprint is thin and changes land slowly.
- `wayfinder-pane` ships a Python build script and pane content file, so publishing its Glass Page site needs Python.

## Related

- [Matt Pocock Agent Workflow Suite - 20-Skill Setup Guide](/hermes/skills/catalog/mattpocock-agent-workflow-suite-setup) - docs-governance is layered on Matt Pocock's skills
- [Code Review Skill - 20+ Language Review Guides](/hermes/skills/catalog/code-review-skill-setup) - pair-review and claude-pr-review cover the same PR review lane
- [Git PR Review (skills.sh) - Automated PR description](/hermes/skills/catalog/git-pr-review-skills-sh-setup) - git-committer complements the PR description workflow
- [Skills Catalog](/hermes/skills/catalog)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the whole pack with one `npx -y skills add hexsis-llc/skills` call rather than pulling skills one at a time.
- Start with `git-committer`: a commit is the cheapest place to see the pack work, and the verification is a single `git log` line.
- Expect `docs-governance` to want an ignored `.scratch/` directory and a dated decision register before it will accept new decisions.
- Keep the pack's local SKILL.md files as the source of truth; there is no server to query, so answers stay local and deterministic.
- Treat `wayfinder-pane` as optional until you have reviewed its Snyk advisory.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
