---
title: "Claude Workflow v2 - Universal Agent Skills Setup"
description: "cloudai-x/claude-workflow-v2: 2.7K combined installs across 14 listings; 14 domain skills plus agents, commands and hooks for any software project."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cloudai-x-claude-workflow-v2-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "workflow", "software engineering", "plugin"]
---

# Claude Workflow v2 - Setup Guide

**Source:** [cloudai-x/claude-workflow-v2](https://www.skills.sh/cloudai-x/claude-workflow-v2) via skills.sh - 2.7K combined installs across 14 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 1,426 stars, MIT license, `main` branch, last pushed 2026-10-06, 14 skills at `skills/<name>/SKILL.md` plus 7 specialized agents, 26 slash commands and 14 hook scripts (122 files).
**Category:** Software development workflows / plugin suite
**Quality Tier:** 🟢 Green. 14 of 14 sampled skills, 3 scanners each: 42 Pass, 0 Warn, 0 Fail.

Claude Workflow v2 is a universal Claude Code workflow plugin that ships four layers together: 14 domain skills for on-demand context loading, 7 specialized subagents (orchestrator, code-reviewer, debugger, docs-writer, security-auditor, refactorer, test-architect), 26 slash commands for workflows and output styles, and 14 automation hooks for formatting, security scanning and metrics. The README frames it as a full project starter: a set of mode commands, a git workflow, a verification stack and templates for CLAUDE.md, permissions and MCP servers.

The plugin is built for skills.sh compatibility and claims support for Claude Code, Cursor, Codex, Windsurf, Cline and 35+ other agents via the single `npx skills add` command. Only the skills layer installs through that route; the agents, commands and hooks come with the full plugin install.

## Installation

Install skills only (any agent):

```bash
npx skills add CloudAI-X/claude-workflow-v2
```

For the full plugin with agents, commands and hooks, use the npx installer, which copies everything into `.claude/` and registers the hooks:

```bash
npx install-claude-workflow-v2@latest
```

Alternatively, clone and run Claude Code with the plugin directory, or register the plugin as a marketplace:

```bash
git clone https://github.com/CloudAI-X/claude-workflow-v2.git
claude --plugin-dir ./claude-workflow-v2
```

```bash
claude plugin marketplace add CloudAI-X/claude-workflow-v2
claude plugin install project-starter@claude-workflow
```

After loading the plugin, run `/plugin` and confirm `project-starter` appears under Installed with an empty Errors tab.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| analyzing-projects | 278 | Understand a codebase's structure, tech stack, patterns and conventions when onboarding. |
| designing-architecture | 244 | Choose architecture patterns and structure projects for systems and microservices. |
| convex-backend | 231 | Write Convex functions, schemas, queries, mutations and actions. |
| optimizing-performance | 219 | Diagnose slowness and optimize frontend, backend and database performance. |
| managing-git | 209 | Manage branching, commits, pull requests and version control best practices. |
| parallel-execution | 207 | Coordinate parallel subagent execution for independent tasks. |
| designing-apis | 181 | Design REST and GraphQL APIs, endpoints, error handling and documentation. |
| web-design-guidelines | 179 | Review UI code against Web Interface Guidelines for accessibility and UX. |
| devops-infrastructure | 175 | Guide Docker, CI/CD, deployment and infrastructure as code. |
| vercel-react-best-practices | 172 | Apply React and Next.js performance rules from Vercel Engineering. |
| designing-tests | 166 | Design unit, integration and E2E testing strategies for any codebase. |
| database-design | 154 | Design schemas, indexing, query optimization and migrations for SQL and NoSQL. |
| error-handling | 148 | Implement error handling, structured logging, retries and circuit breakers. |
| security-patterns | 143 | Implement auth, encryption, secrets management and security hardening. |

No indexed listings fall below the threshold; all 14 appear above.

## Why This Matters for Hermes Agents

The skills layer is the portable part: 14 knowledge domains that load on demand and are not tied to Claude Code. Any SKILL.md-capable agent can read them, which makes the `npx skills add` route the one to copy for a Hermes install.

The surrounding plugin is the interesting design. The seven subagents auto-trigger on keywords, the hooks run pre-edit security scans and post-edit formatting, and the commands provide a repeatable inner loop from commit to multi-subagent verification. A builder wiring an agent into a repo gets a whole operating model, not just prompts.

The verification stack is worth lifting directly: `/verify-changes` spawns adversarial subagents (build, test, lint, security) and reports before you ship. That pattern transfers cleanly to any multi-agent review setup.

## Usage

| You say | What happens |
|---|---|
| "How does this codebase work?" | The analyzing-projects skill maps structure, stack and conventions. |
| "Review my changes" | The code-reviewer agent activates and reports logic and quality findings. |
| "Add authentication to the API" | The orchestrator breaks the task into subtasks and dispatches test-architect and docs-writer. |
| "Make this endpoint faster" | The optimizing-performance skill recommends indexes, caching and pagination. |
| "What is the right schema for this feature?" | The database-design skill plans tables, indexes and migration strategy. |
| "Verify before I ship" | `/verify-changes` runs build, tests, lint and security subagents and reports readiness. |
| "Commit and open a PR" | `/commit-push-pr` commits, pushes and creates the pull request. |

## Verification

Confirm the skills layer exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/CloudAI-X/claude-workflow-v2/main/skills/analyzing-projects/SKILL.md | head -12
```

After a full plugin install, run `/plugin` inside Claude Code and confirm `project-starter` is listed under Installed and the Errors tab is empty.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| analyzing-projects | Pass | Pass | Pass |
| designing-architecture | Pass | Pass | Pass |
| convex-backend | Pass | Pass | Pass |
| optimizing-performance | Pass | Pass | Pass |
| managing-git | Pass | Pass | Pass |
| parallel-execution | Pass | Pass | Pass |
| designing-apis | Pass | Pass | Pass |
| web-design-guidelines | Pass | Pass | Pass |
| devops-infrastructure | Pass | Pass | Pass |
| vercel-react-best-practices | Pass | Pass | Pass |
| designing-tests | Pass | Pass | Pass |
| database-design | Pass | Pass | Pass |
| error-handling | Pass | Pass | Pass |
| security-patterns | Pass | Pass | Pass |

The sample covers 14 of 14 indexed listings, and every scanner returns Pass on every sampled skill. The clean verdicts cover the skill files only; the full plugin also ships hook scripts and a permissions template that pre-allows interpreters, network tools and `git push`, which the README itself notes can allow arbitrary code execution and data egress without a prompt. Read SECURITY.md and PERMISSIONS.md and trim the template to what your project needs.

## Limitations

- Snapshot data, verified 2026-12-21: 2,706 combined installs across 14 indexed listings; 1,426 GitHub stars; MIT license; last pushed 2026-10-06. Counts drift over time.
- `npx skills add` installs the skills layer only; agents, commands and hooks require the full plugin install via `npx install-claude-workflow-v2@latest` or a plugin marketplace add.
- The plugin targets Claude Code conventions; the `allowed-tools` frontmatter and slash commands do not port directly to non-Claude agents.
- The permissions template is intentionally broad; if you copy it unchanged you are pre-approving arbitrary code execution and network egress.
- The README requires Claude Code v1.0.33 or later and Python 3 for the hook scripts.

## Related

- [Allen Eubank Claude Code - Best-Practices Skills Setup](/hermes/skills/catalog/alleneubank-claude-code-setup)
- [Han Skills - Claude Code Plugin Marketplace Setup](/hermes/skills/catalog/han-setup)
- [Superpowers Symfony - 44 Symfony Skills for Coding Agents](/hermes/skills/catalog/superpowers-symfony-setup)
- [Vercel Agent Eval - Frontend Design and React Skills](/hermes/skills/catalog/vercel-agent-eval-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use `npx skills add` when you only want the 14 knowledge domains; use the full plugin when you want agents, commands and hooks too.
- Copy `templates/settings.local.json.template` to `.claude/settings.local.json` but trim the allow list to your project's actual needs before use.
- Run `/verify-changes` as a ship gate; the build, test, lint and security subagents report before you merge.
- Copy `templates/CLAUDE.md.template` and fill in your package, test and lint commands so the plugin works against your real toolchain.
- Keep the plugin directory when you clone; the hooks and commands are not installed by `npx skills add` alone.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
