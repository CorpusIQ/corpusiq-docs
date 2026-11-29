---
title: "Agent Context - Shared Skills for Repository Work"
description: "clhbid/agent-context: 8.4K combined installs. Shared agent skills for clhbid repos: issue tracking, pull requests, Outlook email and lean writing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/agent-context-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "issue tracking", "github", "outlook", "writing"]
---

# Agent Context - Setup Guide

**Source:** [clhbid/agent-context](https://www.skills.sh/clhbid/agent-context) via skills.sh - 8.4K combined installs across 10 indexed listings; first seen 2026-11-29 (Nov 29 morning sweep)

**GitHub:** [clhbid/agent-context](https://github.com/clhbid/agent-context) - 0 stars, no LICENSE file, branch main, last pushed 2026-11-25; skills live under `skills/<name>/SKILL.md`, with `GLOSSARY.md`, `labels.yml` and `scripts/install-agent-skills.sh` at the repo root.

**Category:** Development

**Quality Tier:** 🟡 Yellow - 0 stars and no LICENSE file; no Fail cells, but eight of the 10 sampled listings carry a Warn on Snyk and two (review-walkthrough, sending-emails-with-outlook) also carry a Warn on the Gen Agent Trust Hub; writing-lean and house-rules pass all three auditors.

clhbid/agent-context packages the agent context every clhbid repo shares as installable Agent Skills: tracker conventions, the AFK loop, the business-update cycle and the pull request template. Nothing here is copied into a repo. A container installs it, so there is one place to change something and every repo picks it up. The skills.sh index lists 10 skills at 8,372 combined installs.

The set covers GitHub issue and board operations, opening and updating pull requests, mentoring code reviewers, sweeping Outlook email into issues, and lean writing rules that every other skill points at. Matt Pocock's skills are installed alongside rather than vendored, so upstream fixes keep flowing and the repo maintains only its own delta. The repo has 0 stars and no LICENSE file.

## Installation

Any Agent Skills-compatible agent can add the collection with one command, with Matt Pocock's skills installed alongside:

```bash
npx -y skills add clhbid/agent-context --global --yes
npx -y skills add mattpocock/skills --global --yes
```

`--global` puts the skills in the user directory so they survive across repos in a container; `--yes` is required in a non-interactive `postCreateCommand`. The repo is public, so neither line needs a token.

Later:

```bash
npx skills update --global --yes   # pull the latest
npx skills list                    # what's installed, and from where
```

`--global` is not optional on update: the skills were installed with `--global`, and a bare `npx skills update` only considers project skills, so it prints "No project skills to update" and changes nothing.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| issue-tracker | 1,010 | Supply the issue tracker and triage label vocabulary for GitHub issue and board operations in a clhbid repo. |
| afk-loop | 1,008 | Guide AFK agent runs: which work goes to Copilot versus Claude Code, what makes a complete brief, how to review the returned pull request, and what to do when a run goes wrong. |
| cycle-review | 1,007 | Run the cycle-review meeting round trip on the CLHbid Delivery board, publishing the notes discussion and processing returned notes into cycles and statuses. |
| open-pr | 1,003 | Open, push or update a GitHub pull request: base branch, title, closing reference, size check, ready or draft. |
| writing-lean | 985 | Lean writing and fluent code for code, comments, docs, pull requests, issues, reviews and commit messages. |
| house-rules | 969 | Apply the clhbid house rules when writing, testing or reviewing code, issues or business documents. |
| email-to-issue | 939 | Sweep flagged Outlook threads, or threads named by subject, into GitHub issues or comments. |
| review-walkthrough | 750 | Mentor a reviewer through a pull request step by step and post the agreed findings as one GitHub review. |
| sending-emails-with-outlook | 352 | Compose Outlook email bodies through the Microsoft 365 connector: bare HTML, paragraph spacing and draft changes. |

The remaining 1 indexed listing is domain-docs (349 installs).

## Why This Matters for Hermes Agents

agent-context is a worked example of the shared-context-as-skills pattern: one repo holds the conventions every clhbid repo follows, and a container installs them so there is a single place to change something and every repo picks it up with no per-repo copy and no sync step. The separation of concerns is worth copying: issue-tracker holds the shared tracker and triage-label vocabulary that Matt Pocock's to-spec, to-tickets, triage and wayfinder skills expect, so the workflow skills stay thin and the vocabulary updates in one place. house-rules is a single source-of-truth gate every agent loads before changing code or writing issues and business documents, and it defers to writing-lean for style, the same split a Hermes profile uses between hard rules and reference material. The afk-loop skill documents a concrete handoff protocol: which work goes to Copilot versus Claude Code, what makes a complete agent brief, and how to review and recover a run. The install story is also instructive: upstream skills are installed alongside rather than vendored, so upstream fixes keep flowing and only the in-house delta is maintained.

## Usage

| You say | What happens |
|---|---|
| "Open a PR for these changes" | Uses open-pr to set base branch, title, closing reference, size check and draft state, then writes the body with the pr tool. |
| "Sweep my flagged Outlook threads into GitHub" | Runs /email-to-issue to turn flagged threads into issues or comments through the Microsoft 365 connector. |
| "Review this pull request" | Runs /review-walkthrough <PR> to mentor the reviewer step by step and post the findings as one GitHub review. |
| "What do I hand to Copilot versus Claude Code?" | Uses afk-loop to split the work, write a complete brief and review what comes back. |
| "Publish this cycle's review notes" | Uses cycle-review to publish the meeting notes and process returned decisions into Cycle and Status fields. |
| "Draft an Outlook reply" | Uses sending-emails-with-outlook to build the HTML body with correct paragraph spacing. |

## Verification

The skills live under `skills/<name>/SKILL.md` on branch main. Fetch one directly to review its frontmatter and instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/clhbid/agent-context/main/skills/issue-tracker/SKILL.md
```

After install, list what is installed and where it came from:

```bash
npx skills list
```

All 10 indexed listings ship a matching directory in the tree (afk-loop, cycle-review, domain-docs, email-to-issue, house-rules, issue-tracker, open-pr, review-walkthrough, sending-emails-with-outlook, writing-lean).

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| issue-tracker | Pass | Pass | Warn |
| afk-loop | Pass | Pass | Warn |
| cycle-review | Pass | Pass | Warn |
| open-pr | Pass | Pass | Warn |
| writing-lean | Pass | Pass | Pass |
| house-rules | Pass | Pass | Pass |
| email-to-issue | Pass | Pass | Warn |
| review-walkthrough | Warn | Pass | Warn |
| sending-emails-with-outlook | Warn | Pass | Warn |
| domain-docs | Pass | Pass | Warn |

No listing carries a Fail, but eight carry a Warn on Snyk and two (review-walkthrough, sending-emails-with-outlook) also carry a Warn on the Gen Agent Trust Hub. The repo has 0 stars and no LICENSE file, so review each skill's Snyk page before relying on it in production.

## Limitations

- Snapshot data, verified 2026-11-29: 8,372 combined installs across 10 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-11-25. Counts drift over time.
- The repo has no LICENSE file, so there is no stated grant to reuse or redistribute the skill text; treat it as rights-reserved rather than open source.
- The set is a private clhbid workflow pack: house-rules, cycle-review and the board GraphQL recipes reference the clhbid delivery board and the Microsoft 365 connector, so several skills only make sense inside a clhbid setup.
- email-to-issue and review-walkthrough set disable-model-invocation and are meant to be run by slash command (/email-to-issue, /review-walkthrough <PR>), not triggered by the model.
- With 0 stars this is an unvetted early-stage repo, so treat the install counts as index adoption rather than a mature, widely reviewed suite.

## Related

- [19 Matt Pocock TypeScript Skills for Hermes Agent](/hermes/skills/catalog/mattpocock-skills-setup)
- [github-code-review - Setup Guide](/hermes/skills/catalog/github-code-review-setup)
- [Git PR Reviewer - Automated PR review checklist](/hermes/skills/catalog/git-pr-reviewer-setup)
- [gh-issue-sync - Local Markdown GitHub Issues Sync](/hermes/skills/catalog/gh-issue-sync-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read a skill's SKILL.md before installing; the curl path above gives you the whole skill to review.
- Install with --global so the skills survive across repos in a container, and always pass --global on npx skills update too.
- Install mattpocock/skills alongside: issue-tracker supplies the vocabulary those skills expect, so the pair is meant to work together.
- email-to-issue and review-walkthrough are slash-command skills; invoke them with /email-to-issue and /review-walkthrough <PR> rather than asking the model to run them.
- Everything here is meant to be installed, not copied: files that must live in a repo belong in that repo's AGENTS.md instead.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*