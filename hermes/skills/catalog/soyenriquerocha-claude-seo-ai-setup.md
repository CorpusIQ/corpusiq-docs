---
title: "Claude SEO AI - GEO and AEO Audit Toolkit Setup"
description: "Setup guide for soyenriquerocha/claude-seo-ai: 7.5K combined installs across 34 listings; two-score SEO and AI-search audit plus opt-in fixer."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/soyenriquerocha-claude-seo-ai-setup/"
robots: "index,follow"
last_updated: "2026-12-12"
tags: ["hermes skill", "agent skill", "skill setup", "seo", "geo", "aeo", "claude code"]
---

# Claude SEO AI - Setup Guide

**Source:** [soyenriquerocha/claude-seo-ai](https://www.skills.sh/soyenriquerocha/claude-seo-ai) via skills.sh - 7.5K combined installs across 34 indexed listings; first seen Dec 12, 2026 (Dec 12, 2026 morning sweep)

**GitHub:** 90 stars, MIT license, `main` branch, last pushed 2026-12-10. Thirty-four SKILL.md files under `skills/`: five command skills (audit, compare, fix, geo, score) plus 29 `seo-*` module skills, alongside five agent subagents, two PreToolUse hooks, and a zero-dependency Node acquisition layer under `scripts/`.

**Category:** SEO and AI-search (GEO/AEO) auditing and fixing for Claude Code

**Quality Tier:** 🟡 Beta - 0 Fail cells and 16 Warn cells across 20 sampled verdicts.

soyenriquerocha/claude-seo-ai audits any website on two independent axes: classic Search SEO and AI Visibility (GEO/AEO). Every audit returns two separate 0-100 scores, never blended, plus an evidence-backed report persisted to disk, so a page that ranks well in Google but is uncitable by ChatGPT, Perplexity, Google AI Overviews, Gemini, or Claude gets caught instead of missed. The toolkit is built for 2026-2027, works offline at Tier 0, and ships an opt-in fixer that writes only after explicit per-change confirmation.

The suite splits into five read-only command skills (audit, geo, score, compare) and one gated writer (fix), backed by 29 focused SEO modules that cover crawlability, indexability, structured data, on-page meta, AI-crawler access, E-E-A-T, Core Web Vitals, ecommerce, local, and international signals.

## Installation

As a Claude Code plugin (recommended, includes the scripts layer):

```text
/plugin marketplace add soyenriquerocha/claude-seo-ai
/plugin install claude-seo-ai@claude-seo-ai
/reload-plugins
```

Cross-agent (Cursor, Codex, Gemini CLI, Windsurf) via Vercel Skills, skills only:

```text
npx skills add soyenriquerocha/claude-seo-ai
```

The plugin works fully offline (Tier 0, no keys). The skills-only channel ships the Markdown but not the `scripts/` acquisition layer.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| seo-schema-jsonld | 258 | Audit and generate Tier-1 JSON-LD structured data: Article, Organization, Person, Product, BreadcrumbList, and more. |
| audit | 246 | Full SEO and AI-search audit: two 0-100 scores plus a prioritized, evidence-backed report. Read-only. |
| geo | 245 | Score only AI-search visibility (GEO/AEO): extractability, fact density, AI-crawler access, and citability. |
| fix | 245 | Opt-in fixer: apply safe SEO and AI-search fixes from a persisted audit, dry-run preview first. |
| seo-sitemaps | 243 | Audit and generate XML sitemaps and discovery files; check robots.txt referencing and canonical consistency. |
| seo-orchestrator | 242 | Runs the full audit pipeline: acquire, detect platform and vertical, run checks, merge findings, present scores. |
| seo-international | 242 | Audit and generate hreflang annotations for multilingual sites. |
| seo-ai-crawlers | 242 | Audit AI-crawler access and Google AI-feature eligibility; generate a robots.txt preset. Module M14. |
| score | 242 | Recompute and display the two scores from a persisted audit without re-crawling. |
| seo-meta-onpage | 240 | Audit and generate the document head: title, meta description, viewport, charset, and lang. |
| seo-internal-linking | 240 | Audit internal-link topology and semantic HTML; propose source-to-target link insertions. |
| seo-local | 239 | Audit and generate Local SEO signals: LocalBusiness JSON-LD, NAP, geo, and opening hours. |
| seo-core-web-vitals | 239 | Measure LCP, INP, and CLS against p75 field thresholds; advisory remediation. Module M15. |
| seo-eeat | 238 | Audit E-E-A-T and trust signals; generate Person and Organization trust JSON-LD. |
| seo-crawlability | 238 | Audit and generate robots.txt and general crawl access for Googlebot and Bingbot. Module M1. |
| seo-geo-factdensity | 237 | Measure fact density and sourcing; flag claims made without a supporting stat or source. Module M12. |
| seo-geo-answerblocks | 237 | Audit and generate answer-extractable content blocks. Module M11. |
| seo-ecommerce | 237 | Audit product structured data and agentic-commerce readiness. Module M18. |
| seo-crawl-render | 237 | Acquire a page into the shared snapshot: status chain, headers, raw HTML, optional rendered DOM. |
| seo-mobile | 236 | Audit mobile-friendliness: viewport, tap targets, base font, and content parity. Module M7b. |
| seo-indexability | 236 | Audit indexability, canonical, and site health. Module M2/M3. |
| seo-vertical-detect | 235 | Detect the site vertical (ecommerce, docs) to gate conditional checks. |
| seo-social-cards | 235 | Audit and generate OG and Twitter card metadata. Module M8. |
| seo-score | 235 | Re-score a persisted run or a saved findings JSON file. |
| seo-rendering | 235 | Audit CSR/SSR/SSG rendering and the raw-vs-rendered delta. Module M4. |
| seo-images-media | 235 | Audit images and alt text. Module M9. |
| seo-headings-structure | 234 | Audit heading structure. Module M7c. |
| seo-freshness | 234 | Audit content freshness signals. Module M13. |
| seo-entity-linking | 234 | Audit entity and sameAs links. Module M6. |
| seo-ai-discovery | 105 | Audit AI discovery files and agent endpoints. Module M21, weight 0. |
| seo-agent-readiness | 105 | Check whether a scripted agent can read and operate the page from HTML alone. Module M22. |
| seo-fix-apply | 103 | Git-aware fix application protocol: branch, dry-run, and rollback for the fixer. |
| compare | 103 | Diff two persisted audits or two URLs, including a gap query. |
| seo-platform-detect | 102 | Detect the platform and framework to route fixes to the matching adapter. |

All 34 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

SEO and AI-search visibility have split into two different skills, and most tooling only measures the first. This suite gives a Hermes agent both at once: the audit command returns two independent 0-100 scores from the same crawl, so a page that ranks well but is uncitable by ChatGPT, Perplexity, or Google AI Overviews is caught instead of missed.

Because every audit is persisted to disk, the follow-up commands score, compare, and fix work from evidence rather than from the last run in memory. The fixer is opt-in and dry-run by default, with a single writer subagent as the only component that can write, so an agent can propose changes without being able to apply them silently. That split between read-only auditors and one gated writer is a pattern worth copying: it keeps a helpful agent from becoming a destructive one.

The deterministic scripts layer matters too. Twenty-five checks run with no model in the loop and never throw, so the audit is reproducible and the model's judgment is reserved for interpretation rather than measurement.

## Usage

| You say | What happens |
|---|---|
| "Audit this site for SEO and AI search" | The audit command crawls the site and returns two 0-100 scores (Search SEO + AI Visibility) with a prioritized, evidence-backed report. |
| "Will AI engines cite this page?" | The geo command scores only AI-search visibility: extractability, fact density, AI-crawler access, and citability. |
| "Re-show the scores from my last audit" | The score command recomputes the two scores from the persisted run without re-crawling. |
| "Fix the issues you found" | The fix command applies safe, deterministic fixes through the matching adapter, dry-run first and writing only after per-change confirmation. |
| "Compare staging against production" | The compare command diffs two persisted audits or two URLs. |
| "Audit just the JSON-LD on this page" | seo-schema-jsonld validates and generates Tier-1 structured data for the page. |

## Verification

Confirm the skills landed in the agent skills directory after install, and probe one SKILL.md on the `main` branch before reviewing (returns 200):

```bash
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/soyenriquerocha/claude-seo-ai/main/skills/seo-schema-jsonld/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified Dec 12, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| seo-schema-jsonld | Pass | Pass | Warn |
| audit | Pass | Pass | Warn |
| geo | Pass | Pass | Warn |
| fix | Pass | Pass | Pass |
| seo-sitemaps | Pass | Pass | Pass |
| seo-orchestrator | Pass | Pass | Warn |
| seo-international | Pass | Pass | Warn |
| seo-ai-crawlers | Pass | Pass | Warn |
| score | Pass | Pass | Pass |
| seo-meta-onpage | Pass | Pass | Warn |
| seo-internal-linking | Pass | Pass | Warn |
| seo-local | Pass | Pass | Warn |
| seo-core-web-vitals | Pass | Pass | Pass |
| seo-eeat | Pass | Pass | Warn |
| seo-crawlability | Pass | Pass | Warn |
| seo-geo-factdensity | Pass | Pass | Warn |
| seo-geo-answerblocks | Pass | Pass | Warn |
| seo-ecommerce | Pass | Pass | Warn |
| seo-crawl-render | Pass | Pass | Warn |
| seo-mobile | Pass | Pass | Warn |

The sample covers 20 of the 34 indexed listings.

## Limitations

- Snapshot data, verified Dec 12, 2026: 7,454 combined installs across 34 indexed listings; 90 GitHub stars; MIT; last pushed 2026-12-10. Counts drift over time.
- Nothing in the suite is a runaway hit: every listing carries between 102 and 258 installs, so the value is in the full pipeline rather than one skill.
- Only 20 of 34 listings were sampled for security verdicts; the other 14 have no published verdict.
- The skills-only install channel (`npx skills add`) ships the Markdown skills but not the `scripts/` acquisition layer; full offline auditing needs the Claude Code plugin channel.
- The git-aware behavior of the fixer is instructed in the SKILL.md files, not code-enforced; the adapters, ticket expiry, and PreToolUse hooks are code, but the git-worktree discipline is documentation.

## Related

- [GEO Skills - AI Visibility Audit and Fix Suite Setup](/hermes/skills/catalog/cognitic-labs-geoskills-setup)
- [GEO SEO Claude - Generative Engine Optimisation](/hermes/skills/catalog/geo-seo-claude-setup)
- [SE Ranking SEO Skills - 32 SEO Workflow Skills Setup](/hermes/skills/catalog/seo-skills-setup)
- [Ecommerce SEO Audit Skill - Storefront SEO Setup](/hermes/skills/catalog/affilino-ecommerce-seo-audit-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install through the Claude Code plugin channel to get the `scripts/` acquisition layer, not just the Markdown skills.
- Start with the read-only audit and geo commands; nothing writes until you invoke fix.
- Keep `--render static` (the default) so a run never launches a browser unless you ask.
- Run fix with `--dry-run` first and read the per-change tickets; nothing goes live by default.
- Use score and compare against persisted runs instead of re-auditing, to save crawls.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
