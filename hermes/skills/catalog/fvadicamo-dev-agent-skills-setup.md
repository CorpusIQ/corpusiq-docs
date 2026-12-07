---
title: "dev-agent-skills - Git, GitHub and Skill Authoring Setup"
description: "fvadicamo/dev-agent-skills: 1.7K combined installs across 7 listings; Claude Code skills for Git, GitHub and skill authoring workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/fvadicamo-dev-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-06"
tags: ["hermes skill", "agent skill", "skill setup", "git", "github", "claude code"]
---

# dev-agent-skills - Setup Guide

**Source:** [fvadicamo/dev-agent-skills](https://www.skills.sh/fvadicamo/dev-agent-skills) via skills.sh - 1.7K combined installs across 7 indexed listings; first seen 2026-12-06 (evening sweep).

**GitHub:** [fvadicamo/dev-agent-skills](https://github.com/fvadicamo/dev-agent-skills), 72 stars, MIT license, branch main, last pushed 2026-09-11, not archived. Skills ship as a Claude Code plugin marketplace: five plugin directories under plugins/, each with its own .claude-plugin/plugin.json.

**Category:** Developer Tooling Skills - Git commits, GitHub PR workflows, skill authoring, destructive-command guardrails, public-repo privacy and decision records.

**Quality Tier:** 🟡 Yellow - Gen Agent Trust Hub and Socket pass every sampled skill, with Warn cells on three Snyk rows and no Fail.

dev-agent-skills is a Claude Code plugin from fvadicamo that bundles seven skills plus a guardrail hook. The GitHub workflow plugin covers the pull request lifecycle end to end: git-commit writes Conventional Commits, github-pr-creation opens a pull request with task validation and label checks, github-pr-review resolves review comments by severity, and github-pr-merge finalizes the merge after a pre-merge checklist. A second plugin, skill-authoring, ships creating-skills, a reference for authoring Claude Code skills against Anthropic's official best practices.

The README's stated motivation is that Claude Code already knows how to commit, create PRs and review code, but without structure it makes predictable mistakes: inconsistent commit formats, PRs opened against the wrong branch, review comments processed in random order, and verbose merge messages. The skills add the sequence. Two safety plugins complete the set: privacy-guard blocks private-infrastructure details from leaking into public repos, and decision-records writes architecture decision records to a collection's own convention. A separate guard-destructive PreToolUse hook, not model-invoked, runs before every Bash call and hard-blocks catastrophic commands.

## Installation

```text
# Add the marketplace, then install the plugins you want
/plugin marketplace add fvadicamo/dev-agent-skills
/plugin install github-workflow@dev-agent-skills
/plugin install skill-authoring@dev-agent-skills
/plugin install guardrails@dev-agent-skills
/plugin install privacy-guard@dev-agent-skills
/plugin install decision-records@dev-agent-skills
```

The skills are model-invoked: Claude activates them from a request, so "Create a commit" triggers git-commit and "Merge the PR" triggers github-pr-merge. The guardrails plugin's guard-destructive hook runs automatically on every Bash tool call and needs no invocation.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| github-pr-review | 584 | Classify and resolve PR review comments by severity, then reply to threads with the correct GitHub CLI syntax. |
| git-commit | 342 | Create Conventional Commits with type/scope/subject, matching the project's existing style. |
| github-pr-merge | 285 | Validate the pre-merge checklist, merge with a commit message, then clean up the branch. |
| github-pr-creation | 242 | Open pull requests with task validation, label checks and type-specific templates. |
| creating-skills | 210 | Author Claude Code skills against Anthropic's official best practices. |
| privacy-guard | 12 | Block private hostnames, paths and identities from leaking into public repos. |
| decision-records | 10 | Write and validate decision records to a collection's own convention. |

No indexed listing falls below 10 installs; all 7 appear in the table above.

## Why This Matters for Hermes Agents

This suite is a worked example of turning a model's existing capability into a repeatable process. Claude Code can already commit and open pull requests, but the failures the README lists are process failures, not ability failures: an inconsistent commit format across a session, a PR aimed at the wrong branch, review comments handled in random order. The value is the sequence each skill enforces, not the individual action. The github-pr-review severity ordering matters because a functional fix and a cosmetic one should not land in the same commit, and the batch strategy encodes that. The creating-skills reference is useful to anyone building agent skills themselves: it documents the full frontmatter field set and dynamic features like context injection and subagent execution that a generic prompt would miss. The privacy-guard skill is the one that generalizes beyond Git: the boundary it enforces between a private chat and a public repo applies to any agent that writes files to a shared repository. The guard-destructive hook is worth calling out because it is harness-only, adds no token cost, and runs even under reduced-supervision flags where a model's own judgment is the only other gate.

## Usage

| You say | What happens |
|---|---|
| "Create a commit" | git-commit writes a Conventional Commit matching the project's CLAUDE.md conventions. |
| "Open a PR" | github-pr-creation confirms the base branch, validates tasks and suggests existing labels. |
| "Address review comments" | github-pr-review triages comments by severity and applies fixes in batches. |
| "Merge the PR" | github-pr-merge runs the pre-merge checklist, then merges and deletes the remote branch. |
| "Help me create a skill" | creating-skills walks the skill-authoring frontmatter and structure. |
| "Check this public repo for leaks" | privacy-guard bootstraps the pre-commit denylist hook. |
| "Record this decision" | decision-records proposes an ADR and writes it only after approval. |

## Verification

```bash
# Read the github-pr-review contract before installing
curl -s https://raw.githubusercontent.com/fvadicamo/dev-agent-skills/main/plugins/github-workflow/skills/github-pr-review/SKILL.md | head -n 15
# Read the creating-skills reference
curl -s https://raw.githubusercontent.com/fvadicamo/dev-agent-skills/main/plugins/skill-authoring/skills/creating-skills/SKILL.md | head -n 15
```

Both SKILL.md files live in the repository's plugins/<plugin>/skills/<name>/ directory layout, so they are readable before you run the marketplace add command. The install commands in the Installation section are the only mechanism the README documents.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-06) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| github-pr-review | Pass | Pass | Warn |
| git-commit | Pass | Pass | Pass |
| github-pr-merge | Pass | Pass | Warn |
| github-pr-creation | Pass | Pass | Warn |
| creating-skills | Pass | Pass | Pass |
| privacy-guard | Pass | Pass | Pass |
| decision-records | Pass | Pass | Pass |

Of the 21 sampled cells, 18 are Pass, 3 are Warn, and 0 are Fail (no sampled skill carries a Fail cell).

## Limitations

- Snapshot data, verified 2026-12-06: 1,685 combined installs across 7 indexed listings; 72 GitHub stars; MIT license; last pushed 2026-09-11. Counts drift over time.
- The skills target Claude Code specifically; installation is the Claude Code plugin marketplace and slash commands, not a generic skills CLI.
- The guard-destructive hook is client-side and Bash-only, so it protects machines where it is installed, not shared environments or the GitHub web UI.
- privacy-guard scans what a commit adds, so it stops new leaks and does not audit history, and the denylist is per-repo and gitignored.
- 72 stars and a 2026-09-11 last push make this a small project with a single public maintainer account; the skills are recent.

## Related

- [Cadence - PR Review and Issue Triage Setup](/hermes/skills/catalog/cadence-setup)
- [Code Review Graph - Local Code Intelligence Setup](/hermes/skills/catalog/code-review-graph-setup)
- [PStack Skills - Engineering Discipline Suite Setup](/hermes/skills/catalog/pstack-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install github-workflow and guardrails together: the PR skills drive the workflow, and the hook catches destructive commands regardless of model intent.
- Read CLAUDE.md after cloning; git-commit enforces project-specific commit conventions it finds there.
- Run privacy-guard's setup early on any public repo; the denylist is gitignored so it never publishes the tokens it protects.
- Let github-pr-review triage first; it processes comments by severity and batches cosmetic fixes separately from functional ones.
- The guard-destructive hook is harness-only and adds no token cost, so there is little reason to skip the guardrails plugin.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
