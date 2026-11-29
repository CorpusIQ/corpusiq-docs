---
title: "Next.js Eval Skills - Pass Rate Suite Setup"
description: "wsimmonds/claude-nextjs-skills: 4.8K combined installs. Proof-of-concept Next.js skills that lift pass rates on the Next.js evals at nextjs.org/evals."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/wsimmonds-nextjs-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "nextjs", "app router", "vercel ai sdk"]
---

# Next.js Eval Skills - Setup Guide

**Source:** [wsimmonds/claude-nextjs-skills](https://www.skills.sh/wsimmonds/claude-nextjs-skills) via skills.sh - 4.8K combined installs across 9 indexed listings; first seen 2026-11-29 (Nov 29 morning sweep)

**GitHub:** [wsimmonds/claude-nextjs-skills](https://github.com/wsimmonds/claude-nextjs-skills) - 116 stars, MIT license, branch main, last pushed 2025-10-24; skills live as `<name>/SKILL.md` directories at the repo root, with ten skill folders shipped.

**Category:** Development

**Quality Tier:** 🟡 Yellow - MIT and 116 stars, but one of the nine sampled listings (vercel-ai-sdk) carries a Warn cell on Snyk; the other eight pass all three auditors.

wsimmonds/claude-nextjs-skills is a proof-of-concept set of Claude Skills by William Simmonds, built to test whether small, single-topic skills lift pass rates on the Next.js evals at nextjs.org/evals. The README reports a 32% baseline success rate for both Claude Haiku 4.5 and Claude Sonnet 4.5, rising to 78% and 76% on the skilled runs. Unlike the other Next.js skill guides in this catalog, this set exists specifically to raise eval pass rates rather than ship a general-purpose framework guide.

The skills.sh index lists nine of these skills at 4,817 combined installs. The repository tree ships ten skill folders; nextjs-anti-patterns is present in the tree but carries no install count on skills.sh.

## Installation

The skills.sh marketplace page documents one install command:

```bash
npx skills add wsimmonds/claude-nextjs-skills
```

The repo ships each skill as a plain `<name>/SKILL.md` directory at the repo root, so a subset can be added by copying the relevant folders into your agent's skills directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| nextjs-app-router-fundamentals | 2,208 | App Router fundamentals (Next.js 13+): migrating from Pages Router, layouts, routing and metadata. |
| nextjs-server-client-components | 366 | Choosing between Server and Client Components; covers useSearchParams, navigation, cookies and the use client directive. |
| vercel-ai-sdk | 350 | Vercel AI SDK v5 patterns: generateText, streamText, useChat, tool calling, embeddings and MCP integration. |
| nextjs-advanced-routing | 338 | Advanced App Router patterns: Route Handlers, Parallel and Intercepting Routes, Server Actions, error boundaries and streaming. |
| nextjs-client-cookie-pattern | 328 | A client component calling a server action to set cookies, the two-file pattern for auth and preferences. |
| nextjs-use-search-params-suspense | 316 | useSearchParams paired with a Suspense boundary and the use client directive in client components. |
| nextjs-server-navigation | 307 | Navigation in Server Components via the Link component and redirect(), without converting to client components. |
| nextjs-dynamic-routes-params | 306 | Dynamic routes and pathname params: the params prop and fetching resources by identifier. |

The remaining 1 indexed listing is nextjs-pathname-id-fetch (298 installs), a focused pattern for fetching data from URL parameters in server components.

## Why This Matters for Hermes Agents

This set is a clean, measurable case for skill ROI: the author built small single-topic skills and moved two Claude 4.5 models from a 32% baseline to 76-78% on a public benchmark. The granularity is the lesson worth copying, since each skill covers one App Router topic (server versus client components, dynamic routes, cookie writes through server actions, useSearchParams with Suspense) instead of one large framework guide. The server/client boundary skills encode the exact rules that trip up agents, such as useSearchParams requiring Suspense and the use client directive, and cookies and headers forcing server-side handling, which is the kind of constraint list that benefits from a small dedicated skill. The vercel-ai-sdk skill documents Vercel AI SDK v5 patterns including MCP integration, directly relevant to anyone wiring Hermes tools to model providers. The author's own closing caveat is worth carrying too: it is unclear whether the eval gains translate to better real-world code or are just better eval-passing, so treat this as an eval-tuning reference rather than a general framework guide.

## Usage

| You say | What happens |
|---|---|
| "Migrate this Pages Router app to the App Router" | Uses nextjs-app-router-fundamentals to walk layouts, routing and metadata. |
| "Should this be a Server or Client Component?" | Uses nextjs-server-client-components to choose the component type and add the right directives. |
| "Read the search query in a client component" | Uses nextjs-use-search-params-suspense to pair useSearchParams with a Suspense boundary. |
| "Set a cookie from this client form" | Uses nextjs-client-cookie-pattern to route the write through a server action. |
| "Stream a chat response with the Vercel AI SDK" | Uses vercel-ai-sdk for generateText, streamText and tool calling patterns. |
| "Add a redirect in a Server Component" | Uses nextjs-server-navigation for the Link component and redirect(). |
| "Fetch a product page by its [id]" | Uses nextjs-dynamic-routes-params or nextjs-pathname-id-fetch for the params prop and data fetch. |

## Verification

The skills live as `<name>/SKILL.md` directories at the repo root on branch main. Fetch one directly to review its frontmatter and instructions before installing:

```bash
curl -sL https://raw.githubusercontent.com/wsimmonds/claude-nextjs-skills/main/nextjs-app-router-fundamentals/SKILL.md
```

After a clone, list the repo root to confirm the set:

```bash
git clone --depth 1 https://github.com/wsimmonds/claude-nextjs-skills.git /tmp/claude-nextjs-skills
ls /tmp/claude-nextjs-skills/
```

Ten skill directories ship in the tree (nextjs-app-router-fundamentals, nextjs-server-client-components, vercel-ai-sdk, nextjs-advanced-routing, nextjs-client-cookie-pattern, nextjs-use-search-params-suspense, nextjs-server-navigation, nextjs-dynamic-routes-params, nextjs-pathname-id-fetch and nextjs-anti-patterns); nine of them are indexed on skills.sh.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| nextjs-app-router-fundamentals | Pass | Pass | Pass |
| nextjs-server-client-components | Pass | Pass | Pass |
| vercel-ai-sdk | Pass | Pass | Warn |
| nextjs-advanced-routing | Pass | Pass | Pass |
| nextjs-client-cookie-pattern | Pass | Pass | Pass |
| nextjs-use-search-params-suspense | Pass | Pass | Pass |
| nextjs-server-navigation | Pass | Pass | Pass |
| nextjs-dynamic-routes-params | Pass | Pass | Pass |
| nextjs-pathname-id-fetch | Pass | Pass | Pass |

Eight of the nine listings pass all three auditors; vercel-ai-sdk carries a Warn on Snyk. This guide is Yellow because of that Warn, so review the vercel-ai-sdk Snyk page before relying on it in production.

## Limitations

- Snapshot data, verified 2026-11-29: 4,817 combined installs across 9 indexed listings; 116 GitHub stars; MIT license; last pushed 2025-10-24. Counts drift over time.
- The repository ships ten skill folders, but skills.sh indexes nine; nextjs-anti-patterns has no install count in the index.
- This is a proof of concept, not a maintained product: last pushed 2025-10-24, and the README frames the set as an experiment in whether skills lift eval scores.
- The README documents no install instructions; the npx skills add command comes from the skills.sh marketplace page for this repo.
- The eval results are self-reported in the README and not independently verified, and the author notes it is unclear whether the gains generalize to real-world code.
- vercel-ai-sdk carries a Warn cell on Snyk, so review its Snyk page before production use.

## Related

- [Claude Code Next.js Skills - Next.js 16 and AI SDK Setup](/hermes/skills/catalog/claude-code-nextjs-skills-setup) - a different publisher's Next.js and AI SDK skill set.
- [Next.js Agent Skills - Official Vercel Skill Suite Setup](/hermes/skills/catalog/nextjs-agent-skills-setup)
- [Next.js Cache Architecture - Setup Guide](/hermes/skills/catalog/nextjs-cache-architecture-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read a skill's SKILL.md before installing; the curl path in Verification gives you the whole skill to review.
- Add only the skills that map to your task; the set is granular by design, so a single skill often suffices.
- Use nextjs-server-client-components and nextjs-use-search-params-suspense together when a prompt mentions useSearchParams, Suspense or navigation.
- Treat the README's eval numbers as a benchmark signal, not a correctness guarantee for your own codebase.
- Because nextjs-anti-patterns is unindexed, verify its SKILL.md in the tree before relying on it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
