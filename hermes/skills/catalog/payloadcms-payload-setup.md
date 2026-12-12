---
title: "Payload Skills - Headless CMS and Next.js Setup"
description: "Setup guide for payloadcms/payload: 4.3K combined installs across 10 listings; Payload skills for collections, hooks, access control, and CI triage."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/payloadcms-payload-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "headless cms", "next.js", "payload"]
---

# Payload Skills - Setup Guide

**Source:** [payloadcms/payload](https://www.skills.sh/payloadcms/payload) via skills.sh - 4.3K combined installs across 10 indexed listings; first seen Dec 11, 2026 (Dec 11, 2026 evening sweep)
**GitHub:** 46,230 stars, MIT license, `main` branch, last pushed 2026-12-12. Eight skills under `.agents/skills/` (audit-dependencies, generate-translations, payload-accessibility, record-pr-demo, triage-ci-flake, ui4-convert-tests, ui4-review, ui4), plus the `payload` skill under `packages/payload/skills/payload/` with a large `reference/` tree; e2e-write-visual-test has no directory in the current tree.
**Category:** Headless CMS, Next.js framework, and CI/UI maintenance skills
**Quality Tier:** 🟠 Community - 3 Fail cells (payload, triage-ci-flake, and record-pr-demo all fail Snyk) and 2 Warn cells (audit-dependencies and payload-accessibility on Snyk) across 10 sampled verdicts.

payloadcms/payload is the open-source, fullstack Next.js framework and headless CMS. The skills cover two surfaces: the core `payload` skill for building and debugging Payload projects (payload.config.ts, collections, fields, hooks, access control, and the Payload API), and a set of maintenance skills for the Payload repository's own CI and UI work.

Most of the maintenance skills live under `.agents/skills/` and serve the Payload monorepo itself: triaging CI flakes, auditing dependencies, reviewing and converting UI4 CSS migrations, reskinning UI components, generating translations, recording PR demos, and building accessibility evidence.

## Installation

The repo is the Payload framework monorepo; the skills are distributed through the skills.sh listing rather than documented in the README, which covers the framework itself.

```bash
npx skills add payloadcms/payload
npx skills add payloadcms/payload --list
```

Install individual skills:

```bash
npx skills add payloadcms/payload --skill payload
npx skills add payloadcms/payload --skill generate-translations
```

New Payload projects start from the framework quickstart:

```bash
pnpx create-payload-app@latest
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| payload | 2,981 | Build and debug Payload projects: payload.config.ts, collections, fields, hooks, access control, the Payload API, and debugging validation errors, security issues, relationship queries, transactions, and hook behavior. |
| generate-translations | 589 | Generate new translation strings when translation keys are added to packages. |

The remaining 8 indexed listings range from 8 to 316 installs.

## Why This Matters for Hermes Agents

Payload v3's API is large: collections, fields, hooks, access control, transactions, and relationship queries all carry Payload-specific semantics. A Hermes agent building or fixing a Payload project that loads the `payload` skill gets those semantics pinned instead of reconstructing them from generic TypeScript knowledge.

The maintenance skills show the less obvious side of the framework: they are the exact tooling the Payload maintainers use to keep their own monorepo healthy. triage-ci-flake aggregates failing tests after a merge, audit-dependencies runs pnpm audit against CI failures, and ui4-review checks that UI4 CSS migrations use tokens rather than hardcoded values. An agent maintaining a large Next.js codebase can borrow those patterns directly.

## Usage

| You say | What happens |
|---|---|
| "Debug a validation error in my Payload collection" | The payload skill walks the payload.config.ts, fields, and hooks surface to find the cause. |
| "Add access control to this Payload project" | The payload skill applies Payload's access control model to collections and fields. |
| "Fix a flaky CI test on main" | triage-ci-flake aggregates all failing tests for a PR or branch and drives the investigation. |
| "Reskin this Payload UI component" | ui4 reskins the component from a Figma URL, and ui4-review checks token usage after the migration. |
| "Update e2e tests after my UI change" | ui4-convert-tests analyzes changed components and fixes the affected tests. |
| "Record a demo for this pull request" | record-pr-demo produces a concise visual walkthrough for reviewers. |

## Verification

Confirm skills landed in the agent skills directory after install, and probe the core SKILL.md on the `main` branch (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/payloadcms/payload/main/packages/payload/skills/payload/SKILL.md
```

```bash
npx skills add payloadcms/payload --list
```

## Security

skills.sh verdicts for sampled skills (verified Dec 11, 2026) - re-check the security pages on skills.sh before production use:

Three of the 10 sampled skills carry a Fail cell on Snyk (payload, triage-ci-flake, record-pr-demo), and two carry Warn cells (audit-dependencies and payload-accessibility on Snyk), so review those pages before relying on the skills in production.

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| payload | Pass | Pass | Fail |
| generate-translations | Pass | Pass | Pass |
| triage-ci-flake | Pass | Pass | Fail |
| audit-dependencies | Pass | Pass | Warn |
| ui4-review | Pass | Pass | Pass |
| ui4-convert-tests | Pass | Pass | Pass |
| payload-accessibility | Pass | Pass | Warn |
| ui4 | Pass | Pass | Pass |
| record-pr-demo | Pass | Pass | Fail |
| e2e-write-visual-test | Pass | Pass | Pass |

The sample covers all 10 indexed listings.

## Limitations

- Snapshot data, verified Dec 11, 2026: 4,279 combined installs across 10 indexed listings; 46,230 GitHub stars; MIT license; last pushed 2026-12-12. Counts drift over time.
- The install commands are not documented in the repo README, which covers the Payload framework rather than the skills; the skills.sh listing is the distribution path.
- e2e-write-visual-test carries an install count but has no directory in the current tree, so its behavior is not documented in the repository.
- Three of 10 sampled verdicts carry a Fail cell on Snyk (payload, triage-ci-flake, record-pr-demo), so production use should wait on a closer review of those skills.
- The core `payload` skill lives under `packages/payload/skills/payload/` while the eight maintenance skills live under `.agents/skills/`, so the skills are split across two directory trees.

## Related

- [Payload CMS Skills - Schema and Migration Setup](/hermes/skills/catalog/payloadcms-skills-setup)
- [Contentful Skills - Headless CMS Agent Setup](/hermes/skills/catalog/contentful-skills-setup)
- [Vinext - Next.js on Vite Migration Skill Setup](/hermes/skills/catalog/cloudflare-vinext-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load the `payload` skill first; it is the reference the rest of the framework's behavior hangs off.
- Run `npx skills add payloadcms/payload --list` to see the current skill names before installing individually.
- If you clone the repo directly, point your agent skills path at `.agents/skills/` for the maintenance skills and `packages/payload/skills/` for the core skill.
- Re-check the three Snyk-Fail skills (payload, triage-ci-flake, record-pr-demo) on skills.sh before production use.
- Start new projects with `pnpx create-payload-app@latest`, then add the skills for agent work on the resulting codebase.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
