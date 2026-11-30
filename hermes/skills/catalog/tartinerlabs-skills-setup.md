---
title: "Tartine Skills - Engineering and Swift Workflows"
description: "tartinerlabs/skills: 10.5K combined installs. Claude Code skills for git workflows, GitHub automation, security audits, refactoring, and Swift/iOS."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tartinerlabs-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-30"
tags: ["hermes skill", "agent skill", "skill setup", "git workflows", "swift", "ios"]
---

# Tartine Labs Skills - Setup Guide

**Source:** [tartinerlabs/skills](https://www.skills.sh/tartinerlabs/skills) via skills.sh - 10.5K combined installs across 42 indexed listings; first seen 2026-11-30 (Nov 30 morning sweep)

**GitHub:** [tartinerlabs/skills](https://github.com/tartinerlabs/skills) - 9 stars, MIT license, branch main, last pushed 2026-11-30. Skills live under plugins/<collection>/skills/ and xcode-skills/ in the repo tree.

**Category:** Developer Workflows - git/GitHub automation, code refactoring, security audits, and Swift/iOS specialist skills.

**Quality Tier:** 🟠 Orange - two sampled listings fail Snyk while the other scanners pass.

tartinerlabs/skills ships language-agnostic agent skills for git and GitHub workflows, code quality, and project tooling, with first-class JS/TS support. Each skill bundles modular, independently editable rules, and several - security, github-actions, refactor - produce structured severity-graded audit reports with auto-fix. Secret scanning is a first-class concern: commit, security, and setup enforce GitLeaks by default, with TruffleHog accepted.

The repository also publishes the Apple-authored xcode-skills collection, fifteen Swift and iOS specialist skills exported unchanged from Xcode 27.0, plus design skills for UX psychology, visual design, accessibility, and Apple featuring readiness. The five workflow, quality, security, tooling, and design collections each install as their own plugin, and the polyglot skills detect the project language and load only the matching guide.

## Installation

Install via Claude Code plugin by adding the marketplace, then the collections you need:

```bash
claude plugin marketplace add tartinerlabs/skills

claude plugin install workflow@tartinerlabs
claude plugin install quality@tartinerlabs
claude plugin install security@tartinerlabs
claude plugin install tooling@tartinerlabs
claude plugin install design@tartinerlabs
```

Install via skills.sh (swap `-a claude-code` for the agents you use):

```bash
# Install all skills
pnpm dlx skills add tartinerlabs/skills -a claude-code

# Install a single skill
pnpm dlx skills add tartinerlabs/skills/commit -a claude-code
```

A project install writes skills to `.agents/skills/` and records them in `skills-lock.json`; restore on a fresh clone or in CI with:

```bash
pnpm dlx skills install
```

The Apple-authored xcode-skills collection installs through its own plugin identity:

```bash
# Codex
codex plugin add xcode-skills@tartinerlabs

# Claude Code
claude plugin install xcode-skills@tartinerlabs

# Direct installer
pnpm dlx skills add https://github.com/tartinerlabs/skills/tree/main/xcode-skills
```

Codex, Cursor, and OpenCode each ship repo-scoped plugin metadata; the OpenCode form is:

```bash
opencode plugin add 'github:tartinerlabs/skills#main::path:plugins/workflow'
```

The Context7 skills channel is retired; `ctx7 skills install` is deprecated upstream.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| security | 601 | OWASP Top 10 audit, secret scanning, and dependency CVE review |
| project-structure | 541 | Directory colocation, grouping, and anti-pattern checks |
| github-actions | 464 | Workflow creation and SHA pinning, permissions, and caching audits |
| testing | 452 | Unit and component test writing, running, and coverage |
| commit | 444 | Conventional commits with GitLeaks secret scanning |
| create-pr | 443 | Push and open PRs with structured description and auto-assignment |
| naming-format | 440 | Filename and export naming convention audits |
| refactor | 432 | Dead code, nesting, and design pattern cleanup |
| setup | 431 | Lint, format, git hooks, and secret scanner toolchain setup |
| create-branch | 431 | Branch naming validation with GitHub issue linking |
| update-project | 430 | AGENTS.md, README, and rules synced to current state |
| github-issues | 428 | Issue and feature request creation and management |
| swiftui-specialist | 379 | Apple-authored SwiftUI best practices and performance guidance |
| uikit-app-modernization | 378 | Modernize UIKit apps for multi-window environments |
| adopt-c-bounds-safety | 376 | Adopt and debug the C bounds-safety language extension |
| swiftui-whats-new-27 | 376 | SwiftUI APIs, behaviors, and deprecations in SDK 27 |
| audit-xcode-security-settings | 376 | Audit and enable security-oriented Xcode build settings |

The remaining 25 indexed listings range from 3 to 375 installs.

## Why This Matters for Hermes Agents

tartinerlabs/skills is a dense, language-aware suite: the general workflow and audit skills work in any language, while setup, deps, and testing detect the project language and load only the matching guide, so a JS project never loads Go or Rust content. The modular rules architecture matters for builders because each rule ships as a standalone file that can be added, removed, or edited without forking the skill, a clean template for shipping opinionated guidance that survives maintenance. The workflow collection encodes hard-won git and GitHub mechanics - conventional commit detection, branch naming validation, SHA-pinned Actions, issue linking - as loadable rules rather than prose, so an agent applies them consistently across repos. The security posture is unusual: secret scanning is built into commit, security, and setup by default, which front-loads supply-chain safety at the point of change rather than as a separate gate. The xcode-skills collection is a real-world example of first-party guidance, Apple-authored and exported from Xcode 27.0, republished through a third-party marketplace with only the wrapper maintained, a model worth studying for any vendor-published skill set. Together the 42 listings span the full loop from setup and refactor through commit, PR, CI, and security, which makes the repo a useful reference for how a broad catalog can stay coherent through per-collection plugin packaging.

## Usage

| You say | What happens |
|---|---|
| "Audit this repo for security issues" | Loads the security skill to scan for hardcoded secrets, dependency CVEs, and OWASP Top 10 findings, then reports severity-graded results. |
| "Commit my changes" | Detects the repo's commit convention, stages the work, and creates a clean commit with GitLeaks secret scanning. |
| "Open a PR for this branch" | Pushes the branch and opens a pull request with a structured title, description, and auto-assignment. |
| "Set up linting and git hooks" | Detects the language and installs the ecosystem's lint, format, hook, and secret-scanning toolchain. |
| "Make this SwiftUI code faster" | Loads the swiftui-specialist skill for Apple-authored SwiftUI best practices and performance guidance. |
| "Harden my Xcode build settings" | Runs audit-xcode-security-settings to progressively enable warnings, the static analyzer, and Enhanced Security features. |
| "What changed in SwiftUI 27" | Consults swiftui-whats-new-27 for new APIs, behaviors, and deprecations in the 2027 OS releases. |

## Verification

Skills live under plugins/<collection>/skills/ and xcode-skills/ on branch main. Fetch a SKILL.md directly to review its frontmatter and rules before installing:

```bash
curl -sL https://raw.githubusercontent.com/tartinerlabs/skills/main/plugins/workflow/skills/commit/SKILL.md
```

After a clone, list the skill directories to confirm the set, or review a collection's own README under plugins/<collection>/README.md. A project install records the skill set in `skills-lock.json` under `.agents/skills/`; commit both so every clone restores the same set with `pnpm dlx skills install`.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-30) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| security | Pass | Pass | Pass |
| project-structure | Pass | Pass | Pass |
| github-actions | Pass | Pass | Fail |
| testing | Pass | Pass | Pass |
| commit | Pass | Pass | Warn |
| create-pr | Pass | Pass | Warn |
| naming-format | Pass | Pass | Fail |
| refactor | Pass | Pass | Pass |
| setup | Pass | Pass | Pass |
| create-branch | Pass | Pass | Warn |
| update-project | Pass | Pass | Pass |
| github-issues | Pass | Pass | Warn |
| swiftui-specialist | Pass | Pass | Pass |
| uikit-app-modernization | Pass | Pass | Pass |
| adopt-c-bounds-safety | Pass | Pass | Pass |
| swiftui-whats-new-27 | Pass | Pass | Pass |
| audit-xcode-security-settings | Pass | Pass | Pass |
| modernize-tests | Pass | Pass | Pass |
| device-interaction | Pass | Pass | Pass |
| deps | Pass | Pass | Pass |

Across the 20 sampled listings, 14 pass all three scanners, 4 warn on Snyk, and 2 fail Snyk.

## Limitations

- Snapshot data, verified 2026-11-30: 10,505 combined installs across 42 indexed listings; 9 GitHub stars; MIT license; last pushed 2026-11-30. Counts drift over time.
- The xcode-skills collection is Apple-authored material exported from Xcode 27.0 and published unchanged; it is distributed with attribution rather than under the Tartiner Labs MIT license.
- Several xcode-skills workflows expect Xcode's agent runtime, including Xcode project tools, device interaction, and subagent support, and will not run fully in a plain agent environment.
- Security verdicts sample 20 of the 42 indexed listings, not the full catalog; re-check each skill's pages before production use.
- The Context7 skills channel is retired: `ctx7 skills install` is deprecated upstream and stops working in the next major release.

## Related

- [SwiftUI Pro - Apple UI Development Skill](/hermes/skills/catalog/twostraws-swiftui-pro-setup)
- [SwiftData Pro - Swift Data Modeling Skill Setup](/hermes/skills/catalog/swiftdata-pro-setup)
- [AI Engineering from Scratch - Course Tutor Skills Setup](/hermes/skills/catalog/ai-engineering-from-scratch-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Review a SKILL.md via the raw curl before installing; the whole skill is one fetch away.
- Install by collection plugin (workflow, quality, security, tooling, design) instead of pulling all 42 skills when you only need one area.
- The modular rules architecture lets you add a project rule by dropping a new `.md` file into a skill's rules/ directory without forking it.
- Secret scanning already runs by default in commit, security, and setup; TruffleHog is accepted as an alternative to GitLeaks.
- Commit `skills-lock.json` so every clone and worktree restores the same skill set with `pnpm dlx skills install`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
