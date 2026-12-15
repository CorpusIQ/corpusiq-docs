---
title: "JWW Skills - Git, Handoff and Validation Workflow Setup"
description: "Setup guide for justin/jww-skills: 1.9K combined installs across 9 listings; Git workflow, handoff, validation, Swift style and prose skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/justin-jww-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-14"
tags: ["hermes skill", "agent skill", "skill setup", "git workflow", "swift", "handoff", "validation"]
---

# JWW Skills - Git, Handoff and Validation Workflow Setup

**Source:** [justin/jww-skills](https://www.skills.sh/justin/jww-skills) via skills.sh - 1.9K combined installs across 9 indexed listings; first seen December 2026 (Dec 14, 2026 evening sweep)

**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-12-14. Each skill is a self-contained `skills/<name>/SKILL.md` directory, and the repo also ships a `plugin.json` Xcode 27 Agent Plugins manifest plus `scripts/validate-xcode-plugin.py`.

**Category:** Personal agent skills for Git, handoff and validation

**Quality Tier:** 🟡 Yellow. 9 of 9 sampled skills, 3 scanners each: 23 Pass, 4 Warn, 0 Fail.

justin/jww-skills is Justin Williams's personal skills directory for JWW projects. The suite covers the Git and pull-request workflow, repository validation, Swift style, writing style, plan and issue reconciliation, and bounded investigation, plus a handoff skill that writes a canonical file for work spanning sessions. Nine listings are indexed on skills.sh; eight map to directories in the current tree, and the jww-codex-maintenance listing was removed in a September 2026 commit but still carries install counts.

Each skill is a self-contained directory whose runtime instructions live in `SKILL.md`, with optional `agents/openai.yaml` picker metadata and `assets/`. The repo doubles as an Xcode 27 plug-in via `plugin.json`, so Xcode users install from the repo URL and select individual skills after cloning.

## Installation

For Xcode 27, install as an Agent Plugins 1.0 plug-in: open Xcode Settings, then Intelligence, then Plug-ins, choose Add Plug-in, then Add from URL, and enter the repository's Git URL. Select the individual skills to install after Xcode finishes cloning the plug-in.

For other agents, install with the Skills CLI, repeating `-a` per agent (a comma-separated list is rejected):

```bash
npx skills add justin/jww-skills --skill <skill-name> -a claude-code -a codex -a github-copilot --global
```

Skills install to `~/.agents/skills/<skill-name>/` and are wired into each agent's skills directory. Run `npx skills add justin/jww-skills --list` to see supported agents, and `npx skills update` to refresh. For a manual install, copy the skill directory preserving its internal structure, then restart the agent session. The `SKILL.md` file is required; `agents/openai.yaml` and `assets/` provide Codex picker metadata and icons.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| jww-git-workflow | 288 | Apply a detailed Git and pull-request workflow for branches, commits, rebases, pushes and GitHub work. |
| jww-swift-style | 287 | Style Swift code to JWW conventions for application, package, extension and test code. |
| jww-repository-validation | 286 | Select and run proportionate validation after editing code, config, templates, docs or automation. |
| jww-bounded-investigation | 278 | Keep a written evidence ledger and delegate repository-wide searches during multi-file investigation. |
| jww-handoff | 276 | Write and resume a canonical handoff file for work spanning sessions or phases. |
| jww-writing-style | 130 | Draft or revise emails, Slack messages and prose in Justin Williams's direct, conversational voice. |
| jww-plan-maintenance | 112 | Reconcile execution plans with delivered work and archive completed plans. |
| jww-issue-reconciliation | 112 | Reconcile tracked issues with implementation, pull requests and established decisions. |
| jww-codex-maintenance | 85 | Audit and reduce Codex desktop and CLI local-state bloat; removed from the current tree in September 2026. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

This suite encodes one maintainer's working discipline as named skills, so a Hermes agent gets a consistent Git, validation and reconciliation workflow without re-deriving it per task. The strongest pieces are the pairing skills: jww-bounded-investigation keeps an evidence ledger while jww-handoff writes the state file, so an agent can survive context limits and hand work across sessions instead of restarting from scratch.

For builders, the value is the do-not-use boundaries. Each skill states when it applies and when it does not, which keeps the agent from running a heavyweight reconciliation pass on a trivial edit, or from applying Git cleanup to a read-only inspection. jww-repository-validation is the fallback validator that selects proportionate checks when no language-specific skill applies.

jww-codex-maintenance is the one listing to read carefully: it was removed from the repo in September 2026, so it is only available to existing installs, and its read-only-by-default audit posture is the safest way to use it.

## Usage

| You say | What happens |
|---|---|
| "Implement this change on a branch" | jww-git-workflow applies the commit, rebase and pull-request workflow. |
| "Style this Swift code to JWW conventions" | jww-swift-style applies the project's Swift formatting and naming rules. |
| "Validate my changes" | jww-repository-validation picks and runs proportionate checks for the edited files. |
| "Hand this work off for tomorrow" | jww-handoff writes a canonical handoff file for the next session to resume. |
| "Reconcile the plan with what shipped" | jww-plan-maintenance archives completed work and flags outstanding acceptance. |
| "Audit the backlog against the code" | jww-issue-reconciliation matches tracked issues to implementation and decisions. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `main` branch (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/justin/jww-skills/main/skills/jww-git-workflow/SKILL.md
```

Note that jww-codex-maintenance has no counterpart in the current `skills/` tree; the other eight indexed skills all ship a `SKILL.md` directory.

## Security

skills.sh verdicts for sampled skills (verified December 14, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| jww-git-workflow | Pass | Pass | Warn |
| jww-swift-style | Pass | Pass | Pass |
| jww-repository-validation | Pass | Pass | Pass |
| jww-bounded-investigation | Pass | Pass | Pass |
| jww-handoff | Pass | Pass | Pass |
| jww-writing-style | Pass | Pass | Warn |
| jww-plan-maintenance | Pass | Pass | Warn |
| jww-issue-reconciliation | Pass | Pass | Warn |
| jww-codex-maintenance | Pass | Pass | Pass |

The sample covers 9 of 9 indexed listings.

## Limitations

- Snapshot data, verified December 14, 2026: 1,854 combined installs across 9 indexed listings; 0 GitHub stars; MIT; last pushed 2026-12-14. Counts drift over time.
- jww-codex-maintenance carries install counts but has no directory in the current tree; it was removed in a September 2026 commit titled "Remove local-state maintenance skill".
- Snyk warns on jww-git-workflow, jww-writing-style, jww-plan-maintenance and jww-issue-reconciliation; the other five sampled skills are clean across all three scanners.
- Xcode does not run Codex or Claude hooks and prompt wrappers, so jww-handoff remains available only for manual handoffs in Xcode.
- This is a single maintainer's personal directory (0 stars), so treat it as one person's conventions rather than a broadly adopted standard.

## Related

- [Git Gouda - Git Repository Setup and Policy Skills](/hermes/skills/catalog/git-gouda-setup)
- [jwh3times Skills - PR and Session Workflow Setup](/hermes/skills/catalog/jwh3times-skills-setup)
- [Wkentaro Agent Skills - GitHub and Review Workflow Setup](/hermes/skills/catalog/wkentaro-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install jww-handoff alongside jww-bounded-investigation; the two pair as an evidence ledger plus a resumable state file.
- Read each SKILL.md's do-not-use clause before invoking, so a small edit does not trigger a heavyweight workflow.
- For Xcode users, install via the plugin.json plug-in path; for Codex or Claude Code, use the Skills CLI with one `-a` flag per agent.
- The whole skill directory is preserved on install, so any prompts/ and hooks/ a skill ships arrive with it.
- Treat jww-codex-maintenance as audit-only by default and confirm the skill still exists in your install before relying on it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
