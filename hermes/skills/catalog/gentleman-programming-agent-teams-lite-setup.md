---
title: "Agent Teams Lite - Spec-Driven Development Skills Setup"
description: "gentleman-programming/agent-teams-lite: 1.4K combined installs across 15 listings; Spec-Driven Development with an orchestrator and 9 sub-agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/gentleman-programming-agent-teams-lite-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "spec-driven development", "sub-agents", "orchestration"]
---

# Agent Teams Lite - Setup Guide

**Source:** [gentleman-programming/agent-teams-lite](https://www.skills.sh/gentleman-programming/agent-teams-lite) via skills.sh - 1.4K combined installs across 15 indexed listings; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 1,241 stars, MIT license, `main` branch, archived repository, last pushed 2026-03-26, one skill per top-level folder (`skills/<name>/SKILL.md` plus a shared `_shared` conventions folder), 62 files.
**Category:** Spec-driven development (SDD) workflow with sub-agents - proposal, specs, design, tasks, implementation, verification and archiving.
**Quality Tier:** 🟡 Yellow. 15 of 15 sampled skills, 3 scanners each: 43 Pass, 2 Warn, 0 Fail.

gentleman-programming/agent-teams-lite is a zero-dependency, pure-Markdown Spec-Driven Development (SDD) workflow: a single orchestrator plus nine specialized sub-agents that carry a change from proposal through specs, design, task breakdown, implementation, verification and archiving. Supporting skills cover the skill registry, adversarial review, pull requests, issue creation, skill authoring and Go testing. It works with Claude Code, OpenCode, Cursor, Gemini CLI, Codex, VS Code Copilot, Antigravity and Windsurf, and the repository ships example configs for most of them.

The repository is archived and deprecated in favor of gentle-ai, which bundles the same skills and orchestration into a single Go installer with automatic updates and Engram persistent memory. The skills remain installable and readable as a reference for the SDD pattern.

## Installation

The repository README carries no `npx skills add` command; it now points users at the gentle-ai installer. The skills.sh listing command is:

```bash
npx skills add gentleman-programming/agent-teams-lite
```

The README's own migration path installs the successor tool, which bundles the same skills and orchestration:

```bash
brew install gentleman-programming/tap/gentle-ai
gentle-ai install
```

The tree also ships `scripts/install.sh` and `scripts/setup.sh`, but the current README does not document them, and the repository is archived with no further updates planned.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| sdd-design | 142 | Create the technical design document with architecture decisions and approach for a change. |
| sdd-spec | 133 | Write delta specifications with requirements and Given/When/Then scenarios. |
| sdd-init | 124 | Initialize Spec-Driven Development context in a project, detecting the stack and bootstrapping persistence. |
| sdd-tasks | 123 | Break a change down into an implementation task checklist. |
| sdd-verify | 120 | Validate that implementation matches specs, design and tasks. |
| sdd-propose | 119 | Create a change proposal with intent, scope and approach. |
| sdd-apply | 118 | Implement tasks from the change, writing code that follows the specs and design. |
| sdd-explore | 113 | Explore and investigate ideas before committing to a change. |
| sdd-archive | 109 | Sync delta specs to main specs and archive a completed change. |
| skill-registry | 58 | Build a registry of compact rules that delegators inject into sub-agent prompts. |
| judgment-day | 53 | Run a parallel adversarial review with two blind judge sub-agents. |
| branch-pr | 41 | Open a pull request following the issue-first enforcement workflow. |
| issue-creation | 37 | Create a GitHub issue following the issue-first enforcement workflow. |
| skill-creator | 36 | Create new agent skills following the Agent Skills spec. |
| go-testing | 25 | Apply Go testing patterns, including Bubbletea TUI testing. |

No indexed listings fall below the cutoff; all 15 appear above.

## Why This Matters for Hermes Agents

For builders who want multi-agent structure without a framework, this repository is a clean reference: nine small, single-purpose skills bound together by a coordinator, each with a word budget and a persistence contract. A Hermes agent can borrow the phase discipline (propose, specify, design, task out, implement, verify, archive) without adopting the whole stack. The skill-registry idea (pre-digested compact rules injected into sub-agent prompts) is a concrete pattern for keeping delegated context small and predictable.

The suite is also a cautionary artifact: it is archived, and the maintainer moved to a compiled installer, so treat it as reference code rather than an actively maintained dependency. The Go testing and PR/issue skills remain useful standalone.

## Usage

| You say | What happens |
|---|---|
| "Initialize SDD in this repo" | Loads sdd-init, detects the stack and conventions, and bootstraps the persistence backend. |
| "Write a proposal for adding dark mode" | Loads sdd-propose and drafts a proposal with intent, scope, approach and success criteria. |
| "Break this change into tasks" | Loads sdd-tasks and produces a phase-by-phase implementation checklist. |
| "Implement the design" | Loads sdd-apply and writes code that follows the specs and design, marking tasks complete. |
| "Verify my change matches the spec" | Loads sdd-verify and checks the implementation against specs, design and tasks. |
| "Run judgment day on my PR" | Loads judgment-day and launches two blind reviewers in parallel, then fixes and re-reviews. |
| "Update the skill registry" | Loads skill-registry and writes .atl/skill-registry.md with compact rules per skill. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Gentleman-Programming/agent-teams-lite/main/skills/sdd-design/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/Gentleman-Programming/agent-teams-lite/main/skills/sdd-init/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| sdd-design | Pass | Pass | Pass |
| sdd-spec | Pass | Pass | Pass |
| sdd-init | Pass | Pass | Pass |
| sdd-tasks | Pass | Pass | Pass |
| sdd-verify | Pass | Pass | Pass |
| sdd-propose | Pass | Pass | Pass |
| sdd-apply | Pass | Pass | Pass |
| sdd-explore | Pass | Pass | Pass |
| sdd-archive | Pass | Pass | Pass |
| skill-registry | Pass | Pass | Pass |
| judgment-day | Pass | Pass | Pass |
| branch-pr | Pass | Pass | Warn |
| issue-creation | Pass | Pass | Warn |
| skill-creator | Pass | Pass | Pass |
| go-testing | Pass | Pass | Pass |

The sample covers all 15 indexed listings, with 43 Pass, 2 Warn and 0 Fail across the three scanners. The two Warn cells sit on branch-pr and issue-creation under Snyk.

## Limitations

- Snapshot data, verified 2026-12-24: 1,351 combined installs across 15 indexed listings; 1,241 GitHub stars; MIT; last pushed 2026-03-26. Counts drift over time.
- The repository is archived and deprecated in favor of gentle-ai; no new features or bug fixes land here.
- The README carries no skills CLI install command; the documented path is the gentle-ai installer.
- Several skills (sdd-design, sdd-spec, sdd-propose, sdd-apply, sdd-archive, skill-registry, judgment-day) have no one-line frontmatter description, so their Use For cells above come from each skill's own SKILL.md body.

## Related

- [Claude Night Market - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/athola-claude-night-market-setup)
- [GSD Core - Spec-Driven Development Workflow Skills](/hermes/skills/catalog/gsd-core-setup)
- [Loom Agent Orchestrator - Rust Swarm of Claude Code Agents](/hermes/skills/catalog/loom-agent-orchestrator-setup)
- [NextStage Skills - Spec-Driven Development Suite Setup](/hermes/skills/catalog/nextstage-brasil-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Treat this as a reference for the SDD pattern, not a dependency: it is archived and its successor bundles the same workflow.
- Read the size budgets in each skill (proposal under 400 words, spec under 650, design under 800) before delegating so sub-agent output stays small.
- Run the nine sdd-* phases in order: design after specs, tasks after design.
- Inject the registry's compact rules into sub-agent prompts instead of sending full SKILL.md files.
- Install one skill at a time with `--skill <name>` to keep the agent's skill list short.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
