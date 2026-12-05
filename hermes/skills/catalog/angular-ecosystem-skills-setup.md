---
title: "Angular Ecosystem Skills - Angular Development Setup"
description: "oguzhan18/angular-ecosystem-skills: 8,330 combined installs across 45 indexed listings, Angular framework reference skills"
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/angular-ecosystem-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-04"
tags: ["hermes skill", "agent skill", "skill setup", "angular", "frontend", "typescript"]
---

# Angular Ecosystem Skills - Setup Guide

**Source:** [oguzhan18/angular-ecosystem-skills](https://www.skills.sh/oguzhan18/angular-ecosystem-skills) via skills.sh - 8,330 combined installs across 45 indexed listings

**GitHub:** [oguzhan18/angular-ecosystem-skills](https://github.com/oguzhan18/angular-ecosystem-skills), 7 stars, MIT license, branch main, last pushed 2026-04-04, not archived. 45 SKILL.md files in the tree, each with a references/ index for docs, issues, discussions, and releases.

**Category:** Frontend - structured knowledge skills covering the Angular ecosystem for AI assistants.

**Quality Tier:** 🟡 Yellow. 12 of 45 skills sampled: 34 Pass, 2 Warn, 0 Fail across the three scanners. Snyk returned a Warn on angular-material and ngrx.

angular-ecosystem-skills is a collection of structured knowledge skills covering the Angular ecosystem for AI assistants. Each skill packages version-specific API changes and breaking changes, best practices derived from official documentation, TypeScript code examples, and references to official docs, GitHub issues, discussions, and release notes. The repository spans core Angular (signals, router, forms, http, directives, pipes), state management and data (ngrx, rxjs, TanStack Query, angular-resource), UI libraries (Material, CDK, ng-bootstrap, Tailwind), and advanced topics such as SSR, zoneless change detection, standalone components, and deferrable views.

Each skill follows one consistent shape: a SKILL.md with API changes and best practices, plus a references/ folder that indexes official docs, issues, discussions, and releases. All code examples use TypeScript with Angular standalone components.

## Installation

```bash
# Add all skills from this repository (skills.sh form)
npx skills add oguzhan18/angular-ecosystem-skills

# Or clone and add the skills directory directly
git clone https://github.com/oguzhan18/angular-ecosystem-skills.git
```

Skills install into the local skills directory (for example ~/.claude/skills/). The collection has no runtime dependencies - each skill is a plain Markdown SKILL.md plus reference indexes.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| angular-tailwind | 245 | Tailwind CSS configuration, utility-first styling, and Angular integration. |
| angular-material | 234 | Angular Material components, CDK, and Material Design in Angular apps. |
| rxjs | 215 | Observables, operators, and reactive patterns in Angular applications. |
| angular-security | 214 | XSS prevention, CSRF protection, Content Security Policy, and sanitization. |
| angular-bootstrap | 206 | ng-bootstrap and Bootstrap 5 integration in Angular. |
| angular-cdk | 201 | Component Dev Kit, custom accessible components, drag-drop, overlay, portal, and virtual scrolling. |
| angular-testing | 197 | Unit, component, service, and E2E tests with Jasmine, Karma, Vitest, or Cypress. |
| ngrx | 196 | State management with Store, Effects, Entity, and Signal Store. |
| angular-i18n | 195 | Internationalization, localization, translations, and multi-language support. |
| angular-animations | 194 | Triggers, transitions, keyframes, and reusable animation functions. |
| angular-services | 193 | @Injectable, dependency injection, and business logic services. |
| angular-performance | 192 | Change detection, bundle size, lazy loading, and runtime performance. |

The table lists the 12 highest-installed skills. The remaining 33 indexed skills cover router, forms, http, directives, pipes, signals, SSR, zoneless, PWA, standalone, interceptors, guards, resolvers, lifecycle, DI, Jest, Cypress, Nx, and shadcn-ng.

## Why This Matters for Hermes Agents

For a Hermes agent this is a version-aware reference layer for Angular work. The skills are built around the failure mode that hurts most in a fast-moving framework: an agent answering from stale training data with outdated APIs. Each skill records version-specific API changes and breaking changes with source links, plus best practices pulled from official docs rather than general knowledge. A Hermes agent doing Angular work can pull the specific skill for the task - signals, rxjs, ngrx, forms, or performance - and read the current contract instead of guessing. The references/ indexes point back to official docs, GitHub issues, discussions, and release notes, so the agent has a citation path for any claim. Every skill is plain Markdown with YAML frontmatter, which means the agent can read it directly before acting.

## Usage

| You say | What happens |
|---|---|
| "Add state management to this Angular app" | ngrx provides Store, Effects, Entity, and Signal Store patterns. |
| "Fix my change detection performance" | angular-performance applies lazy loading, bundle, and runtime guidance. |
| "Convert this app to zoneless" | angular-zoneless walks the zoneless change detection migration. |
| "Set up Tailwind in my Angular project" | angular-tailwind configures Tailwind CSS and utility-first styling. |
| "Write tests for my Angular components" | angular-testing covers unit, component, service, and E2E tests. |

## Verification

```bash
# Confirm a skill landed
ls ~/.claude/skills/angular-tailwind/SKILL.md

# Fetch the raw SKILL.md at the pinned branch to confirm the contract
curl -s https://raw.githubusercontent.com/oguzhan18/angular-ecosystem-skills/main/skills/angular-tailwind/SKILL.md | head -n 5
```

## Security

skills.sh verdicts for sampled skills (verified Dec 4, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| angular-tailwind | Pass | Pass | Pass |
| angular-material | Pass | Pass | Warn |
| rxjs | Pass | Pass | Pass |
| angular-security | Pass | Pass | Pass |
| angular-bootstrap | Pass | Pass | Pass |
| angular-cdk | Pass | Pass | Pass |
| angular-testing | Pass | Pass | Pass |
| ngrx | Pass | Pass | Warn |
| angular-i18n | Pass | Pass | Pass |
| angular-animations | Pass | Pass | Pass |
| angular-services | Pass | Pass | Pass |
| angular-performance | Pass | Pass | Pass |

Of the 36 sampled cells, 34 are Pass, 2 are Warn, and 0 are Fail, so review angular-material and ngrx before enabling them.

## Limitations

- Snapshot data, verified 2026-12-04: 8,330 combined installs across 45 indexed listings; 7 GitHub stars; MIT license; last pushed 2026-04-04. Counts drift over time.
- The skills are documentation-style reference guidance, not executable tooling; they carry no runtime dependencies to audit but also perform no actions on their own.
- The repository is a single-author collection (7 stars) and lags Angular releases; verify a skill's API claims against the linked official docs before trusting a breaking-change note.
- Two of the twelve sampled skills carry a Warn verdict (angular-material and ngrx on Snyk), so vet those before enabling them in a production workflow.

## Related

- [Angular Skills - Setup](/hermes/skills/catalog/angular-skills-setup) - another Angular skills collection in the catalog.
- [Angular Best Practices - Setup](/hermes/skills/catalog/angular-best-practices-setup) - Angular conventions and best-practice guidance.
- [Angular Framework Agent Skills - Setup](/hermes/skills/catalog/angular-framework-agent-skills-setup) - framework-level Angular agent skills.
- [Vue Ecosystem Skills - Setup](/hermes/skills/catalog/vue-ecosystem-skills-setup) - the Vue counterpart to this Angular ecosystem collection.
- [Skills Catalog](/hermes/skills/catalog)

## Pro Tips

- Install the whole collection with `npx skills add oguzhan18/angular-ecosystem-skills`, then let the agent pull the specific skill (signals, rxjs, ngrx) the task needs.
- Each skill ships a references/ index for docs, issues, discussions, and releases; point the agent at those when a version-specific API change matters.
- Match the standalone-component style the examples assume, since every code sample is TypeScript with Angular standalone components.
- Fetch a raw SKILL.md at the pinned branch to confirm the contract before relying on a skill's API claims.

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
