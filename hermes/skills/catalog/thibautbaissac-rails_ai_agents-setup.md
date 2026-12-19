---
title: "Rails AI Agents Skills - Setup Guide"
description: "thibautbaissac/rails_ai_agents: 1.3K combined installs across 60 listings; Rails skills, agents, rules and hooks for AI-driven development."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/thibautbaissac-rails_ai_agents-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "ruby on rails", "tdd", "sdd", "agents"]
---

# Rails AI Agents Skills - Setup Guide

**Source:** [thibautbaissac/rails_ai_agents](https://www.skills.sh/thibautbaissac/rails_ai_agents) via skills.sh - 1.3K combined installs across 60 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 676 stars, MIT license, `main` branch, last pushed 2026-06-01; 18 skills at `.claude/skills/<name>/SKILL.md` mirrored into `.agents/skills/`, plus agents, commands, rules, hooks and an MCP server across 339 files.
**Category:** Ruby on Rails / AI-driven development
**Quality Tier:** 🟡 Yellow. 20 of 60 sampled skills, 3 scanners each: 59 Pass, 1 Warn, 0 Fail.

Rails AI Agents is a production-oriented Claude Code setup for Ruby on Rails: 19 specialist agents, 26 slash commands, 18 skills, 14 rules, one MCP server and six lifecycle hooks. It also bundles a full Spec Driven Development (SDD) kit that runs a specification-to-implementation pipeline, and a separate 37signals-style conventions collection for teams that prefer rich models and Minitest over the default layered setup.

The skills layer splits into task skills (code-review, security-audit, accessibility-review, codex-review, dependabot-review) and knowledge skills (rails-architecture, postgres-patterns, caching-strategies and the rest), each with reference docs. The `.claude/skills/` directory is the canonical source, mirrored into `.agents/skills/` for OpenAI Codex and reusable from GitHub Copilot via a sync script.

## Installation

The repository README installs by copying directories rather than via the skills CLI: `cp -r .claude/ /path/to/your-rails-app/.claude/` for the default layered setup, with `.claude_37signals/` as the Minitest alternative and `.specify/` for the SDD commands. The README carries no `npx skills add` line; the skills.sh listing command is:

```bash
npx skills add thibautbaissac/rails_ai_agents
```

After adding or renaming a skill, run the repo's sync scripts to mirror changes into the Codex and Copilot surfaces:

```bash
scripts/sync_claude_skills_to_codex.sh
scripts/sync_claude_rules_to_copilot.sh
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| rails-architecture | 76 | Guide modern Rails 8 architecture decisions: where to put code, service vs concern vs query, layered design. |
| solid-queue-setup | 66 | Configure Solid Queue for background jobs, including migrating from Sidekiq. |
| rails-concern | 62 | Create Rails concerns for shared model/controller behavior with TDD. |
| i18n-patterns | 62 | Add translations, locales and localized dates/currencies with Rails I18n. |
| action-cable-patterns | 60 | Add Action Cable real-time features: channels, broadcasts and WebSockets. |
| performance-optimization | 59 | Find and fix N+1 queries, slow queries and memory problems. |
| caching-strategies | 57 | Apply fragment, Russian doll and low-level caching with invalidation. |
| authentication-flow | 57 | Set up Rails 8 built-in authentication, sessions and password resets. |
| active-storage-setup | 57 | Configure Active Storage for uploads, variants and direct uploads. |
| api-versioning | 54 | Design versioned RESTful APIs with request specs. |
| security-audit | 41 | Audit Rails security against OWASP Top 10 with Brakeman and Pundit checks. |
| code-review | 41 | Read-only Rails code review: SOLID, N+1 and anti-pattern analysis. |
| extraction-timing | 37 | Decide when and how to extract services, queries, concerns or form objects. |
| friction-review | 36 | Adversarial multi-reviewer review of specs, plans and designs before implementation. |
| behavioral-guidelines | 36 | Reduce common LLM coding mistakes: surgical changes and surfaced assumptions. |
| postgres-patterns | 34 | PostgreSQL query optimization, schema design, indexing and security. |
| accessibility-review | 34 | WCAG 2.2 AA accessibility audit with axe-core, Lighthouse and Pa11y. |

The remaining 43 indexed listings range from 1 to 33 installs.

## Why This Matters for Hermes Agents

Rails is a convention-heavy framework, and most of its traps are things a general model gets subtly wrong: N+1 queries, misplaced service logic, unsafe migrations, weak authorization. This suite encodes those conventions as auto-loadable knowledge skills and path-scoped rules, so the agent is corrected before it writes the offending code rather than after a review flags it.

The agent layer is where the suite differentiates itself. Nineteen single-purpose agents each carry a permission mode, a memory scope and WHEN/WHEN NOT delegation descriptions, which makes for predictable auto-delegation instead of one monolithic assistant. The SDD kit adds the process discipline: specify before implementing, review the spec adversarially, plan, break into tasks, then validate that the code matches the spec.

For a Hermes agent working on a Rails codebase, the portable value is the skills and rules layer, which is plain SKILL.md and Markdown and reads cleanly outside Claude Code. The `.claude/` directory is the canonical source, and the `.agents/skills/` mirror is what a Codex-style agent would consume.

## Usage

| You say | What happens |
|---|---|
| "Audit this Rails app for security issues" | Uses security-audit to run an OWASP Top 10 audit with Brakeman and Pundit checks. |
| "Where should this business logic live?" | Uses rails-architecture to choose between service, concern and query object patterns. |
| "Fix the N+1 queries in this controller" | Uses performance-optimization to find and eliminate N+1 and slow queries. |
| "Set up background jobs for this app" | Uses solid-queue-setup to configure Solid Queue, including a Sidekiq migration. |
| "Review my Dependabot PRs" | Uses dependabot-review to judge breaking changes and merge readiness. |
| "Write a spec for this feature, then implement it" | Runs the SDD kit: specify, plan, tasks, then implement with validation. |

## Verification

Confirm two representative skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/thibautbaissac/rails_ai_agents/main/.claude/skills/rails-architecture/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/thibautbaissac/rails_ai_agents/main/.claude/skills/security-audit/SKILL.md | head -12
```

Both return 200. After copying `.claude/` into a project, confirm the skills directory resolves (18 skill folders) and run the sync scripts if you also use Codex or Copilot.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| rails-architecture | Pass | Pass | Pass |
| solid-queue-setup | Pass | Pass | Pass |
| rails-concern | Pass | Pass | Pass |
| i18n-patterns | Pass | Pass | Pass |
| action-cable-patterns | Pass | Pass | Pass |
| performance-optimization | Pass | Pass | Pass |
| caching-strategies | Pass | Pass | Pass |
| authentication-flow | Pass | Pass | Pass |
| active-storage-setup | Pass | Pass | Pass |
| api-versioning | Pass | Pass | Pass |
| security-audit | Pass | Pass | Pass |
| code-review | Pass | Pass | Pass |
| extraction-timing | Pass | Pass | Pass |
| friction-review | Pass | Pass | Pass |
| behavioral-guidelines | Pass | Pass | Pass |
| postgres-patterns | Pass | Pass | Pass |
| accessibility-review | Pass | Pass | Pass |
| dependabot-review | Pass | Pass | Warn |
| mutation-testing | Pass | Pass | Pass |
| hotwire-patterns | Pass | Pass | Pass |

The sample covers 20 of 60 indexed listings. All 20 pass the Gen Agent Trust Hub and Socket; the only flag across the sample is a Snyk Warn on dependabot-review, with no Fails. The 40 un-sampled listings carry no skills.sh verdict on the listing, so review them individually before production use.

## Limitations

- Snapshot data, verified 2026-12-18: 1,298 combined installs across 60 indexed listings; 676 GitHub stars; MIT license; last pushed 2026-06-01. Counts drift over time.
- Only 20 of the 60 indexed listings were security-sampled by skills.sh; the other 40 have no verdict recorded on skills.sh.
- The install index is far wider than the repo tree: the 60 listings include 19 agent names and 4 command names indexed as skills, while the tree holds 18 canonical skills under `.claude/skills/`.
- The canonical layout is Claude Code specific (`.claude/` with hooks, settings and agents); Hermes and other agents can read the skill and rule Markdown but not the Claude Code hooks.
- `security-audit`, `accessibility-review` and `rails-architecture` are documented to run with a higher-tier model (opus); on smaller models the reference-heavy reviews may be less reliable.

## Related

- [OpenCode Power Pack - Multi-Harness Skills Setup](/hermes/skills/catalog/opencode-power-pack-setup)
- [Secure Agent Playbook - OWASP AI Agent Security Setup](/hermes/skills/catalog/secure-agent-playbook-setup)
- [Khasky Agent Skills - Code Review and Debug Suite Setup](/hermes/skills/catalog/khasky-awesome-agent-skills-setup)
- [NextStage Skills - Spec-Driven Development Suite Setup](/hermes/skills/catalog/nextstage-brasil-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Copy only what you need: `.claude/` for the default RSpec/Pundit/PostgreSQL stack, `.claude_37signals/` for Minitest conventions, `.specify/` only for the SDD workflow.
- Run the sync scripts after any skill rename or addition, then restart Codex or Copilot to pick up the change.
- Lean on the WHEN/WHEN NOT descriptions in each skill to route work to the right specialist agent instead of the general assistant.
- For large features, prefer `/sdd:implement-subagents`, which spawns a fresh-context subagent per task to avoid context rot.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
