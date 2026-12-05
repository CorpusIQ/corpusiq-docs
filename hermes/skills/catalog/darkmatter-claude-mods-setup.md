---
title: "DarkMatter Claude Mods - Operations Skills Collection Setup"
description: "0xdarkmatter/claude-mods: 4,602 combined installs across 96 indexed listings of Claude Code skills, agents, commands, rules, and hooks for dev workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/darkmatter-claude-mods-setup/"
robots: "index,follow"
last_updated: "2026-12-05"
tags: ["hermes skill", "agent skill", "skill setup", "claude code", "devops", "kubernetes"]
---

# DarkMatter Claude Mods - Setup Guide

**Source:** [0xdarkmatter/claude-mods](https://www.skills.sh/0xdarkmatter/claude-mods) via skills.sh - 4,602 combined installs across 96 indexed listings; first seen 2026-12-05 (morning sweep).

**GitHub:** [0xdarkmatter/claude-mods](https://github.com/0xDarkMatter/claude-mods), 86 stars, MIT license, branch main, last pushed 2026-11-24, not archived. 116 skills each with a SKILL.md under `skills/<name>/` in a 2,556-file tree.

**Category:** DevOps Operations Skills - Claude Code skills, agents, commands, rules, and hooks for real-world development workflows.

**Quality Tier:** 🟠 Orange - 20 sampled skills carry 1 Snyk Fail on windows-ops plus 12 Warn cells.

claude-mods is a Claude Code plugin by 0xdarkmatter that ships expert skills, agents, commands, rules, hooks, and output styles with session continuity and modern CLI tooling for real-world dev workflows. On skills.sh it carries 4,602 combined installs across 96 indexed listings; the GitHub repo has 86 stars, an MIT license, and was last pushed 2026-11-24 on branch main.

The catalogue's center of gravity is operations modules, most named `*-ops`: file-search, auth-ops, sqlite-ops, data-processing, container-orchestration, python-pytest-ops, a11y-ops, adr-ops, api-design-ops, and dozens more. The repo tree holds 116 skills; the README describes install through the /plugin marketplace, and the install scripts copy commands, skills, agents, rules, and output styles into `~/.claude/`.

## Installation

```
# Plugin install (recommended): add the marketplace, then install
/plugin marketplace add 0xDarkMatter/claude-mods
/plugin install claude-mods@0xDarkMatter-claude-mods

# Script install alternative
git clone https://github.com/0xDarkMatter/claude-mods.git
cd claude-mods
bash scripts/install.sh
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| file-search | 248 | Modern file and content search with fd, ripgrep (rg), and fzf for fuzzy find and codebase search. |
| auth-ops | 140 | Authentication and authorization patterns including identity-aware proxies: OAuth2, OIDC, JWT, sessions, RBAC/ABAC, passkeys. |
| sqlite-ops | 126 | SQLite across every host and engine: query performance, concurrency, schema, feature modules, and operations. |
| data-processing | 113 | Process JSON with jq and YAML/TOML with yq: filter, transform, and query config files. |
| container-orchestration | 111 | Kubernetes and Helm 4 orchestration (renamed kubernetes-ops in the repo): manifests, probes, Pod Security Standards, Gateway API, safe kubectl. |
| python-pytest-ops | 90 | pytest testing patterns for Python: fixtures, marks, parametrize, mocks, and conftest. |
| python-env | 82 | Fast Python environment management with uv, 10-100x faster than pip. |
| find-replace | 81 | Modern find-and-replace with sd (simpler than sed) and batch replacement patterns. |
| task-runner | 68 | Run project commands with just: checks the justfile, lists tasks, runs test, build, and lint. |
| tool-discovery | 67 | Recommend the right agents and skills for any task. |
| doc-scanner | 67 | Scan for project documentation files and synthesize guidance; consolidate into AGENTS.md. |
| code-stats | 67 | Analyze a codebase with tokei and difft for line counts and semantic AST-aware diffs. |
| unfold-admin | 66 | Django Unfold admin theme for modern Django admin interfaces: dashboards, inlines, and widgets. |
| markitdown | 64 | Convert local documents to Markdown with Microsoft's markitdown CLI (PDF, Word, Excel, images). |
| windows-ops | 62 | Windows workstation diagnosis: startup bloat, event logs, BSOD, and crash dumps. |
| spawn | 61 | Generate PhD-level expert-agent prompt files (.md) for Claude Code. |

The remaining 80 indexed listings range from 23 to 60 installs.

## Why This Matters for Hermes Agents

This collection matters for a Hermes agent builder because it treats skills as executable doctrine rather than reference prose. file-search, find-replace, and data-processing wire the agent to fd, rg, fzf, sd, jq, and yq, so search and transform work goes through fast CLI tools instead of slow shell gymnastics. auth-ops and sqlite-ops carry deep, production-mined references for the authentication and database decisions that break an agent mid-task. container-orchestration (kubernetes-ops in the repo) and python-pytest-ops cover the deploy-and-test surface that most coding agents fumble. The broader catalogue pairs each discipline with a gate: 68 skills ship scripts, 63 ship test suites, and 33 carry staleness verifiers that trip when the world changes under a skill. For a Hermes agent, the porting path is to read a SKILL.md contract and reuse the reference files and scripts that ship alongside it.

## Usage

| You say | What happens |
|---|---|
| "Search this codebase for a symbol" | file-search runs fd, ripgrep, and fzf for fast file and content search. |
| "Add login to this app" | auth-ops applies authentication and authorization patterns (OAuth2, OIDC, JWT, sessions, RBAC/ABAC). |
| "Why is this query slow?" | sqlite-ops diagnoses query plans, indexes, and locking across SQLite and D1. |
| "Parse this JSON or YAML config" | data-processing filters and transforms it with jq and yq. |
| "Run the project's tests and build" | task-runner reads the justfile and runs the test, build, and lint tasks. |
| "Set up Kubernetes manifests and Helm" | container-orchestration applies manifests, probes, Pod Security Standards, and Gateway API guidance. |
| "Generate a specialist agent prompt" | spawn writes an expert-agent .md prompt file for Claude Code. |

## Verification

```
# Confirm a skill landed after a script install
ls ~/.claude/skills/file-search/SKILL.md

# Fetch the raw SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/0xDarkMatter/claude-mods/main/skills/file-search/SKILL.md | head -n 5

# Confirm the README at the pinned branch
curl -s https://raw.githubusercontent.com/0xDarkMatter/claude-mods/main/README.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 5, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| file-search | Pass | Pass | Pass |
| auth-ops | Pass | Warn | Warn |
| sqlite-ops | Pass | Warn | Pass |
| data-processing | Pass | Pass | Warn |
| container-orchestration | Pass | Warn | Pass |
| python-pytest-ops | Pass | Pass | Pass |
| python-env | Pass | Pass | Pass |
| find-replace | Pass | Pass | Pass |
| task-runner | Pass | Pass | Warn |
| tool-discovery | Pass | Pass | Pass |
| doc-scanner | Pass | Pass | Warn |
| code-stats | Pass | Pass | Warn |
| unfold-admin | Pass | Pass | Pass |
| markitdown | Pass | Pass | Warn |
| windows-ops | Pass | Pass | Fail |
| spawn | Pass | Pass | Warn |
| explain | Pass | Pass | Pass |
| review | Pass | Pass | Warn |
| python-pytest-patterns | Pass | Pass | Pass |
| introspect | Pass | Pass | Warn |

Of the 60 sampled cells, 47 are Pass, 12 are Warn, and 1 is Fail (windows-ops on Snyk), so review windows-ops before enabling it.

## Limitations

- Snapshot data, verified 2026-12-05: 4,602 combined installs across 96 indexed listings; 86 GitHub stars; MIT license; last pushed 2026-11-24. Counts drift over time.
- skills.sh indexes 96 listings while the repo tree holds 116 skills, so some repo skills have no indexed install count yet.
- windows-ops carries the only Fail cell (Snyk), so vet it before production use.
- Install counts are top-heavy: the top skill (file-search, 248) dwarfs the long tail, and most skills sit under 60 installs.
- The collection targets Claude Code (the /plugin marketplace and `~/.claude/` layout), not Hermes natively; skills must be read or ported to run elsewhere.

## Related

- [DevOps Claude Skills - CI/CD and Infrastructure Setup](/hermes/skills/catalog/devops-claude-skills-setup) - CI/CD and infrastructure skills.
- [Kubernetes Skill - KubeShark K8s Best Practices Setup](/hermes/skills/catalog/kubernetes-skill-setup) - container orchestration practices.
- [Pro Workflow - Developer Workflow Suite Setup](/hermes/skills/catalog/pro-workflow-setup) - another developer workflow suite.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install via the /plugin marketplace for a global, toggleable install; use scripts/install.sh when you want the tree on disk.
- Start with the top skills (file-search, auth-ops, sqlite-ops, data-processing) and pull the rest on demand.
- Read a skill's SKILL.md frontmatter and references before acting; many skills assume their CLI tool is installed (fd, rg, uv, just).
- Vet windows-ops before enabling: it carries the only Snyk Fail in the sampled verdicts.
- Treat install counts as a popularity signal only; the long tail still ships scripts and tests.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
