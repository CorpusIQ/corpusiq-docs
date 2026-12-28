---
title: "Petr Korobeinikov Skills - Claude Code Workflow Suite Setup"
description: "petr-korobeinikov/skills: 2.6K combined installs across 23 listings; opinionated Claude Code skills for shell habits, VCS, CI, security and audits."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/petr-korobeinikov-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "shell", "vcs", "security"]
---

# Petr Korobeinikov Skills - Setup Guide

**Source:** [petr-korobeinikov/skills](https://www.skills.sh/petr-korobeinikov/skills) via skills.sh - 2.6K combined installs across 23 indexed listings; first seen Dec 28, 2026 (morning sweep)
**GitHub:** 1 star, MIT license, `main` branch, last pushed 2026-12-20, skills nested under `skills/<category>/<name>/SKILL.md` with optional references and scripts, 48 files.
**Category:** Agent workflow and developer habits (shell, VCS, CI, security, tooling, prose)
**Quality Tier:** 🟠 Orange. 20 of 23 sampled skills, 3 scanners each: 47 Pass, 12 Warn, 1 Fail.

petr-korobeinikov/skills is a personal collection of Claude Code agent skills, plain markdown and highly opinionated. The 23 indexed listings span skill authoring, CI, security, shell habits, tooling, version control, web and writing. Skills install and restore through a project-level `skills-lock.json` that pins each skill to a source commit and a hash of the installed files.

## Installation

Install all skills, or one skill by name, pinned to the skills CLI 1.11.0:

```bash
npx skills@1.11.0 add petr-korobeinikov/skills --skill '*' --copy -a claude-code -y
npx skills@1.11.0 add petr-korobeinikov/skills --skill <skill-name> --copy -a claude-code
```

Add `-g` for global (`~/.claude/skills/`) instead of project (` .claude/skills/`). After a clone, restore exactly what the lockfile records, then update:

```bash
npx skills@1.11.0 install --frozen-lockfile -a claude-code
npx skills@1.11.0 check
npx skills@1.11.0 update -p -y
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| roast | 173 | Direct critical review of an artifact held to its own goals; surfaces problems and stops at findings without proposing fixes. |
| which | 141 | Forbids the which command; mandates the POSIX shell builtin command -v to check for a command. |
| skill-new | 141 | Scaffolds a new skill in the project's category layout, folder and SKILL.md included. |
| vcs-identity-check | 140 | Verifies VCS author identity before committing and recommends commit signing when missing. |
| vcs-commit-msg | 140 | Writes commit messages matching the project's existing style, never attributing an AI agent. |
| sembr | 140 | Reformats prose with Semantic Line Breaks, never altering wording or rendered output. |
| git-flow-next | 140 | Runs the Gitflow feature, release and hotfix flow via git-flow-next installed through mise. |
| mktemp-d | 137 | Forbids hardcoded /tmp paths and mandates mktemp -d for temporary files. |
| mise | 136 | Indexed listing for the mise tool manager; no matching skill directory in the current tree (the repo ships mise-strict instead). |
| shell-snippet-fmt | 134 | Wraps shell commands and scripts to 120 columns with explicit line continuations at safe break points. |
| jo | 133 | Builds JSON in shell snippets with jo instead of hand-written quoted JSON literals. |
| npx-skills | 129 | Documents the npx skills CLI and restores skills from the skills-lock.json lockfile. |
| tee | 128 | Captures full command output to a temp file before truncating the view with tail or head. |
| fd | 125 | Prefers fd over find for filesystem searches, falling back to find when absent. |
| act | 117 | Runs GitHub Actions workflows locally with act as a second check after actionlint. |
| actionlint | 115 | Validates GitHub Actions workflow files with actionlint before they are committed. |

The remaining 7 indexed listings range from 3 to 113 installs.

## Why This Matters for Hermes Agents

These skills encode developer discipline as small, opinionated rules that agents otherwise get wrong: using `which` instead of `command -v`, hardcoding `/tmp` paths, truncating output with `tail` and losing the full log, or attributing a commit to an AI. For builders, dependency-audit is a hard pre-adoption gate for any third-party package, combining a CVE scan with an isolated Docker inspection of the transitive tree. The lockfile mechanism makes skill installs reproducible across machines and CI, and the plain-markdown source is easy to inspect before adopting. ssh-audit turns an SSH server's crypto posture into concrete sshd_config directives.

## Usage

| You say | What happens |
|---|---|
| "Add a new skill to this project" | Loads skill-new and scaffolds the folder and SKILL.md in the right category. |
| "Check my commit message" | Loads vcs-commit-msg and rewrites the message to match the project's style. |
| "Audit this dependency before I add it" | Loads dependency-audit and runs the CVE and supply-chain gate. |
| "Lint my GitHub Actions" | Loads actionlint, then act, to validate workflows before commit. |
| "Fix my shell one-liner" | Loads shell-snippet-fmt to wrap it to 120 columns. |
| "Harden my SSH server" | Loads ssh-audit and maps findings to sshd_config directives. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/petr-korobeinikov/skills/main/skills/security/dependency-audit/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/petr-korobeinikov/skills/main/skills/writing/roast/SKILL.md | head -8
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| roast | Pass | Pass | Pass |
| which | Pass | Pass | Pass |
| skill-new | Pass | Pass | Warn |
| vcs-identity-check | Pass | Pass | Warn |
| vcs-commit-msg | Pass | Pass | Warn |
| sembr | Pass | Pass | Pass |
| git-flow-next | Pass | Pass | Warn |
| mktemp-d | Pass | Pass | Pass |
| mise | Pass | Pass | Pass |
| shell-snippet-fmt | Pass | Pass | Pass |
| jo | Pass | Pass | Warn |
| npx-skills | Pass | Pass | Warn |
| tee | Pass | Pass | Warn |
| fd | Pass | Pass | Fail |
| act | Pass | Pass | Warn |
| actionlint | Pass | Pass | Warn |
| dependency-audit | Pass | Pass | Warn |
| ssh-audit | Pass | Pass | Warn |
| dockerfile | Pass | Pass | Pass |
| hugo-seo | Pass | Pass | Warn |

The sample covers 20 of 23 indexed listings, with 47 Pass, 12 Warn and 1 Fail. The single Fail cell sits on fd under Snyk, and the 12 Warn cells are all under Snyk. The remaining 3 listings were not sampled, so check their skills.sh pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-28: 2,634 combined installs across 23 indexed listings; 1 GitHub star; MIT; last pushed 2026-12-20. Counts drift over time.
- The mise listing (136 installs) has no matching skill directory in the current tree; only mise-strict ships in the repository.
- The skills CLI is pinned to 1.11.0 in the README; a bare `npx skills` runs whatever is latest on npm.
- The rules are deliberately opinionated (for example, forbidding which and hardcoded /tmp); review each one before adopting it project-wide.
- Three listings are not shown in the table above and were not sampled for security.

## Related

- [Ruben Agent Skills - Git and Session Workflow Setup](/hermes/skills/catalog/rubenflamshepherd-ruben-agent-skills-setup)
- [Git Workflow Skill - Git Best Practices Agent Skill Setup](/hermes/skills/catalog/lufox-digital-git-workflow-skill-setup)
- [Worktrunk - Git Worktree Management Skill Setup](/hermes/skills/catalog/max-sixty-worktrunk-setup)
- [Pro Workflow - Developer Workflow Suite Setup](/hermes/skills/catalog/pro-workflow-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pin the skills CLI to 1.11.0 to match the lockfile hashes; a bare npx skills drifts to latest.
- Commit skills-lock.json so every clone restores the exact skill set and hashes.
- Run dependency-audit before adopting any new package; it is a hard gate, not a suggestion.
- Pair actionlint with act: lint first, then run the workflow locally before merge.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
