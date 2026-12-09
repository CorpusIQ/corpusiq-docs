---
title: "AI Agent Skills - TypeScript and SEO Workflow Suite"
description: "enderpuentes/ai-agent-skills: 1.9K combined installs across 19 indexed listings; TypeScript, Tailwind, Zod and SEO workflow skills for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/enderpuentes-ai-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skill setup", "typescript", "seo", "web development"]
---

# AI Agent Skills - Setup Guide

**Source:** [enderpuentes/ai-agent-skills](https://www.skills.sh/enderpuentes/ai-agent-skills) via skills.sh - 1.9K combined installs across 19 indexed listings; first seen December 8, 2026 (Dec 8 evening sweep)

**GitHub:** [enderpuentes/ai-agent-skills](https://github.com/enderpuentes/ai-agent-skills), 3 stars, no LICENSE file (individual skill directories ship their own LICENSE.md files), branch main, last pushed 2026-10-01, not archived. Skills live at the repository root, one directory per listing; gsap and shadcn-ui live under deprecated/.

**Category:** TypeScript, Tailwind, Zod and SEO/AEO workflow skills for coding agents.

**Quality Tier:** 🟠 Orange - 18 of 19 sampled listings pass all three scanners; llms-txt fails the Gen Agent Trust Hub. No LICENSE file at the repo root.

enderpuentes/ai-agent-skills is a 19-skill collection following the skills.sh spec, grouped into tooling (git, commits, code review), productivity, styling, UI and animation, language and validation, performance, testing, and SEO and AEO. The leader, pagespeed-insights, sits at 1,200 installs while most others are in the tens.

Skills live at the repository root so npx skills add --skill <name> works directly. Two listings (gsap and shadcn-ui) live under a deprecated/ directory. Individual skill directories carry their own LICENSE.md files, but the repo root has no LICENSE; the README notes two skills were included as MIT with permission.

## Installation

The README installs skills one at a time with --skill:

```bash
npx skills add https://github.com/EnderPuentes/ai-agent-skills --skill pagespeed-insights
npx skills add https://github.com/EnderPuentes/ai-agent-skills --skill typescript
npx skills add https://github.com/EnderPuentes/ai-agent-skills --skill tailwind-css
```

The skills.sh listing offers the same install by owner/repo:

```bash
npx skills add enderpuentes/ai-agent-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pagespeed-insights | 1,200 | Audit web pages against PageSpeed Insights guidelines: Core Web Vitals, lab and field data, and optimization checklists. |
| conventional-commits | 81 | Generate and validate Conventional Commits messages, with a reference for commit types and SemVer correlation. |
| tailwind-css | 75 | Set up and use Tailwind CSS v4 (Next.js App Router, Vite, or CLI), theming via @theme with no tailwind.config.js. |
| typescript | 62 | Type-safe JavaScript: types, interfaces, generics, narrowing, tsconfig, modules, and strict mode. |
| zod | 60 | TypeScript-first validation with Zod: primitives, objects, unions, refinements, transform, and z.infer. |
| shadcn-ui | 56 | Install and use shadcn/ui with Tailwind v4 and Next.js, Vite, or manual setup (lives under deprecated/). |
| jsdoc | 53 | Write and maintain JSDoc comments for JS/TS APIs, with core tags and CLI generation. |

The remaining 12 indexed listings range from 4 to 44 installs (gsap 44, under deprecated/; split-commit 39; grill-me and code-review 36 each; llms-txt 28; json-ld and anti-cliche-agent 27 each; storybook and sitemap 26 each; clinical-tone 25; axe-playwright 5; playwright-test 4).

## Why This Matters for Hermes Agents

enderpuentes/ai-agent-skills is a compact, mostly-Pass toolkit of coding-agent primitives: TypeScript, Zod, Tailwind v4, JSDoc, and Conventional Commits on the engineering side, and sitemap, JSON-LD, and llms.txt on the SEO/AEO side. Its discipline is one skill per topic with a lean SKILL.md plus a separate reference.md for deep doc links, so the agent pays context only for the topic it actually needs. The SEO trio is deliberately format-specific (sitemap for crawlers, JSON-LD for rich results, llms.txt for AI assistants), which is a useful framing for choosing the right tool. Two communication-guard skills (clinical-tone and anti-cliche) strip sycophancy and AI-writing tells from agent output, and a Playwright pair (playwright-test and axe-playwright) covers E2E and accessibility. Adoption is concentrated on pagespeed-insights at 1,200 installs, so most of the suite is lightly used community work rather than battle-tested. For Hermes agents building web apps, it is a focused starting kit with an unusual AEO angle.

## Usage

| You say | What happens |
|---|---|
| Set up Tailwind v4 in this Next.js project | tailwind-css guides @theme configuration with no tailwind.config.js. |
| Audit my page performance | pagespeed-insights applies Core Web Vitals thresholds, lab and field data, and an optimization checklist. |
| Write a valid commit message | conventional-commits generates a Conventional Commits message with the right type and scope. |
| Add structured data for rich results | json-ld adds schema.org JSON-LD and walks the validation workflow. |
| Add an llms.txt for AI assistants | llms-txt builds an llms.txt per llmstxt.org for AEO/GEO. |
| Add accessibility tests to Playwright | axe-playwright wraps @axe-core/playwright scans with WCAG tag filtering. |
| Define a validation schema for this API | zod defines the schema with z.infer static inference and safeParse. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/EnderPuentes/ai-agent-skills/main/pagespeed-insights/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/EnderPuentes/ai-agent-skills/main/deprecated/shadcn-ui/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/enderpuentes/ai-agent-skills
```

All three resolve (200). Skills live one directory per listing at the repo root on branch main; gsap and shadcn-ui sit under deprecated/.

## Security

skills.sh verdicts for sampled skills (verified December 8, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pagespeed-insights | Pass | Pass | Pass |
| conventional-commits | Pass | Pass | Pass |
| tailwind-css | Pass | Pass | Pass |
| typescript | Pass | Pass | Pass |
| zod | Pass | Pass | Pass |
| shadcn-ui | Pass | Pass | Pass |
| jsdoc | Pass | Pass | Pass |
| gsap | Pass | Pass | Pass |
| split-commit | Pass | Pass | Pass |
| grill-me | Pass | Pass | Pass |
| code-review | Pass | Pass | Pass |
| llms-txt | Fail | Pass | Pass |
| json-ld | Pass | Pass | Pass |
| anti-cliche-agent | Pass | Pass | Pass |
| storybook | Pass | Pass | Pass |
| sitemap | Pass | Pass | Pass |
| clinical-tone | Pass | Pass | Pass |
| axe-playwright | Pass | Pass | Pass |
| playwright-test | Pass | Pass | Pass |

19 of 19 listings sampled: llms-txt is the only Fail (Gen Agent Trust Hub); every other listing passes all three scanners.

## Limitations

- Snapshot data, verified December 8, 2026: 1,910 combined installs across 19 indexed listings; 3 GitHub stars; no LICENSE file; last pushed 2026-10-01. Counts drift over time.
- Adoption is concentrated: pagespeed-insights leads at 1,200 installs while the other 18 listings sit at 81 or fewer, so most of the suite is lightly used.
- Two listings live under deprecated/: gsap and shadcn-ui (shadcn-ui still carries 56 installs).
- No LICENSE file at the repo root; individual skill directories ship their own LICENSE.md files and the README notes two skills were included as MIT with permission.
- The indexed listing anti-cliche-agent maps to the anti-cliche/ directory, so install it with --skill anti-cliche.
- llms-txt carries a Gen Agent Trust Hub Fail, the only non-Pass verdict in the sample.

## Related

- [React Frontend Skills - PyModel Suite Setup](/hermes/skills/catalog/pymodel-react-frontend-skills-setup)
- [SE Ranking SEO Skills - 32 SEO Workflow Skills Setup](/hermes/skills/catalog/seo-skills-setup)
- [Claude Code Marketing Skills - SEO and Ads Suite Setup](/hermes/skills/catalog/claude-code-marketing-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill at a time with --skill <name>; the README groups commands by category (tooling, productivity, styling, SEO and AEO).
- Pick the one format-specific SEO skill for the task: sitemap for crawlers, json-ld for rich results, llms-txt for AI assistants.
- Skip the deprecated/ skills (gsap, shadcn-ui) for new work unless you specifically need them.
- Read each skill's reference.md for official doc links when you need depth, keeping the SKILL.md lean in context.
- Pair clinical-tone with anti-cliche to strip sycophancy and AI-writing tells from agent output.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
