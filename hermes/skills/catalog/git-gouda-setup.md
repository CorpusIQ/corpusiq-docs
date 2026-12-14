---
title: "Git Gouda - Git Repository Setup and Policy Skills"
description: "Setup guide for paulnsorensen/git-gouda: 5.8K combined installs across 19 listings; repository setup, protection, maintenance and GitHub policy."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/git-gouda-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "git", "github", "repository policy", "ci"]
---

# Git Gouda - Git Repository Setup and Policy Skills

**Source:** [paulnsorensen/git-gouda](https://www.skills.sh/paulnsorensen/git-gouda) via skills.sh - 5.8K combined installs across 19 indexed listings; first seen December 2026 (Dec 14, 2026 morning sweep)

**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-12-10. Skills live one-per-folder under `skills/<name>/SKILL.md`, each with its own references, templates and evals.

**Category:** Git repository setup, protection and maintenance

**Quality Tier:** 🟠 Orange. 19 of 19 sampled skills, 3 scanners each: 41 Pass, 14 Warn, 2 Fail.

paulnsorensen/git-gouda is a skills-only repository of agent skills for Git repository setup, protection, maintenance and shared GitHub policy. Every skill operates on repository files, local repository tooling, or explicitly authorized GitHub policy; there is no personal machine setup, agent orchestration, or general-purpose application work in the catalog.

The 19 listings span the full repo lifecycle: gh-bootstrap and safe-settings handle one-time and org-scale policy, oss-hygiene and codeowners cover contributor-facing and ownership surfaces, release and pr-title-lint serve the ship path, and repo-audit is the read-only health check that routes each finding to the skill that fixes it.

## Installation

Any agent via the skills CLI:

```bash
npx skills add paulnsorensen/git-gouda
```

Or a single skill:

```bash
npx skills add paulnsorensen/git-gouda --skill config-review-bot
```

Install one skill into the current repository with the GitHub CLI (from the repo README):

```bash
gh skill install paulnsorensen/git-gouda config-review-bot --agent codex --scope project
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| config-review-bot | 322 | Auditing and configuring CodeRabbit repository review policy. |
| prek | 320 | Onboarding prek pre-commit hooks and suggesting language-specific hook configs. |
| gh-bootstrap | 319 | One-time GitHub repo config: merge defaults, rulesets, release notes and release automation. |
| safe-settings | 318 | Scaffolding org-wide settings-as-code with the safe-settings GitHub App. |
| oss-hygiene | 317 | Adding community health files and supply-chain hygiene such as Dependabot, Scorecard and CodeQL. |
| branch-cleanup | 307 | Reporting stale branches and proposing delete-branch-on-merge. |
| justfile | 306 | Creating or migrating a justfile with ecosystem-aware recipes. |
| build-optimize | 305 | Optimizing local build, test and check commands with measured evidence. |
| labels-as-code | 304 | Managing repo labels as code and auto-labeling PRs by changed path. |
| codeowners | 304 | Authoring, validating and enforcing a CODEOWNERS file. |
| ci-optimize | 304 | Optimizing GitHub Actions wait time with measured evidence. |
| repo-attributes | 303 | Configuring .gitattributes, .editorconfig and .gitignore. |
| release | 303 | Cutting a release: version, notes, tag and publish. |
| actions-pinning | 303 | Pinning GitHub Actions uses references to commit SHAs. |
| repo-audit | 302 | Read-only audit of every catalog skill's checks against a repo. |
| pr-title-lint | 302 | Enforcing Conventional Commits pull request titles in CI. |
| agents-md | 302 | Creating, auditing and trimming AGENTS.md and its harness mirrors. |
| github-copilot-repo-instructions | 301 | Adding or auditing Copilot repository instructions and code review rules. |

The remaining 1 indexed listings range from 208 to 208 installs.

## Why This Matters for Hermes Agents

Repository setup is repetitive and easy to get subtly wrong: branch protection, merge defaults, CODEOWNERS, labels, CI speed and release plumbing each carry their own syntax and failure modes. This catalog turns each into a named, idempotent skill, so an agent applies repo policy the same way every time instead of improvising shell one-liners.

For a builder, the value is the loop: repo-audit runs a read-only check of every catalog skill against a repository and prints one row per gap with the skill that fixes it, then the agent applies exactly those skills. That turns "clean up this repo" into an ordered plan.

The catalog is deliberately scoped to repositories. Skills like gh-bootstrap and safe-settings draw a clean line between one-time single-repo config and org-scale settings-as-code, so an operator picks the right abstraction rather than over-reaching.

Because the skills are repository-only, they run anywhere an agent has repo access and explicit authorization for GitHub policy, without dragging in machine setup or orchestration concerns.

## Usage

| You say | What happens |
|---|---|
| "Set up this new repo" | gh-bootstrap locks the default branch, sets merge rules and scaffolds release notes and release tagging. |
| "Audit this repo" | repo-audit prints one row per catalog skill with status, evidence and the skill that fixes each gap. |
| "Make this repo open-source ready" | oss-hygiene scaffolds community health files and wires Dependabot, Scorecard and CodeQL. |
| "Pin our GitHub Actions" | actions-pinning pins every uses: reference to a verified commit SHA and keeps the pins fresh. |
| "Enforce Conventional Commits PR titles" | pr-title-lint scaffolds a CI check that fails bad titles and passes good ones. |
| "Who owns this path" | codeowners gathers ownership evidence, writes the CODEOWNERS rule and wires required review. |
| "Cut a release" | release decides the next semantic version, drafts notes, tags and publishes the GitHub release. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/paulnsorensen/git-gouda/main/skills/config-review-bot/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| config-review-bot | Pass | Pass | Warn |
| prek | Pass | Pass | Warn |
| gh-bootstrap | Pass | Pass | Warn |
| safe-settings | Pass | Pass | Warn |
| oss-hygiene | Pass | Warn | Warn |
| branch-cleanup | Pass | Pass | Warn |
| justfile | Pass | Pass | Pass |
| build-optimize | Pass | Pass | Warn |
| labels-as-code | Pass | Pass | Warn |
| codeowners | Pass | Pass | Fail |
| ci-optimize | Pass | Pass | Warn |
| repo-attributes | Pass | Pass | Pass |
| release | Pass | Pass | Warn |
| actions-pinning | Pass | Pass | Warn |
| repo-audit | Pass | Pass | Pass |
| pr-title-lint | Pass | Pass | Warn |
| agents-md | Pass | Pass | Pass |
| github-copilot-repo-instructions | Pass | Pass | Warn |
| bot-dependency-automerge | Pass | Pass | Fail |

The sample covers 19 of 19 indexed listings.

## Limitations

- Snapshot data, verified Dec 14, 2026: 5,750 combined installs across 19 indexed listings; 0 GitHub stars; MIT; last pushed 2026-12-10. Counts drift over time.
- Security verdicts cover all 19 listings, but codeowners and bot-dependency-automerge carry Snyk Fails, and 14 cells carry Warns (oss-hygiene on Socket and Snyk, plus config-review-bot, prek, gh-bootstrap, safe-settings, branch-cleanup, build-optimize, labels-as-code, ci-optimize, release, actions-pinning, pr-title-lint and github-copilot-repo-instructions on Snyk).
- The repository has 0 GitHub stars, so it carries little independent community signal as of this snapshot.
- bot-dependency-automerge sits below the 301-install threshold and is omitted from the table above.
- The catalog is repository-only by design, so it will not cover personal machine setup or general application work.

## Related

- [Worktrunk - Git Worktree Management Skill Setup](/hermes/skills/catalog/max-sixty-worktrunk-setup)
- [Odyssey4Me Agent Skills - Workspace and Git Suite Setup](/hermes/skills/catalog/odyssey4me-agent-skills-setup)
- [dev-agent-skills - Git, GitHub and Skill Authoring Setup](/hermes/skills/catalog/fvadicamo-dev-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run repo-audit first and let it print the gap report, then apply only the skills it names rather than pulling all 19 at once.
- Use the single-skill gh install (gh skill install paulnsorensen/git-gouda <name> --agent codex --scope project) to drop one skill into the current repo.
- Run gh-bootstrap before oss-hygiene; the oss-hygiene guidance says to run after gh-bootstrap and before announcing the repo.
- The catalog is repository-only, so confirm you have repo access and explicit authorization before any skill touches GitHub policy.
- Each skill ships its own references, templates and evals; the bundled validators reject missing resources and catalog drift.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
