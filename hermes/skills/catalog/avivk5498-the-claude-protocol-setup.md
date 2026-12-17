---
title: "The Claude Protocol - Multi-Agent Orchestration Setup"
description: "avivk5498/the-claude-protocol: 0.3K combined installs across 2 listings; Claude Code multi-agent orchestration with Beads tracking."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/avivk5498-the-claude-protocol-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "orchestration", "beads", "claude code", "worktrees"]
---

# The Claude Protocol - Setup Guide

**Source:** [avivk5498/the-claude-protocol](https://www.skills.sh/avivk5498/the-claude-protocol) via skills.sh - 0.3K combined installs across 2 indexed listings; first seen Dec 17, 2026 (morning sweep)
**GitHub:** 348 stars, MIT license, `main` branch, last pushed 2026-02-06, skills under `skills/` and `.claude/skills/`, plus hook scripts and agent templates under `templates/`.
**Category:** Multi-agent orchestration / Claude Code workflow
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 2 Fail.

The Claude Protocol is an enforcement-first orchestration layer for Claude Code. An orchestrator plans and delegates, supervisors execute in isolated git worktrees, and Beads (git-native tickets) track every task, epic and dependency inside the repository. The README's framing: every agent tracked, every decision logged, nothing gets lost.

It works by installing 13 hooks across five lifecycle events that block bad actions instead of warning: the orchestrator cannot edit code on main, supervisors cannot skip beads, epics cannot close with open children, and commits cannot use `--no-verify`. One bead equals one unit of work equals one worktree equals one PR. An optional Beads Kanban UI tracks epics and dependencies from the browser.

## Installation

Install the skill with the README's command (macOS and Linux):

```bash
npx skills add AvivK5498/The-Claude-Protocol
```

Or install the npm package:

```bash
npm install -g beads-orchestration
```

Then, in a Claude Code session:

```bash
/create-beads-orchestration
```

The skill walks through setup, scans the tech stack and creates supervisors. Requirements from the README: Claude Code with hooks support, Node.js (for npx), Python 3 (for the bootstrap), and the beads CLI, which is installed automatically. For the external-provider variant (read-only agents run through Codex or Gemini), run `/create-beads-orchestration --external-providers`; it needs the Codex CLI, optionally the Gemini CLI, and uv.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| create-beads-orchestration | 262 | Bootstrap lean multi-agent orchestration with beads task tracking and worktree-isolated supervisors. |
| subagents-discipline | 1 | Enforce verification-first development at the start of any implementation task. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Long coding tasks fail in predictable ways: an agent edits main, commits without a PR, loses context between sessions, or redoes investigation that was already done. The Claude Protocol turns those conventions into hooks that refuse the action, and it keeps state in git-native beads so a task can be picked up three sessions later.

The isolation model is the strongest part: each bead gets its own `.worktrees/bd-{BEAD_ID}/` worktree, dependencies between epic children stop out-of-order dispatch, and every supervisor dispatch prompt is auto-logged as a bead comment. The project also ships a recall script so learned conventions stay searchable.

For Hermes agents the mechanism is portable in principle (a task tracker plus worktree isolation plus enforcement hooks), but the shipped hooks and slash command target Claude Code's `.claude/` layout and settings file, so treat it as a reference design or a Claude Code companion rather than a drop-in skill.

## Usage

| You say | What happens |
|---|---|
| `/create-beads-orchestration` | Runs the setup flow: scans the tech stack, installs hooks, creates supervisors and the beads database. |
| "Create a bead for this bug fix" | Opens a tracked task; the orchestrator delegates implementation to a supervisor in a dedicated worktree. |
| "Make this an epic across the API and the frontend" | Creates an epic with child beads and enforced dependency order, each child in its own worktree. |
| `bd comment BD-001 "LEARNED: ..."` | Records a convention or gotcha in the bead's knowledge history. |
| `.beads/memory/recall.sh "concurrency"` | Searches the project knowledge base captured from earlier sessions. |
| "This is a quick fix" | Prompts for approval on a feature branch for tiny edits; the hook still blocks edits on main. |
| `/create-beads-orchestration --external-providers` | Adds external providers so read-only agents can run through Codex or Gemini. |

## Verification

Review the two SKILL.md files on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/AvivK5498/The-Claude-Protocol/main/skills/create-beads-orchestration/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/AvivK5498/The-Claude-Protocol/main/skills/subagents-discipline/SKILL.md | head -20
```

After the bootstrap, inspect what it adds to the repository (`.claude/hooks/`, `.claude/settings.json`, `CLAUDE.md`, `.beads/`) and confirm the CLI is present (`bd --version`).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| create-beads-orchestration | Fail | Warn | Warn |
| subagents-discipline | Fail | None | Pass |

The sample covers 2 of 2 indexed listings. Both skills carry a Fail on the Gen Agent Trust Hub; create-beads-orchestration also carries Warn on Socket and Snyk, while subagents-discipline carries a Snyk Pass and has no Socket verdict published. The hooks execute shell scripts that run on tool events, so read them before enabling.

## Limitations

- Snapshot data, verified 2026-12-17: 263 combined installs across 2 indexed listings; 348 GitHub stars; MIT license; last pushed 2026-02-06. Counts drift over time.
- Built for Claude Code: the slash command, 13 hooks and `.claude/settings.json` layout are Claude Code conventions, and other agent runtimes need adaptation.
- Both listings show a Fail on the Gen Agent Trust Hub; review the hook scripts and the bootstrap before use.
- The setup writes into the repository: `.claude/`, `CLAUDE.md`, `.beads/` and `.worktrees/` are created or modified.
- subagents-discipline has 1 indexed install and no Socket verdict; it is bundled mainly as the protocol's verification-first companion.
- A visual companion, the Beads Kanban UI, is a separate repository and is only auto-detected, not installed.

## Related

- [Alethe Orchestrate - Multi-Agent Orchestration Skill Setup](/hermes/skills/catalog/alethe-orchestrate-skill-setup)
- [OpenRig - Multi-Agent Rig Orchestration Setup](/hermes/skills/catalog/mvschwarz-openrig-setup)
- [Vlad Mocanu Skills - Agent Team and PRD Workflow Setup](/hermes/skills/catalog/vtmocanu-skills-setup)
- [OpenAI Agents Python Skills - Multi-Agent Setup](/hermes/skills/catalog/openai-agents-python-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep one bead per unit of work; the hook that blocks out-of-order epic children depends on it.
- Use `bd comment` for conventions and gotchas; the recall script searches that knowledge base.
- Ask the orchestrator to read the source file before delegating; the protocol treats reading before delegating as a hard rule.
- Review `.claude/hooks/` and `.claude/settings.json` after setup to see exactly which actions are blocked.
- The external-provider mode only covers read-only agents; implementation stays with the Claude supervisors.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
