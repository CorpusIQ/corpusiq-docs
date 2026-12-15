---
title: "TomTom Skills - Architecture and Language Reference Setup"
description: "tomlord1122/tomtom-skill: 1.2K combined installs across 96 listings; coding skills for Go, TypeScript, Svelte, Electron and research."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/tomlord1122-tomtom-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "go", "typescript", "svelte", "electron"]
---

# TomTom Skills - Setup Guide

**Source:** [tomlord1122/tomtom-skill](https://www.skills.sh/tomlord1122/tomtom-skill) via skills.sh - 1.2K combined installs across 96 indexed listings; first seen Dec 15, 2026 (morning sweep)
**GitHub:** 0 stars, no LICENSE file (license None), `master` branch, last pushed 2026-12-12, a `skills/` directory with per-skill SKILL.md files plus duplicate `.zip` archives
**Category:** Coding skills / architecture and language reference
**Quality Tier:** 🟡 Yellow. 20 of 20 sampled skills, 3 scanners each: 56 Pass, 4 Warn, 0 Fail.

`tomlord1122/tomtom-skill` is a large personal collection of coding skills: 96 indexed listings spanning Go, TypeScript, Svelte, Electron, Tailwind, Terraform and research. The top entries are architecture and language-expertise skills - golang-architect (387 installs), electron-architect (152), frontend-architect (73) and svelte-kit (60) - followed by a long tail of smaller workflow and personal-notes entries. The repo has no README (the skills.sh listing is the only index), no LICENSE file, and uses the `master` branch rather than `main`.

Each skill lives under `skills/<name>/SKILL.md`, with a duplicate `skills/<name>.zip` archive alongside most entries.

## Installation

No README install block exists (the README returns 404). The skills are listed on skills.sh, so the generic skills.sh command applies:

```bash
npx skills add tomlord1122/tomtom-skill
```

To install by hand, clone the repo and copy the `skills/<name>/` directory you want into your agent's skills folder. Confirm the skill exists in the current tree first, since the indexed count (96) is larger than the set of skills with a SKILL.md in the tree.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| golang-architect | 387 | Design Go applications: architecture selection, module design, dependency management and project structure. |
| electron-architect | 152 | Design Electron desktop apps: IPC, security best practices and packaging for distribution. |
| frontend-architect | 73 | Plan frontend component architecture, state management, performance optimization and technology selection. |
| svelte-kit | 60 | Svelte 5 and SvelteKit: .svelte files, runes, routing, SSR and component design. |
| systems-analyst | 51 | Investigate unfamiliar codebases, distributed architectures and toolchains, and explain how components interact. |
| golang-master | 49 | Go concurrency, performance optimization, standard library and testing. |
| typescript-master | 45 | TypeScript type system, generics, conditional types and advanced patterns. |
| tailwind-ssr | 45 | TailwindCSS v4 and SSR: configuration, SSR strategies and critical CSS optimization. |
| deep-research | 44 | Build comprehensive knowledge maps from first principles, grounded in primary sources. |
| code-review-master | 40 | Review PRs: validate the stated goal first, then check security, quality and performance. |
| cloud-architect | 37 | Understand a cloud domain from first principles before designing infrastructure; write K8s manifests, Helm charts and Terraform. |
| go-symphony | 17 | Scaffold go-symphony projects: Gin-based Go with PostgreSQL, Supabase, SQLC, Docker, GitHub Actions and optional SvelteKit/Next.js. |
| native-feel-cross-platform-desktop | 13 | Design cross-platform desktop apps that feel native: fast launch, native windowing, input handling and materials. |
| pr-writer | 12 | Write pull request titles and descriptions in the author's house style. |
| excalidraw-mermaid | 10 | Author Mermaid diagrams that render cleanly in Excalidraw's Mermaid to Excalidraw feature. |
| terraform-infra-architect | 9 | Scaffold multi-environment Terraform repos with S3 remote state, Makefile automation and GitHub Actions CI. |
| reverse-architect | 9 | Reverse-engineer a project's design into a knowledge map for contributing or rebuilding in another stack. |
| commit-conventions | 9 | Write atomic commits in type(component): message format using git commit -s -m. |

The remaining 78 indexed listings range from 1 to 8 installs.

## Why This Matters for Hermes Agents

This collection compresses a lot of architecture and language expertise into named, invocable skills. Instead of re-deriving how to structure a Go service or secure an Electron app, a Hermes agent can invoke one skill and get a working reference for the task at hand.

The architecture-tier skills (golang-architect, electron-architect, frontend-architect, cloud-architect) are the most broadly useful, and the language-expertise skills (golang-master, typescript-master, svelte-kit, tailwind-ssr) cover the day-to-day coding surface. For builders, the notable pattern is the long tail itself: the repo mixes genuine reference skills with personal workflow notes, so the collection is a snapshot of one developer's accumulated practice rather than a curated suite.

The absence of a README means the skills.sh listing is effectively the only index, which makes per-skill SKILL.md inspection more important before adopting anything.

## Usage

| You say | What happens |
|---|---|
| "Design a Go service for me" | golang-architect guides architecture, module design and project structure. |
| "Review this pull request" | code-review-master validates the PR goal first, then security, quality and performance. |
| "Scaffold an Electron app" | electron-architect covers IPC, security and packaging. |
| "Explain how this codebase works" | systems-analyst or reverse-architect produces a knowledge map of the system. |
| "Write a commit for this change" | commit-conventions formats it as type(component): message with a signed-off commit. |

## Verification

Probe a couple of skills before installing. Both return 200 on the `master` branch (not `main`):

```bash
curl -fsSL https://raw.githubusercontent.com/tomlord1122/tomtom-skill/master/skills/golang-architect/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/tomlord1122/tomtom-skill/master/skills/electron-architect/SKILL.md | head -12
```

Skills live under `skills/<name>/SKILL.md`, and the repo ships a duplicate `skills/<name>.zip` for each. Keep `master` in every raw URL; `main` returns nothing.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| golang-architect | Pass | Pass | Pass |
| electron-architect | Pass | Pass | Pass |
| frontend-architect | Pass | Pass | Pass |
| svelte-kit | Pass | Pass | Pass |
| systems-analyst | Pass | Pass | Pass |
| golang-master | Pass | Pass | Pass |
| typescript-master | Pass | Pass | Pass |
| tailwind-ssr | Pass | Pass | Pass |
| deep-research | Pass | Pass | Warn |
| code-review-master | Pass | Pass | Warn |
| cloud-architect | Pass | Pass | Pass |
| go-symphony | Pass | Pass | Pass |
| native-feel-cross-platform-desktop | Pass | Pass | Pass |
| pr-writer | Pass | Pass | Pass |
| excalidraw-mermaid | Pass | Pass | Pass |
| terraform-infra-architect | Warn | Pass | Pass |
| reverse-architect | Pass | Pass | Pass |
| commit-conventions | Pass | Pass | Pass |
| design-system-extractor | Pass | Pass | Pass |
| apple-mac-cicd | Pass | Pass | Warn |

The sample covers 20 of 96 indexed listings. No Fail verdicts appear; deep-research, code-review-master and apple-mac-cicd carry Snyk Warns, and terraform-infra-architect carries a Gen Agent Trust Hub Warn.

## Limitations

- Snapshot data, verified 2026-12-15: 1,240 combined installs across 96 indexed listings; 0 GitHub stars; no LICENSE file; last pushed 2026-12-12. Counts drift over time.
- The repo has no README (the raw README returns 404) and no LICENSE file.
- The `master` branch, not `main`, hosts every skill; keep it in every raw URL.
- Most of the 96 listings are 1 to 2 install personal workflow notes, so the effective reference value is concentrated in the top 18 skills.
- Duplicate `.zip` archives sit alongside each `skills/<name>/` directory.

## Related

- [CXUU Golang Skills - Go Engineering Suite](/hermes/skills/catalog/cxuu-golang-skills-setup)
- [Svelte Skills Kit - Runes, Data Flow and Deployment](/hermes/skills/catalog/svelte-skills-kit-setup)
- [TypeScript Style Guide Skills - Setup Guide](/hermes/skills/catalog/mkosir-typescript-style-guide-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use `master`, not `main`, in every raw URL and clone command.
- The indexed count (96) is larger than the set of skills with a SKILL.md in the tree; verify each skill exists before relying on it.
- The generic `npx skills add` command is the only skills.sh path, since the repo documents no install block.
- Focus on the architecture and language-expertise skills; the long tail is mostly personal notes.
- The skills.sh listing is the only index, since the README is missing.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
