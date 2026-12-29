---
title: "Adrian Browning Agent Skills - PR Review and TDD Setup"
description: "adrianbrowning/agent-skills: 0.6K combined installs across 15 listings; PR review, TDD, TypeScript and Node best-practice skills for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/adrianbrowning-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-29"
tags: ["hermes skill", "agent skill", "skill setup", "pr review", "tdd", "typescript", "node.js"]
---

# Adrian Browning Agent Skills - Setup Guide

**Source:** [adrianbrowning/agent-skills](https://www.skills.sh/adrianbrowning/agent-skills) via skills.sh - 0.6K combined installs across 15 indexed listings; first seen Dec 29, 2026 (morning sweep)
**GitHub:** 0 stars, MIT license, `main` branch, last pushed 2026-10-30, one skill per `skills/<skill>/SKILL.md` folder, 186 files.
**Category:** Software engineering (PR review, TDD, TypeScript, Node.js best practices, planning, workflow)
**Quality Tier:** 🟠 Orange. 15 of 15 sampled skills, 3 scanners each: 36 Pass, 6 Warn, 3 Fail.

adrianbrowning/agent-skills is a personal collection of coding-agent skills for the tools the author uses. The 15 indexed listings center on code review and quality: PR review, TDD, TypeScript patterns, test validity audits and a large Node.js best-practices reference, plus planning and workflow helpers.

The suite leans on Claude Code, with a CI PR review skill that outputs structured JSON for a posting script, a multi-agent local review skill, and a set of hooks for guardrails such as blocking dangerous git commands. Only one listing (cc-pr-review-ci) carries meaningful install volume at 500; the other 14 sit at 13 or below.

## Installation

The README installs with pnpm and the skills CLI:

```bash
pnpm dlx skills add adrianbrowning/agent-skills
```

The skills.sh listing command is `npx skills add adrianbrowning/agent-skills`; the README itself carries no `npx skills add` line. After running either, choose the skills you want. The repository also ships guardrail hooks you can copy from `hooks/` into `~/.claude` or the project `.claude` directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cc-pr-review-ci | 500 | Comprehensive TypeScript/React PR review that outputs structured JSON for a posting script. |
| typescript-patterns | 13 | Best practices for TypeScript types, interfaces, assertions and type safety. |
| tdd-integration | 10 | Enforce test-driven development with a strict Red-Green-Refactor cycle using integration tests. |
| plan-to-tasks | 10 | Convert project plans to JSONL issue and dependency format for an issue tracker. |
| react-router-loader-performance | 5 | Optimize React Router v7 loader performance and eliminate waterfalls. |
| deep-think | 5 | Put the coding agent into a different frame of mind for better results. |
| thermo-nuclear-code-quality-review | 4 | Strict maintainability review for structure, DRYness, vertical slices and testability. |
| cc-pr-review | 4 | Multi-agent PR review that spawns 11 domain-specialist teammates (local use only). |
| test-validity-review | 3 | Audit tests for behavioural confidence, over-mocking, flakiness and missing coverage. |
| jherr-dev-workflow | 3 | No counterpart in the current tree; not described in the README. |
| testing-best-practice | 2 | Write, review and refactor tests with intent-over-implementation principles. |
| node-best-practices | 2 | Apply or review Node.js, TypeScript, Docker and production practices from curated guidance. |
| generate-do-work | 2 | Generate a repo-specific do-work skill by auto-detecting commands and conventions. |
| conversation-to-html | 2 | Export a conversation summary, diffs and decisions to a styled HTML file. |
| mw-mr-mf | 1 | Make it work, make it right, make it fast iterative development workflow. |

No indexed listings fall below the threshold; all 15 appear above.

## Why This Matters for Hermes Agents

Code review is the highest-leverage place to catch regressions, and the hardest to make consistent across an agent. This suite splits the problem: cc-pr-review-ci for CI with structured JSON, cc-pr-review for a local multi-agent pass, and test-validity-review plus thermo-nuclear-code-quality-review for the deeper audits.

For builders, the TDD and planning skills encode a workflow rather than a one-off fix. tdd-integration enforces Red-Green-Refactor on new features, and plan-to-tasks turns a plan into JSONL issues with dependencies, so an agent's work lands in a tracker instead of a chat log.

The node-best-practices skill bundles a large curated reference covering Docker, security, performance and production concerns, which gives a Hermes agent a single source to apply or review against without re-typing the guidance.

## Usage

| You say | What happens |
|---|---|
| "Review this PR for CI" | Loads cc-pr-review-ci and writes structured review JSON for the posting script. |
| "Do a strict maintainability review" | Loads thermo-nuclear-code-quality-review and audits structure, DRYness and vertical slices. |
| "Audit our tests for flakiness" | Loads test-validity-review and reports over-mocking, invalid assertions and gaps. |
| "Implement this feature test-first" | Loads tdd-integration and drives a Red-Green-Refactor cycle. |
| "Turn this plan into tracker issues" | Loads plan-to-tasks and emits JSONL issues with dependencies. |
| "Set up a do-work workflow for this repo" | Loads generate-do-work and scaffolds a repo-specific do-work skill. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/adrianbrowning/agent-skills/main/skills/cc-pr-review-ci/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording. Note the CI review skill's write permissions live in its posting script, not in the agent itself.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cc-pr-review-ci | Pass | Warn | Warn |
| typescript-patterns | Pass | Pass | Pass |
| tdd-integration | Pass | Pass | Pass |
| plan-to-tasks | Pass | Pass | Pass |
| react-router-loader-performance | Pass | Pass | Pass |
| deep-think | Pass | Pass | Pass |
| thermo-nuclear-code-quality-review | Pass | Pass | Warn |
| cc-pr-review | Fail | Warn | Warn |
| test-validity-review | Pass | Pass | Pass |
| jherr-dev-workflow | Fail | Pass | Pass |
| testing-best-practice | Pass | Pass | Pass |
| node-best-practices | Fail | Warn | Pass |
| generate-do-work | Pass | Pass | Pass |
| conversation-to-html | Pass | Pass | Pass |
| mw-mr-mf | Pass | Pass | Pass |

All 15 indexed listings are sampled, with 36 Pass, 6 Warn and 3 Fail across the three scanners. The three Fail cells all land on the Gen Agent Trust Hub scanner, on cc-pr-review, jherr-dev-workflow and node-best-practices. node-best-practices vendors a large external reference directory with its own ATTRIBUTION.md, which is worth reviewing before relying on it.

## Limitations

- Snapshot data, verified 2026-12-29: 566 combined installs across 15 indexed listings; 0 GitHub stars; MIT; last pushed 2026-10-30. Counts drift over time.
- Install volume is concentrated in cc-pr-review-ci at 500; the other 14 listings sit at 13 installs or below.
- jherr-dev-workflow carries installs and a security verdict but has no directory in the current tree or README entry.
- cc-pr-review requires CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1 and is local use only; use cc-pr-review-ci for CI.
- node-best-practices vendors a large external reference directory rather than original guidance.

## Related

- [TypeScript Style Guide Skills - Setup Guide](/hermes/skills/catalog/mkosir-typescript-style-guide-setup)
- [Solid Skills - SOLID and TDD Coding Standards](/hermes/skills/catalog/solid-skills-setup)
- [Cadence - PR Review and Issue Triage Setup](/hermes/skills/catalog/cadence-setup)
- [Software Design Skills - DDD, GoF and TDD Setup](/hermes/skills/catalog/yonatankarp-software-design-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only cc-pr-review-ci on a shared repo and keep the experimental multi-agent review local.
- Let cc-pr-review-ci write the review and keep write permissions in the posting script, not the agent prompt.
- Pair tdd-integration with mw-mr-mf so new features land test-first, then get refactored and optimized in stages.
- Use the guardrail hooks to block dangerous git commands and hardcoded secrets at the tool layer.
- Audit vendored references like node-best-practices before treating their guidance as current.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
