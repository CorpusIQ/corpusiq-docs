---
title: "Moshi Skill - Remote Coding Setup"
description: "rjyo/moshi-skill: 2.9K combined installs across 2 listings; Moshi remote-coding host setup plus a Google Play console skill."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rjyo-moshi-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-10"
tags: ["hermes skill", "agent skill", "skill setup", "remote coding", "mosh", "tmux"]
---

# Moshi Skill - Setup Guide

**Source:** [rjyo/moshi-skill](https://www.skills.sh/rjyo/moshi-skill) via skills.sh - 2.9K combined installs across 2 indexed listings; surfaced in the December 10, 2026 sweep

**GitHub:** [rjyo/moshi-skill](https://github.com/rjyo/moshi-skill), 33 stars, no LICENSE file, branch main, last pushed 2026-08-01, not archived. Two skills under skills/<name>/SKILL.md, plus an openai.yaml agent config for moshi-best-practices.

**Category:** Remote coding host setup and multiplexing for agent-driven SSH and Mosh work.

**Quality Tier:** 🟠 Community. 1 Pass, 4 Warn, 1 Fail across 2 sampled skills; the Gen Agent Trust Hub reports Fail on moshi-best-practices, and no LICENSE file is present.

rjyo/moshi-skill is a two-skill repository built around Moshi remote coding. moshi-best-practices covers preparing and verifying a host for remote coding: Easy Pair host setup, SSH or Mosh readiness, non-interactive shell PATH issues, Herdr (preferred) or tmux as the agent multiplexer, MOSHI_CLIENT adaptations, and installing moshi-hook agent hooks for Claude Code, Codex, OpenCode, Grok Build, and other supported agents.

A second listing, play-developer-console, manages Google Play Developer Console metadata, graphics, tracks, reviews, subscriptions, and in-app products through a local play CLI, tied to Moshi Android Play Store work. Both skills ship in skills/<name>/SKILL.md; the repository has no LICENSE file.

## Installation

From a checkout of the repository (the directory may be named skill or moshi-skill):

```bash
npx skills add .
# or, if the checkout directory is named moshi-skill:
npx skills add ./moshi-skill
```

Install the skill from the published repo:

```bash
npx skills add rjyo/moshi-skill
npx skills add rjyo/moshi-skill --skill moshi-best-practices
```

List discoverable skills without installing:

```bash
npx skills add rjyo/moshi-skill --list
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| moshi-best-practices | 2,176 | Prepare or verify a host for Moshi remote coding: Easy Pair setup, SSH or Mosh readiness, Herdr or tmux multiplexing, and moshi-hook agent hooks. |
| play-developer-console | 692 | Manage Google Play Developer Console metadata, graphics, tracks, reviews, subscriptions, and in-app products with the local play CLI. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Remote coding has failure modes local sessions do not: non-interactive shell PATH problems, SSH or Mosh readiness, and multiplexer behavior that assumes an interactive terminal. moshi-best-practices turns those into a checklist an agent runs before pairing, which is more reliable than debugging a broken session after the fact. The skill also settles the tmux-vs-Herdr question by recommending Herdr as the preferred multiplexer while keeping tmux for launcher flows. The MOSHI_CLIENT signal lets shell and multiplexer behavior adapt when the session is agent-driven, which is the kind of small hook that prevents hangs. The second listing, play-developer-console, ties Moshi Android Play Store work to a local play CLI, so store metadata edits happen through the agent's own toolchain. The caveat is the Gen Agent Trust Hub Fail on moshi-best-practices and the missing LICENSE file, so audit before unattended use.

## Usage

| You say | What happens |
|---|---|
| Set up this host for remote coding | moshi-best-practices checks Easy Pair host setup and SSH or Mosh readiness. |
| Which multiplexer should I use? | moshi-best-practices recommends Herdr as the preferred agent multiplexer, keeping tmux for launcher flows. |
| Install agent hooks for Claude Code | moshi-best-practices installs moshi-hook hooks for Claude Code, Codex, OpenCode, and Grok Build. |
| Start a project session rooted here | moshi-best-practices bootstraps a project session at the chosen directory with the moshi DIR launcher. |
| Update my Play Store listing metadata | play-developer-console edits metadata, graphics, tracks, and reviews through the local play CLI. |

## Verification

```bash
ls ~/.claude/skills | grep -E "moshi|play-developer"
curl -sL https://raw.githubusercontent.com/rjyo/moshi-skill/main/skills/moshi-best-practices/SKILL.md | head -12
```

The raw SKILL.md path returns 200 (probed 2026-12-10). After install, confirm the hook and multiplexer behavior by running the moshi-best-practices checklist against a target host.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-10) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| moshi-best-practices | Fail | Warn | Warn |
| play-developer-console | Pass | Warn | Warn |

All 2 sampled listings carry real verdicts (2 of 2 sampled).

## Limitations

- Snapshot data, verified 2026-12-10: 2,868 combined installs across 2 indexed listings; 33 GitHub stars; no LICENSE file; last pushed 2026-08-01. Counts drift over time.
- The Gen Agent Trust Hub reports Fail on moshi-best-practices, and Socket and Snyk report Warn on both listings; review the security pages before production use.
- The repository has no LICENSE file, so the terms for reuse are unspecified.
- play-developer-console's SKILL.md references the author's personal paths (/Users/jyo/...), so the play CLI setup is not portable out of the box.
- Remote coding skills operate on a host over SSH or Mosh, so any failure mode carries host-level impact; review before granting unattended access.

## Related

- [pstack Skills - CLI-Agnostic Community Port Setup](/hermes/skills/catalog/mdsmithaustin-pstack-setup)
- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)
- [OpenShell - Agent Runtime Sandbox Skills Setup](/hermes/skills/catalog/openshell-setup)
- [Continuous Claude - Context Management for Claude Code Setup](/hermes/skills/catalog/parcadei-continuous-claude-v3-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run moshi-best-practices to verify a host before pairing, so SSH or Mosh and PATH issues are caught up front.
- Prefer Herdr as the agent multiplexer and keep tmux only for launcher and recent-project flows.
- Use the packaged moshi DIR launcher to start a project session rooted at a chosen directory.
- Export MOSHI_CLIENT to adapt shell and multiplexer behavior for the agent's non-interactive session.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
