---
title: "Vue and Nuxt Best Practices - Skills Setup Guide"
description: "vinayakkulkarni/vue-nuxt-best-practices: 0.8K combined installs across 5 listings; Vue and Nuxt best practices for AI agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vinayakkulkarni-vue-nuxt-best-practices-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "vue", "nuxt", "best practices"]
---

# Vue and Nuxt Best Practices - Setup Guide

**Source:** [vinayakkulkarni/vue-nuxt-best-practices](https://www.skills.sh/vinayakkulkarni/vue-nuxt-best-practices) via skills.sh - 0.8K combined installs across 5 indexed listings; first seen Dec 18, 2026 (evening sweep)
**GitHub:** 42 stars, MIT license, `main` branch, last pushed 2026-12-12, 5 skill directories under `skills/<name>/SKILL.md` with rule files and build scripts (168 files).
**Category:** Frontend best practices / Vue and Nuxt
**Quality Tier:** 🟠 Orange. 5 of 5 sampled skills, 3 scanners each: 14 Pass, 0 Warn, 1 Fail.

Vue and Nuxt Best Practices is a collection of AI agent skills by Vinayak Kulkarni for building fast, maintainable Vue.js and Nuxt applications. Each skill bundles a SKILL.md plus a rules directory of individual best-practice files that agents read on demand.

The five skills split across the stack: vue-best-practices covers reactivity and component performance, nuxt-best-practices covers data fetching, SSR and server routes, nuxt-seo-best-practices covers Cloudflare-deployed SEO, nuxt-geo-best-practices covers Generative Engine Optimization for AI citations, and nuxt-agent-ready-best-practices makes a site operable by autonomous agents.

## Installation

The README's recommended install is the skills CLI:

```bash
npx skills add vinayakkulkarni/vue-nuxt-best-practices
```

To install a single skill or list what is available:

```bash
npx skills add vinayakkulkarni/vue-nuxt-best-practices --skill vue-best-practices
npx skills add vinayakkulkarni/vue-nuxt-best-practices --list
```

The README also documents clone-and-copy and git-submodule installs for non-CLI setups.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| nuxt-best-practices | 393 | Nuxt 4 performance and architecture guidelines: data fetching, server routes, auto-imports, rendering modes and state. |
| vue-best-practices | 250 | Vue.js reactivity, components, computed, watchers and Composition API performance patterns. |
| nuxt-seo-best-practices | 78 | Nuxt SEO for Cloudflare: OG image generation, JSON-LD, meta tags and Nitro config. |
| nuxt-geo-best-practices | 57 | Nuxt Generative Engine Optimization: llms.txt, AI crawler access and entity clarity for AI citations. |
| nuxt-agent-ready-best-practices | 42 | Make a site operable by autonomous agents: MCP, WebMCP, API catalog and skill discovery. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Vue and Nuxt have enough footguns (destructuring reactive refs, v-if with v-for, barrel exports that bloat bundles, non-unique fetch keys) that a curated ruleset beats re-deriving them per task. Each skill splits its guidance into individual rule files the agent can load only when relevant, which keeps context small on big codebases.

Two of these skills reach beyond conventional frontend work. nuxt-geo-best-practices encodes the evidence-backed GEO levers from the KDD 2024 paper (statistics, citations and quotations lift visibility by roughly 40 percent), which is directly useful for builders who want their Nuxt sites cited by ChatGPT, Perplexity and AI Overviews. nuxt-agent-ready-best-practices targets the newer axis of agent operability: RFC 8288 Link headers, RFC 9727 API catalogs, WebMCP and MCP Server Cards.

The honesty trap the agent-ready skill documents (never publish discovery for services that do not exist) is worth carrying into any agent-facing work.

## Usage

| You say | What happens |
|---|---|
| "Optimize this Vue component" | Loads vue-best-practices and applies reactivity and component rules. |
| "Set up data fetching with useFetch in Nuxt" | Loads nuxt-best-practices for fetch keys, transforms and SSR patterns. |
| "Generate OG images on Cloudflare" | Loads nuxt-seo-best-practices for Satori and Workers config. |
| "Get our site cited by ChatGPT" | Loads nuxt-geo-best-practices for llms.txt, crawler access and JSON-LD. |
| "Make our site operable by agents" | Loads nuxt-agent-ready-best-practices for discovery, MCP and auth guidance. |
| "Create an SSR-safe server route" | Loads nuxt-best-practices for validated input and runtime config. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/vinayakkulkarni/vue-nuxt-best-practices/main/skills/vue-best-practices/SKILL.md | head -12
```

Each skill directory also carries a metadata.json, package.json and a scripts/validate.ts for build-time validation.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| nuxt-best-practices | Pass | Pass | Fail |
| vue-best-practices | Pass | Pass | Pass |
| nuxt-seo-best-practices | Pass | Pass | Pass |
| nuxt-geo-best-practices | Pass | Pass | Pass |
| nuxt-agent-ready-best-practices | Pass | Pass | Pass |

The sample covers 5 of 5 indexed listings. Every listing carries a Pass on the Gen Agent Trust Hub and Socket; nuxt-best-practices carries a Fail on Snyk and the other four Pass. Review nuxt-best-practices before production use.

## Limitations

- Snapshot data, verified 2026-12-18: 820 combined installs across 5 indexed listings; 42 GitHub stars; MIT license; last pushed 2026-12-12. Counts drift over time.
- nuxt-best-practices carries a Snyk Fail; read the security page before trusting it in production.
- The README targets Claude Code and its slash-command invocations; the SKILL.md layer is readable by other agents, but slash commands are a Claude Code convention.
- Rules are tagged by impact (CRITICAL, HIGH, MEDIUM) and read on demand, so agent behavior depends on which rule files it chooses to load.
- The GEO and agent-ready skills assume a Nuxt/Cloudflare deployment context and read naturally only there.

## Related

- [NestJS Best Practices - 40-Rule Agent Skill Setup Guide](/hermes/skills/catalog/agent-nestjs-skills-setup)
- [Agents Inc Skills - Atomic Skills Marketplace Setup](/hermes/skills/catalog/agents-inc-skills-setup)
- [Allen Eubank Claude Code - Best-Practices Skills Setup](/hermes/skills/catalog/alleneubank-claude-code-setup)
- [Angular Best Practices - Agent Rules and Library Skills](/hermes/skills/catalog/angular-best-practices-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the full suite with the bare command, or pick one skill with --skill to keep context small.
- Use --list to confirm available skill names before a targeted install.
- The GEO and agent-ready skills share primitives (robots.txt, llms.txt, sitemap); install both to cover AI citation and agent operation.
- Each skill builds its rule bundle with scripts/build.ts and validates with scripts/validate.ts before trusting a fork.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
