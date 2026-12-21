---
title: "Agent Skills Kit - Coding Agent Workflow Setup"
description: "devarfeen/agent-skills-kit: 1.8K combined installs across 34 listings; a coding-agent workflow kit from discovery through shipping."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/devarfeen-agent-skills-kit-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "workflow", "tdd", "code review", "shipping"]
---

# Agent Skills Kit - Setup Guide

**Source:** [devarfeen/agent-skills-kit](https://www.skills.sh/devarfeen/agent-skills-kit) via skills.sh - 1.8K combined installs across 34 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 2 stars, MIT license, `main` branch, last pushed 2026-11-06, one folder per skill under `skills/` following the Agent Skills spec (419 files).
**Category:** Coding agent workflow
**Quality Tier:** 🟠 Orange. 20 of 34 sampled skills, 3 scanners each: 42 Pass, 11 Warn, 7 Fail.

Agent Skills Kit is a collection of small, single-purpose skills that walk a coding agent through a full software delivery loop: understand the project, clarify the request, plan, split into tickets, implement with tests, verify, and ship. Each skill is self-contained and installable on its own, and the kit is designed for workspaces that hold several projects and Git repositories at once.

The kit supports six CLI coding tools (Codex, Claude, Antigravity, Cursor, Opencode, Copilot) and routes each task through named skills such as `/ask-kit` for choosing the next step and `/factory` for inspecting where a spec or PR stands. Skills set `disable-model-invocation: true`, so most wait for an explicit `/skill-name` call rather than auto-triggering.

## Installation

Install a single skill by name:

```bash
npx skills add devarfeen/agent-skills-kit -g --skill ask-kit
```

Or install the whole collection globally:

```bash
npx skills add devarfeen/agent-skills-kit -g
```

Keep `-g` for a user-level install (normally `~/.agents/skills/`) or omit it for the current project only. Avoid `--all` and long `--agent` lists; use `--skill '*'` to select every skill. Update an installed skill with:

```bash
npx skills update <skill-name>
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| agents-md | 135 | Generate a workspace-root AGENTS.md and rules from a .code-workspace file. |
| feature-discovery | 116 | Trace how a named feature, module or workflow works; read-only. |
| release-notes | 109 | Write PM-friendly release notes or changelogs from git commits. |
| feature-prompt | 107 | Turn a rough idea into a small prompt for planning. |
| commit-push-pr | 107 | Ship issue work as a pull request with a structured commit and Closes #N. |
| commit-push-close | 103 | Commit, push and close an issue with how-to-test steps. |
| orchestrate-herdr | 95 | Dispatch spec sub-issues to local worker tabs and monitor to done. |
| integration-contract | 78 | Build a spec or PRD cross-project contract, or run its smoke gate. |
| port-feature | 77 | Port or migrate a feature from a reference implementation into a target stack. |
| tdd-loop | 71 | Run a test-first red-green loop for changes, refactors and legacy code. |
| pixel-audit | 71 | Audit one page for visual conformance against Figma or reference screens. |
| design-system | 70 | Turn a design source into tokens, a UI library and an AGENTS.md rule. |
| polish-batch | 67 | Collect and dispatch a bounded batch of cosmetic fixes. |
| staging-fix | 55 | Fix a staging bug locally with a test and an auto-merge PR to staging. |
| pr-feedback | 54 | Address reviewer comments on an open PR and ship via commit-push-pr. |
| factory | 50 | Show where a spec, ticket or PR stands in the factory workflow. |

The remaining 18 indexed listings range from 4 to 49 installs.

## Why This Matters for Hermes Agents

This kit is a worked example of decomposing an agent workflow into a skill per stage, with explicit handoffs between them. Instead of one giant prompt, it gives an agent a routing skill (`/ask-kit`), a state inspector (`/factory`), and discrete skills for discovery, planning, implementation, verification and shipping.

The multi-repo emphasis is worth copying. Workspace setup via agents-md, plus the PROJECT-CODE convention and integration-contract for cross-project changes, address the case where one feature spans several codebases and Git histories. A single-repo agent rarely needs that; a multi-repo shop does.

The verification skills are the strongest part. tdd-loop enforces test-first proof, agentic-qa exercises acceptance criteria against the running app and records evidence, and pixel-audit checks visual conformance. Together they make "done" measurable rather than asserted.

## Usage

| You say | What happens |
|---|---|
| "Which skill should I use for this?" | ask-kit names one skill and explains what it needs; it never runs it. |
| "Trace the invite-user workflow across ADMIN-WEB and API-SERVICE" | feature-discovery explains how the code works and cites each claim. |
| "Fix this bug test-first" | tdd-loop runs the reuse-first, test-first loop. |
| "QA PR 87 like a tester would" | agentic-qa exercises acceptance criteria in the live app and records evidence. |
| "I am done with #418, ship it" | commit-push-close commits, pushes and closes the issue with a QA handoff. |
| "Staging is broken since this morning" | staging-fix reproduces locally with a test and opens an auto-merge PR to staging. |
| "Generate release notes for this week" | release-notes writes notes and QA steps from the actual diffs. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/devarfeen/agent-skills-kit/main/skills/agents-md/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/devarfeen/agent-skills-kit/main/skills/factory/SKILL.md | head -12
```

After install, run `npx skills list -g` to confirm the skills registered, then call `/ask-kit` inside the agent to verify routing. The repo's own validator is `bash tools/validate.sh`, but that targets the repository, not your install.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| agents-md | Pass | Pass | Warn |
| feature-discovery | Pass | Pass | Warn |
| release-notes | Pass | Pass | Warn |
| feature-prompt | Pass | Pass | Warn |
| commit-push-pr | Pass | Pass | Fail |
| commit-push-close | Pass | Pass | Fail |
| orchestrate-herdr | Pass | Pass | Warn |
| integration-contract | Pass | Pass | Warn |
| port-feature | Pass | Pass | Pass |
| tdd-loop | Pass | Pass | Fail |
| pixel-audit | Pass | Pass | Fail |
| design-system | Pass | Pass | Warn |
| polish-batch | Pass | Pass | Warn |
| staging-fix | Pass | Pass | Warn |
| pr-feedback | Pass | Pass | Warn |
| factory | Pass | Pass | Fail |
| writing-kit-skills | Pass | Pass | Pass |
| using-git-worktrees | Pass | Pass | Fail |
| agentic-qa | Pass | Pass | Fail |
| ci-loop | Pass | Pass | Warn |

The sample covers 20 of 34 indexed listings. All 20 pass the Gen Agent Trust Hub and Socket; the risk sits in the Snyk column, with 7 Fail and 11 Warn cells. The Fail rows cluster on shipping and QA skills (commit-push-pr, commit-push-close, tdd-loop, pixel-audit, factory, using-git-worktrees, agentic-qa), so review those before wiring them into an automated pipeline.

## Limitations

- Snapshot data, verified 2026-12-21: 1,841 combined installs across 34 indexed listings; 2 GitHub stars; MIT license; last pushed 2026-11-06. Counts drift over time.
- The kit targets Codex, Claude, Antigravity, Cursor, Opencode and Copilot only; other runtimes read AGENTS.md but are not officially supported.
- Most skills set `disable-model-invocation: true`, so they only run on an explicit `/skill-name` call rather than auto-triggering.
- Workflows that delegate to worker agents (orchestrate-herdr, orchestrate-t3, factory run) depend on external tools such as herdr or the T3 Code MCP server, which are separate installs.
- The install index (34 listings) outruns the README's main table; several helper skills are documented only in the SKILL DESCRIPTIONS or the tree, so read the individual SKILL.md for anything beyond the core loop.

## Related

- [Better Web UI - Frontend Design Skills Setup Guide](/hermes/skills/catalog/aladicf-better-web-ui-setup)
- [Oldwinter Skills - Personal Agent Skills and Loop Kit Setup](/hermes/skills/catalog/oldwinter-skills-setup)
- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [Fandhe Agent CLI Skills - Commit and PR Workflows](/hermes/skills/catalog/fandhe-agent-cli-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with ask-kit to route a task, and use factory to inspect an existing spec, ticket or PR before running more skills.
- Install groups, not everything: `/factory run` needs the build, ship and staging-promotion groups plus factory-workflow.
- Use `--skill '*'` to select every skill instead of passing `--all` or a long `--agent` list.
- Read CHANGELOG.md before updating; it records migration notes such as the CONTEXT.md to GLOSSARY.md rename.
- For a workspace with several repos, run agents-md from the `.code-workspace` root once, then keep project codes consistent across skills.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
