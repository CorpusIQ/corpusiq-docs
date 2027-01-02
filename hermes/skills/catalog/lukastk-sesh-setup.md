---
title: "Sesh - Multi-Machine Agent Session and Ticket Setup"
description: "lukastk/sesh: 0.6K combined installs across 2 listings; a Go CLI and daemon for multi-machine coding-agent threads, tmux orchestration and tickets."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/lukastk-sesh-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "terminal", "tmux", "session management"]
---

# Sesh - Setup Guide

**Source:** [lukastk/sesh](https://www.skills.sh/lukastk/sesh) via skills.sh - 0.6K combined installs across 2 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-12-30, a Go module (`go.mod`, binary under `cmd/sesh/`) with skills under `skills/<name>/SKILL.md`, 697 files.
**Category:** Terminal and session management (multi-machine agent threads, tmux, tickets)
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 1 Warn, 1 Fail.

lukastk/sesh is a single Go binary plus a per-machine daemon that manages coding-agent threads across machines, orchestrates tmux, and tracks tickets behind a TUI. The v2 rewrite ships two indexed skills: sesh-cli for the CLI and TUI, and do-tickets for the ticket loop.

The repository has no root README; AGENTS.md is the operating guide. Install instructions are not documented in-repo, so the skills.sh listing is the primary install path.

## Installation

Install the skills.sh listing with the skills CLI:

```bash
npx skills add lukastk/sesh
```

The repository carries no `npx skills add` command and no root README; it is a Go module whose binary lives under `cmd/sesh/`. The two skills install as folders under `skills/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| sesh-cli | 358 | Use the sesh CLI and TUI to list, find, enter, resume, create, tag, archive, rename, delegate and inspect agent threads across machines. |
| do-tickets | 274 | Handle assigned work tickets: find your tickets, read a prompt, and update status through the sesh ticket loop. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Agents that spawn many threads or run across machines lose track of what is live, what is idle, and what was archived. Sesh gives a Hermes agent one CLI to enumerate threads, find which machine owns one, and resume or delegate work instead of guessing.

Cross-machine thread state, the mycockpit tmux cockpit, and ticket routing are all first-class, so an agent can hand work to a sibling thread and verify identity with `sesh whoami` rather than trusting inherited environment state.

Because the tool is built around loud errors, explicit targets and machine-readable `--json` output, it suits agents that need deterministic answers rather than heuristic guesses.

## Usage

| You say | What happens |
|---|---|
| "List all my threads across machines" | Loads sesh-cli and runs sesh thread list --all-machines --json. |
| "Which machine owns thread 12abc" | Loads sesh-cli and runs sesh thread find 12abc from the mesh cache. |
| "Resume my last thread" | Loads sesh-cli and enters or resumes the matching thread. |
| "Send a follow-up to thread 12abc" | Loads sesh-cli and runs sesh thread send with the request text and a timeout. |
| "What are my assigned tickets?" | Loads do-tickets and lists current tickets with their prompts. |
| "Mark ticket 7 done" | Loads do-tickets and updates the ticket status with a note and commit SHA. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/lukastk/sesh/main/skills/sesh-cli/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/lukastk/sesh/main/skills/do-tickets/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| sesh-cli | Pass | Pass | Fail |
| do-tickets | Pass | Pass | Warn |

The sample covers both indexed listings with 4 Pass, 1 Warn and 1 Fail. The single Fail sits in sesh-cli (Snyk), and do-tickets carries a Snyk Warn.

## Limitations

- Snapshot data, verified 2027-01-02: 632 combined installs across 2 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-12-30. Counts drift over time.
- The repository has no root README and no in-repo install instructions; the skills.sh listing is the documented install path.
- No LICENSE file is present, so treat the source as unreviewed for redistribution until one is added.
- It is a low-install, single-maintainer tool; the v2 rewrite is described as shipping on six machines, so expect rapid changes.
- Some commands mutate real work (stop, delete, archive); the skills document explicit-target and confirmation rules.
- Installing the skills does not install the sesh binary itself, which is a Go module.

## Related

- [Smux - tmux Setup for AI Agent Terminal Automation](/hermes/skills/catalog/shawnpana-smux-setup)
- [CMUX Skills - Agent Terminal Multiplexer Setup](/hermes/skills/catalog/cmux-skills-setup)
- [Herdr Skills - Terminal Workspace Orchestration Setup](/hermes/skills/catalog/herdr-skills-setup)
- [agent-sessions - macOS Agent Session Browser Setup](/hermes/skills/catalog/agent-sessions-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Verify yourself with `sesh whoami` before any self-action; inherited environment is a hint, not identity.
- Name explicit targets in scripts; stop and delete require a nonempty `--id`.
- Prefer `sesh help-tree` and per-command `--help` to guessing, and use `--json` for scripts.
- Archive a schedule you are finished with instead of leaving it paused.
- Never create a ticket unless the owner explicitly asked; steer sub-threads with thread send instead.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
