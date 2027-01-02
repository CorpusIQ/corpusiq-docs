---
title: "ystack - Daily Agent Skills Suite Setup"
description: "yonnock/ystack: 4.0K combined installs across 47 listings; daily agent skills for tests, research, macOS messaging and T3-style optimization prompts."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/yonnock-ystack-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "code review", "test pruning", "macos", "prompt engineering"]
---

# ystack - Setup Guide

**Source:** [yonnock/ystack](https://www.skills.sh/yonnock/ystack) via skills.sh - 4.0K combined installs across 47 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2027-01-01, one skill per `skills/<name>/SKILL.md` folder (some with scripts, references or agent manifests), 83 files.
**Category:** Personal agent productivity and engineering workflow skills (thinking, code review, test pruning, macOS messaging, T3 optimization hunts)
**Quality Tier:** 🟠 Orange. 20 of 47 sampled skills, 3 scanners each: 43 Pass, 14 Warn, 3 Fail.

yonnock/ystack is a personal collection of agent skills the author wrote and uses every day, built for Claude Code, Codex and any agent that reads the Agent Skills format. The indexed listings span thinking aids (unknown-unknowns, extrapolate-knowledge, double-check-fact-check), engineering workflow (test-audit, pr-merge-prompt, hill-climb-prompt-maker, nh-overhaul), eight Theo-style T3 optimization hunts (the theo-* skills), agent team tooling (swarm, orchestrator, mega-orchestrator), frontend QA (responsive-screenshots, motion-qa, canvas-animation) and macOS messaging (apple-mail-client, imessage, whatsapp-search, audio-transcriber).

The README also documents an optional T3 Code workflow and a full installer (`install.sh`) that pulls in third-party skills alongside ystack. Several macOS skills read local app data, so they only work on a Mac.

## Installation

Install every skill globally, or pick single skills by name:

```bash
npx skills add yonnock/ystack --global --skill '*'
npx skills add yonnock/ystack --skill unknown-unknowns test-audit
```

List skills before choosing with `npx skills add yonnock/ystack --list`, and update later with `npx skills update --global`. The optional `install.sh` installs ystack plus the third-party skills the author uses (`curl -fsSL https://raw.githubusercontent.com/yonnock/ystack/main/install.sh | bash`); run `./install.sh --own-only` to skip the third-party set.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| test-audit | 130 | Audit a codebase for low-value or duplicative tests and prune them without losing coverage. |
| responsive-screenshots | 130 | Screenshot every view across six device sizes and report horizontal overflow. |
| whatsapp-search | 126 | Search the local WhatsApp message history and chats. |
| unknown-unknowns | 126 | Surface surprising blind spots outside your frame that would change a decision, with evidence. |
| audio-transcriber | 122 | Transcribe audio files, voice notes and recordings locally with Whisper. |
| apple-mail-client | 122 | Inspect, search, read and organize Apple Mail, then draft, reply, forward and send. |
| clipboard-copy | 118 | Copy text to the system clipboard. |
| canvas-animation | 118 | Build interactive canvas animations for React and Next.js sites. |
| double-check-fact-check | 114 | Verify claims against primary sources and empirical checks. |
| creating-team-skills | 114 | Turn a non-obvious solution or workflow into a reusable skill for the team. |
| hill-climb-prompt-maker | 111 | Write optimization-loop prompts with baselines, verifiers and stopping rules. |
| extrapolate-knowledge | 111 | Synthesize the larger model or question behind what you know and what follows. |
| fix-docker-dependencies | 108 | Diagnose and fix Module not found errors from stale Docker dependency caches; no longer in the current tree. |
| imessage | 106 | Search and send iMessages, texts and SMS. |
| swarm | 104 | Split one task over several parallel delegates, check results and write one report. |
| pr-merge-prompt | 102 | Turn a PR list into a context-grounded prompt for a sequential review and merge loop. |
| orwell-writing-rules | 102 | Apply Orwell's rules to prose, docs, comments and commit messages. |
| optimizing-form-accessibility | 102 | Improve keyboard navigation and focus handling in forms. |
| nh-overhaul | 102 | Prepare a large change in three stages: report, decision deck and work-plan. |

The remaining 28 indexed listings range from 2 to 95 installs.

## Why This Matters for Hermes Agents

Most of these skills encode workflow discipline that agents otherwise improvise badly: pruning tests without dropping coverage, reviewing a stack of PRs in the right order, or writing an optimization prompt with a baseline and a stopping rule instead of an open-ended "make it faster" instruction. A Hermes agent can pick one per job rather than carrying a long system prompt.

The thinking and QA skills are the highest-leverage set for builders. unknown-unknowns and extrapolate-knowledge force the agent to step outside the user's frame and check what would change the decision, while double-check-fact-check and test-audit add verification before a claim or a commit.

The macOS skills are genuinely useful for desktop workflows, but they read local app data and only work on a Mac; a Linux worker should not expect them to run. The eight theo-* hunts are tuned for T3 Code, so they are most useful in that setup.

## Usage

| You say | What happens |
|---|---|
| "What am I missing before I ship this?" | Loads unknown-unknowns and hunts for blind spots with evidence. |
| "Audit my test suite and cut the bloat" | Loads test-audit and prunes low-value tests while keeping coverage. |
| "Review and merge these five PRs in order" | Loads pr-merge-prompt and writes a sequential merge-loop prompt. |
| "Copy this to my clipboard" | Loads clipboard-copy and pushes the text to the system clipboard. |
| "Search my WhatsApp for what Sam said" | Loads whatsapp-search and finds the local message history. |
| "Fix my Docker build after I swapped a dependency" | Loads fix-docker-dependencies and clears the stale module cache. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/yonnock/ystack/main/skills/test-audit/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/yonnock/ystack/main/skills/apple-mail-client/SKILL.md | head -8
```

After installing, confirm the skill appears in the agent's skills directory and read its SKILL.md frontmatter for trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| test-audit | Pass | Pass | Warn |
| responsive-screenshots | Pass | Pass | Warn |
| whatsapp-search | Pass | Pass | Warn |
| unknown-unknowns | Pass | Pass | Warn |
| audio-transcriber | Pass | Pass | Warn |
| apple-mail-client | Pass | Pass | Warn |
| clipboard-copy | Pass | Pass | Pass |
| canvas-animation | Pass | Pass | Pass |
| double-check-fact-check | Pass | Pass | Warn |
| creating-team-skills | Pass | Pass | Fail |
| hill-climb-prompt-maker | Pass | Pass | Warn |
| extrapolate-knowledge | Pass | Pass | Warn |
| fix-docker-dependencies | Pass | Pass | Warn |
| imessage | Pass | Pass | Fail |
| swarm | Pass | Pass | Warn |
| pr-merge-prompt | Pass | Pass | Warn |
| orwell-writing-rules | Pass | Pass | Pass |
| optimizing-form-accessibility | Pass | Pass | Warn |
| nh-overhaul | Pass | Pass | Warn |
| theo-write-hunt-prompt | Pass | Pass | Fail |

The sample covers 20 of 47 indexed listings, with 43 Pass, 14 Warn and 3 Fail across the three scanners. The three Fail cells land in creating-team-skills, imessage and theo-write-hunt-prompt (all Snyk). The other 27 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2027-01-01: 3,990 combined installs across 47 indexed listings; 0 GitHub stars; MIT; last pushed 2027-01-01. Counts drift over time.
- Seven indexed listings (fix-docker-dependencies, resource-efficiency, stacked-pr-generic, ui-before-after, stacked-pr, theo-triage-issues-and-prs and bugzentrale) carry install counts but have no matching directory in the current tree; fix-docker-dependencies, resource-efficiency and stacked-pr-generic were removed in a commit on 2027-01-01.
- The macOS skills (apple-mail-client, imessage, whatsapp-search, clipboard-copy and audio-transcriber) read local app data and only run on a Mac.
- The eight theo-* hunt skills assume T3 Code; without it their value drops sharply.
- The repository is public; the README warns not to contribute secrets, personal data, internal names or private URLs.

## Related

- [Yichen Skills - WeChat, Transcription and Archive Suite](/hermes/skills/catalog/mcncarl-yichen-skills-setup)
- [Dachent Skills - Cross-Agent Office and Design Setup](/hermes/skills/catalog/dachent-skills-setup)
- [Agent Stuff - Personal Claude and Cursor Skills Setup](/hermes/skills/catalog/nweii-agent-stuff-setup)
- [Arjun Mahishi Dotfiles - Agent Skills and CLI Setup](/hermes/skills/catalog/arjunmahishi-dotfiles-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>`; a short skill list loads faster and routes more reliably.
- Review the permissions first: agents can push to a topic branch and open PRs, so remove anything you want to grant case by case.
- Run test-audit as a gate before adding tests in bulk, not after.
- Skip the theo-* hunts unless you run T3 Code; the other skills work in any Agent Skills client.
- Keep the macOS skills off non-Mac workers and on the machine that owns the local app data.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
