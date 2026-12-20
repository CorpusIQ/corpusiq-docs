---
title: "Git Workflow Skill - Git Best Practices Agent Skill Setup"
description: "lufox-digital/git-workflow-skill: 0.8K combined installs across 1 listing; an agent skill for Git branching, Conventional Commits, and CI/CD."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lufox-digital-git-workflow-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "git", "pull requests", "ci-cd", "conventional commits"]
---

# Git Workflow Skill - Setup Guide

**Source:** [lufox-digital/git-workflow-skill](https://www.skills.sh/lufox-digital/git-workflow-skill) via skills.sh - 0.8K combined installs across 1 indexed listing; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 66 stars, NOASSERTION license (README documents split MIT code / CC-BY-SA-4.0 content), `main` branch, last pushed 2026-12-20, skill at `skills/git-workflow/SKILL.md` with references, scripts, and tests (141 files).
**Category:** Git / software development workflow
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

Git Workflow Skill is a single-skill repository from Lufox Digital that encodes expert Git patterns: branching strategies, Conventional Commits with semantic versioning, pull request workflows, merge gates, git hooks, and CI/CD integration. It targets Claude Code, Cursor, GitHub Copilot, and other skills-compatible agents, and it ships far more than a SKILL.md.

The repo is built to production standards: a checkpoints file, evals, a broad shell test suite, and a `/pr-finish` slash command that drives a pull request to a fully-green merged state. It also ships hooks and commands alongside the skill, with a split license (MIT for code, CC-BY-SA-4.0 for content).

## Installation

The README offers several install routes. The npx route (skills.sh):

```bash
npx skills add https://github.com/lufox-digital/git-workflow-skill --skill git-workflow
```

The npx route installs the SKILL.md only; the repo also ships hooks and commands it does not install, so use the marketplace or a skills-directory clone for those. Claude Code marketplace route:

```bash
/plugin marketplace add lufox-digital/claude-code-marketplace
/plugin install git-workflow@netresearch-claude-code-marketplace
```

Or clone into the skills directory (loads on the next session as `git-workflow@skills-dir`):

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/lufox-digital/git-workflow-skill.git ~/.claude/skills/git-workflow
```

For PHP and Node projects the README also documents `composer require netresearch/git-workflow-skill` and an npm install via the @netresearch/agent-skill-coordinator.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| git-workflow | 776 | Branching strategies, Conventional Commits, PR review and merge gates, git hooks, and CI/CD integration. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Git workflows are exactly the kind of procedural knowledge an agent gets subtly wrong: it squashes when it should not, merges without a gate, or writes a commit message that breaks semantic versioning. This skill pins those conventions, maps Conventional Commit types to version bumps, and carries the merge-gate discipline that prevents a dropped change or a half-reviewed PR.

The package is also a strong example of how far a single skill can go beyond a markdown file. It ships checkpoints and evals, a `/pr-finish` command that preflights the merge gate, rebases, fixes CI locally, resolves review threads, and merges when green, plus a test suite that covers the merge scripts against real edge cases.

For a builder running agents against a shared repo, the practical wins are concrete: signed commits, default-branch checks before scripting, atomic commits, and a documented CI-watching loop from the CLI. The split license is the one thing to read before redistributing.

## Usage

| You say | What happens |
|---|---|
| "Set up Git Flow for this repo" | Uses the branching-strategies reference for feature, release, and hotfix branches. |
| "Configure Conventional Commits with semantic versioning" | Uses the commit-conventions reference to map types to version bumps. |
| "Create a GitHub Actions workflow for CI/CD" | Uses the ci-cd-integration reference for watching CI and mirror sync. |
| "Set up pre-commit hooks for linting" | Uses the git-hooks-setup reference (lefthook, captainhook, husky, pre-commit). |
| "Drive this PR to a merged state" | Runs the `/pr-finish` command to preflight, rebase, fix CI, resolve threads, and merge. |
| "Resolve this merge conflict without losing changes" | Uses the advanced-git and merge-gate references for a verified, clean merge. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/lufox-digital/git-workflow-skill/main/skills/git-workflow/SKILL.md | head -12
```

The repo also ships a harness verifier (`scripts/verify-harness.sh`) and a shell test suite under `tests/`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| git-workflow | Pass | Pass | Warn |

The sample covers the single indexed listing. git-workflow passes the Gen Agent Trust Hub and Socket and carries a Snyk Warn; there are no Fail verdicts. The repo documents its own security posture in docs/SECURITY-ASSURANCE.md and runs CodeQL, secret scanning, and dependency review on pull requests to main.

## Limitations

- Snapshot data, verified 2026-12-20: 776 combined installs across 1 indexed listing; 66 GitHub stars; NOASSERTION license; last pushed 2026-12-20. Counts drift over time.
- Split licensing: the GitHub API reports NOASSERTION, while the README documents MIT for code and CC-BY-SA-4.0 for content.
- The npx route installs the SKILL.md only; hooks and commands require the marketplace or a skills-directory clone.
- The skill defers release creation to github-release and blocked-PR diagnosis to github-project, which are separate skills not in this repo.

## Related

- [dev-agent-skills - Git, GitHub and Skill Authoring Setup](/hermes/skills/catalog/fvadicamo-dev-agent-skills-setup)
- [Vlad Mocanu Skills - Agent Team and PRD Workflow Setup](/hermes/skills/catalog/vtmocanu-skills-setup)
- [NestJS Best Practices - 40-Rule Agent Skill Setup Guide](/hermes/skills/catalog/agent-nestjs-skills-setup)
- [Allen Eubank Claude Code - Best-Practices Skills Setup](/hermes/skills/catalog/alleneubank-claude-code-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the marketplace route to get hooks and commands, not just the SKILL.md.
- Run `/pr-finish` to preflight the merge gate, rebase, fix CI, resolve threads, and merge in one pass.
- Keep commits atomic and follow Conventional Commits; the skill maps types to semantic-version bumps.
- Check the default branch before scripting operations; the skill flags this as a core convention.
- Read docs/SECURITY-ASSURANCE.md to understand what the repo promises and does not promise.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
