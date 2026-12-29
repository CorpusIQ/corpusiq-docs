---
title: "Dot Agent Skills - Coding Agent Workflow Setup"
description: "siviter-xyz/dot-agent: 7.2K combined installs across 16 listings; coding-agent skills for engineering workflows, TypeScript, Python and code review."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/siviter-xyz-dot-agent-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "software engineering", "typescript", "python", "code review"]
---

# Dot Agent Skills - Setup Guide

**Source:** [siviter-xyz/dot-agent](https://www.skills.sh/siviter-xyz/dot-agent) via skills.sh - 7.2K combined installs across 16 indexed listings; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 24 stars, MIT license, `main` branch, last pushed 2026-03-21, one skill per folder under `skills/` (`<skill>/SKILL.md` with `references/` and a few `scripts/`), 95 files.
**Category:** Coding-agent skills for software engineering (backend, frontend, TypeScript, Python), context engineering, CLI building, Git hygiene and media processing
**Quality Tier:** 🟠 Orange. 16 of 16 sampled skills, 3 scanners each: 47 Pass, 0 Warn, 1 Fail.

siviter-xyz/dot-agent is a curated collection of agent skills for coding agents, built to sharpen software-engineering workflows. The GitHub README describes it as reusable, domain-specific knowledge that works with Cursor, Claude Code, Codex, OpenCode, Antigravity, GitHub Copilot, Amp, Roo Code and other harnesses that support the Agent Skills standard. Skills follow progressive disclosure: SKILL.md files stay under 200 lines while the detailed content lives in `references/` directories loaded on demand.

The indexed set spans backend, frontend, Python, TypeScript, context engineering, CLI building, semantic Git, media processing, debugging, code review and the plan-spec-implement workflow (psi). One listing, astroflare, still carries an install count but was removed from the current `skills/` tree.

## Installation

The GitHub README documents the skills CLI with a recommended global install plus per-skill selection:

```bash
npx skills add siviter-xyz/dot-agent --global --agent cursor
npx skills add siviter-xyz/dot-agent --skill typescript --global
npx skills add siviter-xyz/dot-agent --list
```

By default `npx skills` prompts before installing or updating; add `--yes` to skip confirmations. Target specific harnesses with repeated `--agent` flags, or install to a project by omitting `--global`. Use `--list` to see every skill without installing.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| create-skill | 2,796 | Writing or updating skills that extend agent capabilities, with structure and progressive-disclosure best practices. |
| software-engineer | 687 | Core engineering principles for code style, documentation and workflow when editing or building in a repository. |
| cursor-best-practices | 659 | Best practices for working with Cursor, from planning and reviewing to parallel agents. |
| backend-engineer | 376 | Robust backend systems across Node.js, Python, Go and Rust, covering APIs, auth, databases, security and DevOps. |
| python | 370 | Python guidelines and best practices, including uv monorepos and uv scripts. |
| frontend-engineer | 346 | React and TypeScript frontend guidance: Suspense, lazy loading, file organization, MUI v7 and TanStack Router. |
| create-agents-md | 323 | Creating project-specific AGENTS.md files for inline rules committed in repos. |
| typescript | 258 | TypeScript standards and best practices with modern tooling and pnpm monorepos. |
| context-engineering | 222 | Designing and debugging agent context systems: token optimization, memory, compression and multi-agent coordination. |
| cli-building | 220 | Building command-line interfaces with async-first design, composable commands and output formatting. |
| semantic-git | 219 | Managing Git commits with conventional commit format and atomic staging, showing plain commands before running. |
| media-processing | 171 | Image, audio and video utilities using FFmpeg and ImageMagick for conversion, optimization and batch work. |
| debugging | 170 | Root cause analysis and debugging protocols for errors, test failures and stack traces. |
| code-review | 170 | Code review practices emphasizing technical rigor, evidence-based claims and verification gates. |
| psi | 161 | Plan-spec-implement workflow that generates ephemeral plans in ~/.dot-agent/ and implements test-first. |
| astroflare | 81 | Astro and Tailwind v4 projects on Cloudflare Workers; removed from the current tree but still indexed. |

All 16 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

This suite maps cleanly onto how a Hermes agent already works: pick a domain, load the relevant references, and avoid stuffing one giant prompt. The skills are small and focused, each under 200 lines with references loaded on demand, which is exactly the pattern that keeps an agent's context lean and its answers on target.

The discipline skills are as valuable as the framework ones. code-review demands evidence-based claims and verification before declaring work complete, semantic-git enforces conventional commits with atomic staging and plain commands shown before running, and context-engineering covers token optimization, memory and multi-agent coordination. Because the same skill files install to Cursor, Claude Code, Codex and others, the suite is harness-agnostic, which suits a Hermes agent that operates across runtimes.

The psi skill adds a repeatable plan-spec-implement workflow for turning a directive into a test-first implementation instead of ad-hoc edits.

## Usage

| You say | What happens |
|---|---|
| "Review my PR before merge" | Loads code-review and checks evidence-based claims and verification gates before sign-off. |
| "Set up a new TypeScript monorepo" | Loads typescript and applies modern standards with pnpm monorepo conventions. |
| "Debug this failing test" | Loads debugging and walks root cause analysis against the stack trace. |
| "Write a CLI for this tool" | Loads cli-building and designs async-first, composable commands with output formatting. |
| "Convert this batch of images" | Loads media-processing and applies FFmpeg or ImageMagick conversion commands. |
| "Add project rules to this repo" | Loads create-agents-md and writes a focused AGENTS.md for the repository. |
| "Plan this feature before coding" | Loads psi and runs the plan-spec-implement workflow test-first. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/siviter-xyz/dot-agent/main/skills/create-skill/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/siviter-xyz/dot-agent/main/skills/software-engineer/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| create-skill | Pass | Pass | Pass |
| software-engineer | Pass | Pass | Pass |
| cursor-best-practices | Pass | Pass | Pass |
| backend-engineer | Pass | Pass | Pass |
| python | Pass | Pass | Pass |
| frontend-engineer | Pass | Pass | Pass |
| create-agents-md | Pass | Pass | Pass |
| typescript | Pass | Pass | Pass |
| context-engineering | Pass | Pass | Pass |
| cli-building | Pass | Pass | Pass |
| semantic-git | Pass | Pass | Pass |
| media-processing | Pass | Pass | Pass |
| debugging | Pass | Pass | Pass |
| code-review | Pass | Pass | Pass |
| psi | Pass | Pass | Pass |
| astroflare | Fail | Pass | Pass |

The full 16-listing sample scans clean: 47 Pass and 1 Fail across the three scanners, with no warnings. The single Fail lands on astroflare (Gen Agent Trust Hub), the one listing that is no longer in the current tree.

## Limitations

- Snapshot data, verified 2026-12-29: 7,229 combined installs across 16 indexed listings; 24 GitHub stars; MIT; last pushed 2026-03-21. Counts drift over time.
- astroflare (81 installs) is indexed but was removed from the current `skills/` tree; it still carries an install count.
- The repository last pushed in March 2026, so the skills have not seen recent activity.
- The psi skill only activates when explicitly directed or when named in a project AGENTS.md file.
- Install commands use the skills CLI; the GitHub README also documents syncing from a local checkout with `npx skills add "$(pwd)"`.

## Related

- [Cursor Plugins - Official Plugin Collection Setup](/hermes/skills/catalog/poteto-plugins-setup)
- [Awesome Cursor Skills - Cursor Agent Setup](/hermes/skills/catalog/awesome-cursor-skills-setup)
- [Bhagyamudgal Skills - Development Workflow Suite Setup](/hermes/skills/catalog/bhagyamudgal-skills-setup)
- [Petr Korobeinikov Skills - Claude Code Workflow Suite Setup](/hermes/skills/catalog/petr-korobeinikov-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with `--skill <name>` so the agent's skill list stays short.
- Use `--global` for a shared install across harnesses, or omit it for a project-committed install.
- Run `--list` before installing to see every available skill without touching disk.
- Let code-review verify completion claims before you report a task done.
- Keep psi out of the always-on set; it is meant to run only when a plan is explicitly requested.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
