---
title: "Autoskills - One-Command Skill Stack Installer Setup"
description: "midudev/autoskills: 6,521 combined installs across 96 indexed listings, a one-command installer for a curated skill registry."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/autoskills-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "skill registry", "coding assistants", "cli installer"]
---

# Autoskills - Setup Guide

**Source:** [midudev/autoskills](https://www.skills.sh/midudev/autoskills) via skills.sh - 6,521 combined installs across 96 indexed listings.

**GitHub:** [midudev/autoskills](https://github.com/midudev/autoskills), 7,029 stars, branch main, last pushed 2026-11-29, not archived. Skills live under `packages/autoskills/skills-registry/<name>/SKILL.md` in a 4,578-file tree; the README states a CC BY-NC 4.0 license.

**Category:** Installer - a CLI that scans a project and installs matching skills from a curated registry.

**Quality Tier:** 🟠 Orange. 12 of 96 skills sampled across 3 scanners: 34 Pass, 1 Warn, 1 Fail. Snyk returned a Warn on accessibility and a Fail on tauri-v2.

autoskills is a one-command installer: run `npx autoskills` in a project root and it scans the project's `package.json`, Gradle files, and config files to detect the tech stack, then installs the matching skills from its own audited registry. The registry spans frontend, backend, mobile, cloud, and media stacks - React, Next.js, Vue, Svelte, Angular, Flutter, SwiftUI, Android, Cloudflare, Azure, and more - with 96 skills indexed on skills.sh and 6,521 combined installs.

What distinguishes autoskills from a plain skill collection is its supply-chain posture. Skills are synced into a repository-local registry by maintainers, reviewed by an AI pipeline for prompt-injection and supply-chain attacks, and recorded with SHA-256 hashes in a manifest. At install time the CLI downloads only the skills the project needs from that curated registry, verifies every file against the manifest, and writes a `skills-lock.json` entry recording the source and bundle hash. Skills that are safe but worth a heads-up are flagged before install.

## Installation

```bash
# One command scans the project and installs matching skills
npx autoskills

# Preview what would be installed without writing anything
npx autoskills --dry-run

# Browse installed skills in a local web desk
npx autoskills ui

# Or pull the whole registry via skills.sh
npx skills add midudev/autoskills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bun | 226 | Build, test, and deploy JS/TS apps with Bun as a unified runtime for scripts, deps, bundling, and tests. |
| frontend-design | 86 | Distinctive, intentional visual design for new UI with aesthetic direction and typography. |
| tailwind-v4-shadcn | 85 | Tailwind CSS v4 with shadcn/ui, Vite, and React: dark mode, CSS variables, and v3 migration. |
| playwright-best-practices | 84 | Playwright tests, flaky-test fixes, Page Object Model, CI/CD config, and E2E/API/visual/accessibility testing. |
| react-hook-form | 82 | Performance-focused client-side form validation with useForm, useWatch, and useFieldArray. |
| tailwind-css-patterns | 81 | Utility-first Tailwind patterns for responsive design, layout, spacing, typography, and color. |
| accessibility | 79 | Audit and improve web accessibility against WCAG 2.2 guidelines. |
| zod | 76 | Zod schema validation for type safety, parsing, and error handling. |
| vite | 74 | Vite build config, plugin API, SSR, and Vite 8 Rolldown migration. |
| typescript-advanced-types | 71 | TypeScript generics, conditional and mapped types, template literals, and utility types. |
| tauri-v2 | 71 | Tauri v2+ desktop and mobile apps with a Rust backend, IPC, and permissions/capabilities. |
| svelte5-best-practices | 71 | Svelte 5 runes, snippets, and SvelteKit patterns for components and TypeScript. |
| astro | 71 | Astro components and pages, SSR adapters, content collections, islands and static deploys. |

These are the 13 highest-installed skills in the collection; skills.sh sampled the twelve above them for security, and astro carries the same install count as the three rows before it. The remaining 83 indexed skills cover the rest of the frontend, backend, mobile, cloud, and media stacks.

## Why This Matters for Hermes Agents

For a Hermes agent autoskills is a fast path to a broad, curated capability set: one command detects the project's stack and installs only the matching skills, so the agent gets tailwind-v4-shadcn in a React project, django-expert in a Python one, or tauri-v2 for a Rust desktop app, without pulling hundreds of irrelevant SKILL.md files. Every skill is a plain Markdown SKILL.md under `packages/autoskills/skills-registry/<name>/`, so contracts are readable before acting. The supply-chain design is the differentiator: because files come from a maintainer-curated registry verified against a SHA-256 manifest, and the install writes a `skills-lock.json`, an agent can state where each skill came from and its hash rather than hand-wave about provenance. `--dry-run` gives a non-destructive preview, and `npx autoskills ui` opens a local desk to browse what is installed. The main constraints are a Node.js 22.6+ requirement and a CC BY-NC 4.0 license that restricts commercial use.

## Usage

| You say | What happens |
|---|---|
| "Set up skills for this React project" | `npx autoskills` detects React and installs matching skills such as tailwind-v4-shadcn. |
| "Show me what would be installed first" | `npx autoskills --dry-run` prints the plan without writing files. |
| "Make this form client-side with validation" | react-hook-form guides useForm, useWatch, and useFieldArray usage. |
| "Audit this page for accessibility" | accessibility checks against WCAG 2.2 guidelines. |

## Verification

```bash
# Preview the skills the installer would select, without writing
npx autoskills --dry-run

# Fetch a raw SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/midudev/autoskills/main/packages/autoskills/skills-registry/bun/SKILL.md | head -n 5

# Confirm the lockfile records source and bundle hash
cat skills-lock.json
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bun | Pass | Pass | Pass |
| frontend-design | Pass | Pass | Pass |
| tailwind-v4-shadcn | Pass | Pass | Pass |
| playwright-best-practices | Pass | Pass | Pass |
| react-hook-form | Pass | Pass | Pass |
| tailwind-css-patterns | Pass | Pass | Pass |
| accessibility | Pass | Pass | Warn |
| zod | Pass | Pass | Pass |
| vite | Pass | Pass | Pass |
| typescript-advanced-types | Pass | Pass | Pass |
| tauri-v2 | Pass | Pass | Fail |
| svelte5-best-practices | Pass | Pass | Pass |

Of the 36 sampled cells, 34 are Pass, 1 is Warn, and 1 is Fail, so review accessibility and tauri-v2 before enabling them.

## Limitations

- Snapshot data, verified 2026-12-04: 6,521 combined installs across 96 indexed listings; 7,029 GitHub stars; last pushed 2026-11-29. Counts drift over time.
- The license is CC BY-NC 4.0, which restricts commercial use.
- The installer requires Node.js 22.6 or newer.
- Skills come from a maintainer-curated registry verified against a SHA-256 manifest, not pulled live from upstream repos at install time.
- tauri-v2 carries a Snyk Fail verdict and accessibility a Warn, so vet those before enabling them.

## Related

- [Open Agent Hub Setup](/hermes/skills/catalog/open-agent-hub-setup) - another large indexed skill collection.
- [Superpowers Setup](/hermes/skills/catalog/superpowers-setup) - a complementary skills framework.
- [Awesome Claude Code Toolkit Setup](/hermes/skills/catalog/awesome-claude-code-toolkit-setup) - a broader Claude Code skill index.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Run `npx autoskills --dry-run` first to see the exact skill list before any files are written.
- Pass `-a cursor claude-code` to install only for the IDEs you actually use.
- Inspect `skills-lock.json` after an install to confirm the source and bundle hash of every skill.
- Re-run `npx autoskills` after adding dependencies so the registry picks up new technologies.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
