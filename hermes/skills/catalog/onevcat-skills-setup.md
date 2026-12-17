---
title: "Onevcat Skills - Jujutsu Version Control Setup"
description: "onevcat/skills: 0.4K combined installs across 1 listing; onevcat-jj teaches agents to use Jujutsu (jj) instead of git."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/onevcat-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "jujutsu", "version control", "git", "jj"]
---

# Onevcat Skills - Setup Guide

**Source:** [onevcat/skills](https://www.skills.sh/onevcat/skills) via skills.sh - 0.4K combined installs across 1 indexed listing; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 26 stars, no LICENSE file, `master` branch (not main), last pushed 2026-03-16, skill at skills/onevcat-jj/SKILL.md (2 files in the tree).
**Category:** Version control / Jujutsu (jj) workflow
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

onevcat/skills ships a single skill, onevcat-jj, that teaches an agent to use Jujutsu (jj) for local version control instead of git. It activates when the repo has a .jj/ directory, when the user or project config mentions jj, when the user says "use jj", or when any version control operation is needed in a jj-managed repo.

The repo README was not fetched for this sweep, so install and usage detail come from the skill's own SKILL.md and the skills.sh listing.

## Installation

The repo README was not fetched; the skills.sh listing command is `npx skills add onevcat/skills` (from the listing). The skill itself activates automatically when a .jj/ directory is present or a jj operation is requested, so there is no further setup step beyond installing it.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| onevcat-jj | 373 | Teach an agent to use Jujutsu (jj) for local version control: commit, branch, stash, and rebase in jj-managed repos instead of git. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Jujutsu (jj) is a git-compatible version control system with a cleaner command model, but an agent trained on git will issue git commands in a jj repo and either fail or create the wrong history. onevcat-jj routes those operations to jj automatically. For Hermes agents doing commit, branch, stash, or rebase work, the trigger conditions matter more than the content: the skill activates on a .jj/ directory, a mention of jj in config, an explicit request, or any version control operation in a jj-managed repo. That auto-detection means the agent does not need to be told which system the repo uses. Existing git-compatible repos keep working while the agent speaks jj.

## Usage

| You say | What happens |
|---|---|
| "Use jj for this repo" | The agent switches to Jujutsu commands for all version control work. |
| "Commit these changes" | The agent runs the jj equivalent and commits in the jj-managed repo. |
| "Create a branch" | The agent uses jj bookmarks and change handling instead of git branches. |
| "Stash this work" | The agent applies the jj workflow for shelving changes. |
| "Is this repo using jj?" | The agent checks for a .jj/ directory before choosing commands. |

## Verification

Probe the skill before installing. The SKILL.md returns 200 on the `master` branch and carries the `onevcat-jj` name:

```bash
curl -fsSL https://raw.githubusercontent.com/onevcat/skills/master/skills/onevcat-jj/SKILL.md | head -12
```

The tree holds just two files: README.md and skills/onevcat-jj/SKILL.md.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| onevcat-jj | Pass | Pass | Pass |

The sample covers 1 of 1 indexed listings. onevcat-jj carries Pass on all three scanners (Gen Agent Trust Hub, Socket, and Snyk).

## Limitations

- Snapshot data, verified 2026-12-16: 373 combined installs across 1 indexed listing; 26 GitHub stars; no LICENSE file; last pushed 2026-03-16. Counts drift over time.
- No LICENSE file in the tree, so reuse terms are unclear despite the clean scanner verdicts.
- The default branch is `master`, not `main`, so keep `master` in raw URLs.
- The repo README was not fetched for this sweep; only the skill's SKILL.md was reviewed.
- A single skill covering jj only; there is no git-focused counterpart in this repo.

## Related

- [Git Gouda - Git Repository Setup and Policy Skills](/hermes/skills/catalog/git-gouda-setup)
- [Worktrunk - Git Worktree Management Skill Setup](/hermes/skills/catalog/max-sixty-worktrunk-setup)
- [JWW Skills - Git, Handoff and Validation Workflow Setup](/hermes/skills/catalog/justin-jww-skills-setup)
- [dev-agent-skills - Git, GitHub and Skill Authoring Setup](/hermes/skills/catalog/fvadicamo-dev-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Check for a .jj/ directory first; if present, route all version control work through jj.
- jj is git-compatible, so existing repos keep working while the agent uses jj commands.
- The skill activates on commit, branch, stash, and rebase requests in jj-managed repos.
- Keep `master` in every raw GitHub URL for this repo.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
