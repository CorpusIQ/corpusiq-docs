---
title: "Taiki KStack Skills - Engineering Conventions Setup"
description: "taiki-kuraishi/skill (kstack): 12.2K combined installs across 79 listings; engineering conventions and code review for agent-driven development."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/taiki-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "engineering conventions", "code review", "typescript"]
---

# Taiki KStack Skills - Setup Guide

**Source:** [taiki-kuraishi/skill](https://www.skills.sh/taiki-kuraishi/skill) via skills.sh - 12.2K combined installs across 79 indexed listings; first seen December 7, 2026 (Dec 7 evening sweep)

**GitHub:** [taiki-kuraishi/skill](https://github.com/taiki-kuraishi/skill), 0 stars, Apache-2.0 license, branch main, last pushed 2026-12-07, not archived. Skills live under skills/kstack/<name>/SKILL.md; the repo also ships .agents/skills/ meta-skills (review-inbox, skill-from-review, skill-to-linter) and packages/ for the oxlint config, oxfmt config, omp-kstack-rules, and the omp-skill-reread extension.

**Category:** Engineering conventions and code review for agent-driven development (the kstack library).

**Quality Tier:** 🟡 Yellow. 8 Pass, 1 Warn, 0 Fail across 3 sampled skills; kstack-worktree-diff carries a Snyk Warn.

taiki-kuraishi/skill is a vercel-labs/skills-compatible SKILL distribution repo that ships kstack, a library of engineering conventions and workflow skills for agent-driven development. The 79 indexed listings break into a review trio (skill-review, drift-review, worktree-diff), per-technology convention skills (TypeScript, React, Hono, Terraform, TanStack, Playwright and more), and a workflow layer (agent-mode, bot-mode, handoff, review-request) that routes requests to playbooks and requires user review before commit. Skills live under skills/kstack/<name>/SKILL.md.

Most skill documentation is written in Japanese. The three review skills with indexed descriptions read as follows: drift-review points out drift between documentation and implementation, skill-review checks code against the repo's own SKILL conventions, and worktree-diff enforces phase-splitting so diffs stay reviewable. The lintable subset of the conventions is also distributed as the @taiki-kuraishi/oxlint-config package.

## Installation

The repo is a vercel-labs/skills-compatible distribution. Install the skills with the README's own command:

```bash
bunx skills add taiki-kuraishi/skill
```

An optional omp extension re-reads session-loaded skills after compaction; install it in the same profile as the skill-using session:

```bash
omp install @taiki-kuraishi/omp-skill-reread
```

The lintable subset of the conventions ships as a GitHub Packages package. Point a repo at the registry, then install:

```ini
@taiki-kuraishi:registry=https://npm.pkg.github.com
//npm.pkg.github.com/:_authToken=${NODE_AUTH_TOKEN}
```

```bash
bun add -D @taiki-kuraishi/oxlint-config
```

The package is public, but GitHub Packages requires a token even to install. Locally use a classic PAT with read:packages; in GitHub Actions use GITHUB_TOKEN with packages: read.

## What It Provides

Nine of the 34 rows have a matching directory under skills/kstack/ in the current tree. The other 25 are indexed under kstack-<tech> names with no matching directory; the tree instead ships kstack-kb-<tech> directories (indexed separately, at 55 to 56 installs each). Use For cells are name-level English glosses of the Japanese skill descriptions.

| Skill | Installs | Use For |
|---|---|---|
| kstack-drift-review | 288 | Review for drift between docs and implementation (AGENTS.md, README, design docs vs code). |
| kstack-worktree-diff | 285 | Phase-splitting rules to keep worktree diffs and PRs reviewable. |
| kstack-skill-review | 285 | Review code against the repo's own SKILL conventions. |
| kstack-review-request | 285 | Request and re-request user review of code, PRs, or live screens and receive approval. |
| kstack-handoff | 285 | Root-session delegation flow: worktrees, child workspaces, and user review and integration. |
| kstack-git | 282 | Git conventions: .gitignore, commit messages, staging, PR titles and merges. |
| kstack-verification-guided-development | 266 | Development flow agreeing business rules as Dafny theorems and replacing code review with claim review. |
| kstack-gcloud | 240 | Per-repo gcloud and ADC authentication conventions. |
| kstack-playwright | 234 | Playwright browser-testing conventions. |
| kstack-vite | 233 | Vite build conventions. |
| kstack-better-result | 232 | Conventions for producing better task results. |
| kstack-typescript | 231 | TypeScript coding conventions. |
| kstack-tanstack-query | 231 | TanStack Query data-fetching conventions. |
| kstack-monorepo | 231 | Monorepo workspace conventions. |
| kstack-layerd-architecture | 231 | Layered architecture conventions. |
| kstack-gdscript | 231 | GDScript (Godot) conventions. |
| kstack-code-comment | 231 | Code comment conventions. |
| kstack-better-auth | 231 | Better Auth authentication conventions. |
| kstack-vite-plus | 230 | Vite+ build conventions. |
| kstack-testing | 230 | Testing conventions. |
| kstack-terraform | 230 | Terraform conventions. |
| kstack-tanstack-router | 230 | TanStack Router conventions. |
| kstack-tanstack-db | 230 | TanStack DB conventions. |
| kstack-review-exemption | 230 | Skip user review for changes already covered by SKILL or playbook rules. |
| kstack-react | 230 | React component and hook conventions. |
| kstack-nuqs | 230 | nuqs URL-query-state conventions. |
| kstack-hono | 230 | Hono framework conventions. |
| kstack-github-actions | 230 | GitHub Actions workflow conventions. |
| kstack-drizzle-orm | 230 | Drizzle ORM conventions. |
| kstack-cloudflare-vite-plugin | 230 | Cloudflare Vite plugin conventions. |
| kstack-agents-md | 230 | AGENTS.md authoring conventions. |
| kstack-rest-api | 227 | REST API conventions. |
| kstack-readme | 225 | README authoring conventions. |
| kstack-gcp-service-usage | 220 | GCP service usage conventions. |

The remaining 45 indexed listings range from 2 to 208 installs.

## Why This Matters for Hermes Agents

kstack is a worked example of turning a team's engineering conventions into machine-readable skills: every rule a reviewer would otherwise enforce by hand becomes a skill an agent can read, cite, and check against. The review trio (kstack-skill-review, kstack-drift-review, kstack-worktree-diff) is the most immediately transferable part: it shows how to make an agent review code against a repo's own conventions, catch documentation that has drifted from implementation, and keep diffs small enough to review. The handoff and workflow skills encode a concrete delegation and review-gate discipline, which is the part most agent builds leave under-specified. For builders, the repo is also a distribution reference: it ships the lintable subset of its conventions as an oxlint config package and an omp extension that re-reads skills after compaction, so a skill library can outlive a single tool. The main friction is language: the skill bodies are Japanese, so English-only teams will read them through a translation layer.

## Usage

| You say | What happens |
|---|---|
| Review this PR against our conventions | kstack-skill-review selects the matching kstack skills and flags code that deviates. |
| Check whether the docs match the code | kstack-drift-review compares AGENTS.md, README, and docs against the implementation. |
| Split this big change into reviewable phases | kstack-worktree-diff applies one-endpoint, one-package, and one-screen phase rules. |
| Set up our git and commit rules | kstack-git applies .gitignore, commit-message, staging, and PR-title conventions. |
| Fix GCP auth for this repo | kstack-gcloud points per-repo gcloud and ADC credentials at repo-specific directories. |
| Skip review for this convention-covered change | kstack-review-exemption records the exemption instead of blocking on user review. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/taiki-kuraishi/skill/main/README.md | head -40
curl -sL https://raw.githubusercontent.com/taiki-kuraishi/skill/main/skills/kstack/kstack-drift-review/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/taiki-kuraishi/skill
```

The README, the kstack-drift-review SKILL.md, and the skills.sh source page all resolve (the SKILL.md path and the source page return 200). Note that the indexed name kstack-typescript returns 404 on the main branch; the tree ships kstack-kb-typescript instead.

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| kstack-drift-review | Pass | Pass | Pass |
| kstack-worktree-diff | Pass | Pass | Warn |
| kstack-skill-review | Pass | Pass | Pass |

2 of 3 sampled skills pass all three scanners; kstack-worktree-diff carries a Snyk Warn. Only 3 of the 79 listings were sampled.

## Limitations

- Snapshot data, verified December 7, 2026: 12,154 combined installs across 79 indexed listings; 0 GitHub stars; Apache-2.0 license; last pushed 2026-12-07. Counts drift over time.
- The install index and the tree diverge: 25 of the 34 top listings are indexed under kstack-<tech> names with no matching directory, while the tree ships kstack-kb-<tech> directories at 55 to 56 installs each.
- Skill documentation is written in Japanese; the Use For cells above are name-level English glosses, not translations.
- Only 3 of 79 listings carry a skills.sh security verdict; the rest are unscanned.
- The repository has 0 stars, so the conventions reflect one author's workflow and are not community-vetted.
- Skill names carry a spelling quirk (kstack-layerd-architecture and kstack-kb-layerd-architecture use "layerd"); treat the spelling as canonical if you reference the paths.

## Related

- [Production Grade Skills - Agent Engineering Setup](/hermes/skills/catalog/production-grade-skills-setup)
- [Pro Workflow - Developer Workflow Suite Setup](/hermes/skills/catalog/pro-workflow-setup)
- [Skills for OpenCode - Engineering Workflow Suite Setup](/hermes/skills/catalog/skills-for-open-code-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with the README's own command (`bunx skills add taiki-kuraishi/skill`) rather than a manual copy.
- Use the review trio together: skill-review for conventions, drift-review for docs, and worktree-diff to keep changes reviewable.
- Pair the oxlint config with the skills so the lintable subset is enforced in CI, not only by the agent.
- Add the omp-skill-reread extension in the same profile as the skill-using session if your workflow relies on compaction.
- Confirm details against the raw SKILL.md before relying on a convention; the summaries here are name-level glosses.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
