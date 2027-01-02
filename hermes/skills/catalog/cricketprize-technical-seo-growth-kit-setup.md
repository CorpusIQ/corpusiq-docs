---
title: "CricketPrize Technical SEO Growth Kit - Setup Guide"
description: "cricketprize/technical-seo-growth-kit: 115.1K combined installs across 4 listings; production technical SEO and landing-page skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cricketprize-technical-seo-growth-kit-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "technical seo", "structured data", "landing pages"]
---

# CricketPrize Technical SEO Growth Kit - Setup Guide

**Source:** [cricketprize/technical-seo-growth-kit](https://www.skills.sh/cricketprize/technical-seo-growth-kit) via skills.sh - 115.1K combined installs across 4 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 25 stars, MIT license, `main` branch, last pushed 2027-01-02, four skills under `skills/<name>/SKILL.md` each with a `references/` checklist and a `scripts/` baseline inspector, 34 files.
**Category:** Programmatic technical SEO and growth engineering (structured data, canonical URLs, hreflang, landing pages, marketing attribution)
**Quality Tier:** 🟠 Orange. 4 of 4 sampled skills, 3 scanners each: 6 Pass, 0 Warn, 6 Fail.

cricketprize/technical-seo-growth-kit ships four production Agent Skills for programmatic technical SEO and growth: technical-seo, seo-kit, landing-page and marketing. Each skill bundles a read-only Node.js workspace baseline inspector plus architecture boundary rules and a pre-release verification checklist, targeting Claude Code, Cursor, Codex and Windsurf.

The diagnostics path is deliberately zero-dependency: the inspectors need only Node.js standard library, and each skill covers a distinct slice of the SEO stack so an agent can install just the one a job needs.

## Installation

Install the full repository and run the technical-seo baseline check, or install two skills together:

```bash
npx -y skills add CricketPrize/technical-seo-growth-kit -y && node .agents/skills/technical-seo/scripts/check-technical-seo.mjs --json
npx -y skills add CricketPrize/technical-seo-growth-kit --skill technical-seo --skill seo-kit -y && node .agents/skills/technical-seo/scripts/check-technical-seo.mjs --json
```

Install a single skill by name with the `@<skill>` form:

```bash
npx -y skills add CricketPrize/technical-seo-growth-kit@technical-seo -y && node .agents/skills/technical-seo/scripts/check-technical-seo.mjs --json
```

Each bundled inspector also supports `--strict`, `--schema` and `--cwd <dir>` for pre-commit or CI use.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| landing-page | 32,060 | Production landing-page architecture: Core Web Vitals targets, semantic conversion hierarchy, progressive forms and zero-hydration static delivery. |
| marketing | 31,991 | Production marketing patterns: first-party conversion attribution, canonical UTM governance, event_id deduplication and consent-gated PII hashing. |
| technical-seo | 25,521 | Production technical SEO: self-referencing canonicals, hreflang clusters, JSON-LD graph validation, crawl-budget governance and Core Web Vitals signals. |
| seo-kit | 25,517 | Production SEO kit: XSS-safe Schema.org JSON-LD graphs, normalized canonical URLs, reciprocal hreflang links and 50k-capped sitemap shards. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Technical SEO is full of exact rules (self-referencing canonicals, bidirectional hreflang, crawl budget, sitemap shard caps) that are easy for an agent to get subtly wrong and hard to notice until rankings or indexing break. These skills turn those rules into deterministic guidance plus a read-only inspector that reports the workspace baseline as JSON, so an agent can verify its own output instead of trusting its memory.

The zero-dependency baseline is the practical win: the inspectors need only Node.js, so a Hermes agent can run a diagnostic before and after an edit without installing a crawl suite. The four-skill split also keeps context focused, since an agent can load only the landing-page or marketing skill a job needs rather than a large combined bundle.

## Usage

| You say | What happens |
|---|---|
| "Audit my canonical URLs" | Loads technical-seo and checks self-referencing canonicals and hreflang clusters against the workspace baseline. |
| "Generate JSON-LD for my product pages" | Loads seo-kit and emits XSS-safe Schema.org graphs with normalized canonical URLs. |
| "Speed up my landing page" | Loads landing-page and applies Core Web Vitals targets and zero-hydration static delivery rules. |
| "Set up conversion tracking" | Loads marketing and applies first-party attribution with canonical UTM governance and consent-gated PII hashing. |
| "Check my SEO before I ship" | Runs the bundled baseline inspector with --json and reports any architecture or verification drift. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/cricketprize/technical-seo-growth-kit/main/skills/technical-seo/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/cricketprize/technical-seo-growth-kit/main/skills/seo-kit/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and run the bundled inspector to see the workspace baseline.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| landing-page | Fail | Pass | Fail |
| marketing | Fail | Pass | Fail |
| technical-seo | Fail | Pass | Pass |
| seo-kit | Fail | Pass | Pass |

All four sampled skills fail the Gen Agent Trust Hub check, and landing-page and marketing also fail Snyk, while Socket passes all four. The Fail verdicts are worth reviewing on the skills.sh security pages before production use, since the install path runs Node.js scripts.

## Limitations

- Snapshot data, verified 2027-01-02: 115,089 combined installs across 4 indexed listings; 25 GitHub stars; MIT; last pushed 2027-01-02. Counts drift over time.
- The workspace inspectors are read-only baseline checks; they report violations rather than fixing them.
- The install commands use the README's CricketPrize casing while the skills.sh source is lowercase cricketprize.
- Each skill bundles its own node_modules copy, so the repository is larger than the four SKILL.md files alone suggest.

## Related

- [Claude SEO - 31-Skill Universal SEO Suite Setup](/hermes/skills/catalog/claude-seo-setup)
- [GEO SEO Claude - Generative Engine Optimisation](/hermes/skills/catalog/geo-seo-claude-setup)
- [SEO GEO Claude Skills - 20-Skill SEO & Generative](/hermes/skills/catalog/seo-geo-claude-skills-setup)
- [Claude SEO AI - GEO and AEO Audit Toolkit Setup](/hermes/skills/catalog/claude-seo-ai-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one skill with `@<name>` first and read its baseline report before committing to the full repository.
- Run the bundled inspector with `--json` in CI so every PR gets a deterministic workspace baseline diff.
- Keep the landing-page and marketing skills separate: they cover different slices of the funnel and load faster individually.
- The inspectors need only Node.js, so they run in any agent sandbox without extra dependencies.
- Review the Gen Agent Trust Hub Fail verdicts on skills.sh before running the install scripts in a shared environment.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
