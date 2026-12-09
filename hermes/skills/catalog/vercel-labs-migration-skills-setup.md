---
title: "Vercel Migration Skills - CRA to Next.js Setup"
description: "vercel-labs/migration-skills: 1.0K combined installs across 1 indexed listing; a 148-rule guide for migrating Create React App apps to Next.js 16."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vercel-labs-migration-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skill setup", "next.js", "migration", "react"]
---

# Vercel Migration Skills - Setup Guide

**Source:** [vercel-labs/migration-skills](https://www.skills.sh/vercel-labs/migration-skills) via skills.sh - 1.0K combined installs across 1 indexed listing; first seen December 8, 2026 (Dec 8 evening sweep)

**GitHub:** [vercel-labs/migration-skills](https://github.com/vercel-labs/migration-skills), 14 stars, no LICENSE file, branch main, last pushed 2026-01-30, not archived. The repo ships one skill at cra-to-next-migration/SKILL.md plus 148 rule files under cra-to-next-migration/rules/ (149 files total, no root README).

**Category:** Create React App to Next.js migration reference skill.

**Quality Tier:** 🟡 Beta - the single listing passes all three scanners (Gen Agent Trust Hub, Socket, Snyk), but the repo has no LICENSE file, 14 stars, and a community-authored SKILL.md under the vercel-labs org.

vercel-labs/migration-skills is a single-skill repo from the Vercel Labs organization: a 148-rule reference guide for migrating Create React App projects to Next.js 16. The rules span 17 categories prioritized by migration impact, from project setup, routing and data fetching (CRITICAL) down to testing and build/deploy (LOW), plus 24 common gotchas.

The skill is a pure reference: it does not run commands, but points the agent at the rule files to read for each migration step, with CRA before and Next.js after code examples. The SKILL.md frontmatter declares a MIT license, but no LICENSE file ships in the repo.

## Installation

The repo has no README; the skills.sh listing carries the install command.

```bash
npx skills add vercel-labs/migration-skills
```

The guide pins Next.js 16.x or later (minimum ^16.0.0) and explicitly excludes 14.x and 15.x. Check the current latest before starting:

```bash
npm info next version
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| cra-to-next-migration | 995 | 148-rule CRA to Next.js 16 migration guide across 17 categories: routing, data fetching, components, styling, SEO, testing, build and deploy. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

CRA to Next.js migration is one of the most common and error-prone jobs a coding agent is handed: every React Router route, useEffect fetch, REACT_APP_ env var, CSS-in-JS block and react-helmet head tag has a Next.js counterpart with subtly different rules. This skill turns that job into a checklist of 148 rules across 17 categories, ordered by migration impact, so the agent reads only the rules its app actually needs instead of holding an entire migration handbook in context. Each rule ships a CRA before and Next.js after code pair plus gotchas, which is the right granularity for incremental, reviewable changes. The pre-migration grep checklist maps real codebase signals (socket.io, SCSS :export, SVG ReactComponent imports, Redux extraReducers) to the specific rules to read, and the post-migration checklist gives the agent an acceptance gate rather than a vague done. For Hermes agents, the reusable lesson is the structure itself: encode a migration as prioritized, independently readable rule files with before/after examples, not as one long prompt.

## Usage

| You say | What happens |
|---|---|
| Migrate this CRA app to Next.js | The agent reads the setup rules, then follows the documented order: routing, env vars, components, data fetching, styling, images, SEO, API routes, testing. |
| Convert my React Router routes to App Router | routing-basic-pages, routing-dynamic-routes and routing-catch-all-routes map route components to file-based routes; routing-link-component swaps Link and routing-programmatic-navigation swaps useNavigate. |
| Move my useEffect data fetches server-side | data-useeffect-to-rsc (Server Components), data-useeffect-to-ssr (getServerSideProps) and data-useeffect-to-ssg (getStaticProps) give the conversions. |
| Fix my REACT_APP_ environment variables | env-prefix-change renames them to NEXT_PUBLIC_ and env-server-only covers non-prefixed server vars. |
| Adopt next/image and next/font | images-next-image and images-required-dimensions replace img tags; fonts-next-font loads Google and local fonts with optimization. |
| Replace react-helmet with the Metadata API | seo-metadata-api, seo-opengraph, seo-twitter-cards, seo-sitemap and seo-robots migrate head metadata. |
| Prove the migration worked | The post-migration checklist covers dev/build/start, routes, hydration, PWA, and performance before the agent claims done. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/vercel-labs/migration-skills/main/cra-to-next-migration/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/vercel-labs/migration-skills
```

The SKILL.md and the skills.sh source page both resolve (200). The skill lives at cra-to-next-migration/SKILL.md on branch main.

## Security

skills.sh verdicts for sampled skills (verified December 8, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| cra-to-next-migration | Pass | Pass | Pass |

1 of 1 listings sampled; all three scanners Pass. The repo ships no LICENSE file, so treat redistribution terms as unspecified even though the SKILL.md frontmatter declares MIT.

## Limitations

- Snapshot data, verified December 8, 2026: 995 combined installs across 1 indexed listing; 14 GitHub stars; no LICENSE file; last pushed 2026-01-30. Counts drift over time.
- No LICENSE file in the repo: the SKILL.md frontmatter declares MIT, but the repo-level license field is empty, so redistribution terms are not formally pinned.
- The repo has no README; installation and usage detail comes from the SKILL.md and the skills.sh listing.
- The SKILL.md frontmatter sets author to community, so treat this as community-contributed content hosted under the vercel-labs org rather than an officially maintained Vercel product.
- The guide pins Next.js 16.x or later and excludes 14.x and 15.x; migrations to older Next.js majors are out of scope.
- The skill is reference-only: it does not execute migration steps, so an agent must still perform each change.

## Related

- [Vinext - Next.js on Vite Migration Skill Setup](/hermes/skills/catalog/cloudflare-vinext-setup)
- [Next.js 16 Agent Skills - Migration and Framework Setup](/hermes/skills/catalog/nextjs16-agent-skills-setup)
- [OpenReview Next.js Skills - Vercel Engineering Suite](/hermes/skills/catalog/openreview-next-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the pre-migration grep checklist first: it maps socket.io/ws, SCSS :export, SVG ReactComponent, REACT_APP_, Redux extraReducers, and /app/ paths to the exact rules to read.
- Migrate in the documented order (setup, routing, env, components, data, styling, images/fonts, SEO, API routes, testing).
- Pin Next.js to ^16.0.0 or later and confirm the latest with npm info next version before starting.
- Read only the rule files relevant to your app; each rule carries a CRA before/after pair plus gotchas.
- Use the post-migration verification checklist as the acceptance gate before claiming the migration is done.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
