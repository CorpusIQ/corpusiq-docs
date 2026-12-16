---
title: "Claude Code Django - Django and HTMX Setup"
description: "waldencui/claude-code-django: 0.6K combined installs across 15 listings; Django, HTMX, Celery and review skills with hooks and CI."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/waldencui-claude-code-django-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "django", "htmx", "python"]
---

# Claude Code Django - Setup Guide

**Source:** [waldencui/claude-code-django](https://www.skills.sh/waldencui/claude-code-django) via skills.sh - 0.6K combined installs across 15 indexed listings; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 180 stars, MIT license, `main` branch, last pushed 2026-03-20, skills under `.claude/skills/<name>/SKILL.md` plus `.claude/agents/`, `.claude/hooks/` and GitHub Actions workflows.
**Category:** Django / HTMX Claude Code configuration
**Quality Tier:** 🟡 Yellow. 15 of 15 sampled skills, 3 scanners each: 43 Pass, 2 Warn, 0 Fail.

`waldencui/claude-code-django` is a complete Claude Code project configuration for Django, intended as a reusable template. It ships 15 skills, two agents, a hook-based skill evaluation system, MCP server config, and scheduled GitHub Actions workflows for review, docs sync, quality and dependency audits.

The README frames it as a walkthrough you adapt: its license line reads "MIT - Use this as a template for your own projects." Most skills are Django domain knowledge (models, forms, templates, HTMX, Celery, pytest) with a set of workflow skills (PR review and summary, docs sync, worktree commit and merge).

## Installation

The README is a configuration walkthrough, not a skills install. The pattern is to copy and adapt the `.claude/` directory into a Django project:

```bash
mkdir -p .claude/{agents,hooks,skills}
```

Then copy in `CLAUDE.md`, `.claude/settings.json`, the skills, agents and hooks from the repo, and customize `CLAUDE.md` to your stack. The README gives no `npx skills` install command; the skills.sh listing command is `npx skills add waldencui/claude-code-django` (from the listing, not the README).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| django-templates | 87 | Django template patterns: inheritance, partials, tags, filters and reusable components. |
| htmx-patterns | 80 | HTMX patterns for Django: partial templates, hx-* attributes, dynamic UI without JavaScript. |
| django-forms | 73 | Django form handling: ModelForm, validation, clean methods and HTMX form submission. |
| pytest-django-patterns | 72 | pytest-django testing patterns, Factory Boy, fixtures and the TDD red-green-refactor cycle. |
| django-models | 55 | Django model design: fat models/thin views, QuerySet optimization and domain logic encapsulation. |
| celery-patterns | 43 | Celery task patterns: task definition, retry strategies, periodic tasks and async processing. |
| django-extensions | 38 | django-extensions management commands for project introspection, debugging and profiling. |
| systematic-debugging | 36 | Four-phase debugging methodology with root cause analysis; no fixes without root cause first. |
| code-quality | 31 | Run ruff lint, ruff format, pyright and pytest on a directory and report findings by severity. |
| pr-summary | 23 | Generate a pull request summary for the current branch changes. |
| pr-review | 23 | Review a pull request using project standards; accepts a PR number or URL. |
| docs-sync | 23 | Check whether documentation is in sync with code and find outdated docs. |
| worktree-commit-merge | 22 | Commit worktree changes, merge into main, then sync the worktree branch. |
| onboard | 15 | Onboard Claude to a new task by exploring the codebase and building context. |
| skill-creator | 13 | Guide for creating effective skills, or updating an existing one. |

No indexed listings fall below the threshold; all 15 appear above.

## Why This Matters for Hermes Agents

Most skill repos ship skills alone. This one demonstrates the full agent configuration surface around them: hooks that block edits on the main branch, auto-format, run tests and type-check; a skill-evaluation hook that suggests which skill to activate on every prompt; agents for code review and git workflow; and scheduled GitHub Actions for review, docs sync and dependency audits.

The domain skills encode concrete Django and HTMX conventions (fat models, QuerySet optimization, partial templates, Celery retry strategies) so an agent applies them on the first draft. The workflow skills cover the review and merge loop around the code.

For builders, it is a reference template for wiring an agent into a Python web stack with real quality gates, not just a bag of prompts.

## Usage

| You say | What happens |
|---|---|
| "Build a Django form with validation" | django-forms applies ModelForm, clean methods and HTMX submission patterns. |
| "Add HTMX dynamic UI to this page" | htmx-patterns applies partial templates and hx-* attributes without JavaScript. |
| "Why is this view slow?" | django-models applies QuerySet optimization; systematic-debugging drives root cause analysis. |
| "/code-quality apps/" | code-quality runs ruff lint, ruff format, pyright and pytest and reports findings by severity. |
| "Review PR 123" | pr-review reviews the pull request against the project checklist. |
| "we're done, commit and merge to main" | worktree-commit-merge commits the worktree, merges into main and syncs the branch. |

## Verification

Probe the skills before adapting them. Both SKILL.md files return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/waldencui/claude-code-django/main/.claude/skills/django-templates/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/waldencui/claude-code-django/main/.claude/skills/django-models/SKILL.md | head -12
```

All 15 skills live at `.claude/skills/<name>/SKILL.md` on `main`. Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| django-templates | Pass | Pass | Pass |
| htmx-patterns | Pass | Pass | Pass |
| django-forms | Pass | Pass | Pass |
| pytest-django-patterns | Pass | Pass | Pass |
| django-models | Pass | Pass | Pass |
| celery-patterns | Pass | Pass | Pass |
| django-extensions | Warn | Pass | Pass |
| systematic-debugging | Pass | Pass | Pass |
| code-quality | Pass | Pass | Pass |
| pr-summary | Pass | Pass | Pass |
| pr-review | Pass | Pass | Warn |
| docs-sync | Pass | Pass | Pass |
| worktree-commit-merge | Pass | Pass | Pass |
| onboard | Pass | Pass | Pass |
| skill-creator | Pass | Pass | Pass |

The sample covers 15 of 15 indexed listings. django-extensions carries a Gen Agent Trust Hub Warn and pr-review a Snyk Warn; the other 13 rows are all Pass. Review the security pages on skills.sh for the specific Warn findings before production use.

## Limitations

- Snapshot data, verified 2026-12-16: 634 combined installs across 15 indexed listings; 180 GitHub stars; MIT license; last pushed 2026-03-20. Counts drift over time.
- The README gives no `npx skills` install command; the skills.sh listing command is `npx skills add waldencui/claude-code-django` (from the listing).
- Last pushed 2026-03-20, roughly nine months before this sweep snapshot, so the repo may be quieter than more actively maintained suites.
- The repo tree also carries a `ticket` skill that is not among the 15 indexed listings; the install index and the tree do not line up one-to-one.
- It is a template and example, so the Django and HTMX skills are opinionated and need adaptation to your project's conventions.

## Related

- [Souliane Skills - Python, Django and Codebase Review Setup](/hermes/skills/catalog/souliane-skills-setup)
- [Vinta Django AI Plugins - Django and Celery Setup](/hermes/skills/catalog/vintasoftware-django-ai-plugins-setup)
- [Python Skills - Engineering Standards Suite Setup](/hermes/skills/catalog/wdm-python-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Treat the repo as a template: copy `.claude/` into your project and adapt `CLAUDE.md` to your stack before using it.
- Use the worktree flow (`claude --worktree`) with worktree-commit-merge for isolated feature work that merges cleanly back to main.
- Add `ANTHROPIC_API_KEY` as a repository secret to enable the PR review GitHub Action.
- Keep each SKILL.md description trigger-rich so the skill-evaluation hook suggests the right skill.
- Block edits on main with the PreToolUse hook example in `.claude/settings.json`.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
