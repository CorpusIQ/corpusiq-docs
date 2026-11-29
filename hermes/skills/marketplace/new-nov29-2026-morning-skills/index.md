---
title: "New Skills - November 29, 2026 Morning"
description: "Skills.sh sweep (Nov 29 morning): 15 guides, 365,714 combined installs across 118 listings, led by dotnet-agent-kit, UX Pilot frontend design and seedance2-api."
canonical: "https://www.corpusiq.io/docs/hermes/skills/marketplace/new-nov29-2026-morning-skills/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skills.sh", "sweep", "marketplace", "hermes agent"]
---

# New Skills - November 29, 2026 Morning Sweep

Sweep of [skills.sh](https://skills.sh) for Hermes-relevant agent skills, cross-referenced against the existing catalog.

The standing 20-query window returned 723 unique listings with 48 uncovered rows, 113 partial rows and no failed queries. Its largest uncovered row was 10 installs and its uncovered side was 139 installs across 29 sources, so the window held nothing convertible and a fresh topic probe did the discovery work.

This fire probed 320 lanes on axes the recent fires had not used: language and framework ecosystems (Rust, Go, Elixir, Kotlin, Swift, Ruby, Scala, Dart, and the JavaScript and Python frameworks), agent and AI infrastructure by name (MCP servers and gateways, vector stores, eval harnesses, prompt routers, serving stacks), industry verticals (agriculture, mining, utilities, maritime, aviation, rail, telecom, insurance claims, mortgage, legal operations, logistics), non-English business operations in 30 languages, role and task outcome phrases, and creative production tooling. It returned 14,495 unique rows across 6,371 sources with no failed lanes, 10,249 distinct skill names and 5,671 sources without a catalog page after a plain substring cross-reference over the 1,585 Markdown files in the skills tree.

The block that carried the batch was .NET: codewithmukesh/dotnet-agent-kit resolved at 201,634 installs across 65 listings, 47 times its probe reading of 4,263, and it alone accounts for 55 percent of the batch's install mass. The two largest remaining clusters were design work (UX Pilot frontend design at 96,621 on a single listing, Vercel Labs UI SDK at 8,106, a UI Designer single skill at 3,679 and unslop-ui at 2,924) and video generation prompts (seedance2-api at 11,992 and the Seedance 2.0 prompt skill at 3,734). One batch-wide diagnostic held again: ranking by probe rows orders the batch backwards, so every candidate here was sized by its own exact-source filter before it was drafted.

## Sweep Summary

| Metric | Value |
|---|---|
| Unique listings in the standing 20-query window | 723 |
| Uncovered rows in the standing window | 48 |
| Partial rows in the standing window | 113 |
| Failed standing-window queries | 0 |
| Top uncovered standing-window row | 10 installs |
| Uncovered install mass in the standing window | 139 |
| Fresh topic lanes completed | 320 |
| Probe rows collected | 14,495 |
| Distinct skill names in the probe | 10,249 |
| Distinct sources in the probe | 6,371 |
| Uncovered sources after cross-reference | 5,671 |
| Candidates packed and sized by exact source | 20 |
| Publishers published | 15 |
| Indexed listings behind those guides | 118 |
| Combined installs behind those guides | 365,714 |

## Published Guides

| Publisher | Combined | Listings | Tier |
|---|---:|---:|---|
| codewithmukesh/dotnet-agent-kit | 201,634 | 65 | Yellow |
| uxpilot-ai/frontend-design-skill | 96,621 | 1 | Yellow |
| hexiaochun/seedance2-api | 11,992 | 3 | Yellow |
| clhbid/agent-context | 8,372 | 10 | Yellow |
| vercel-labs/ui | 8,106 | 1 | Yellow |
| vercel/workflow | 6,399 | 6 | Yellow |
| wsimmonds/claude-nextjs-skills | 4,817 | 9 | Yellow |
| yoshiko-pg/difit | 4,428 | 2 | Yellow |
| dexhunter/seedance2-skill | 3,734 | 2 | Orange |
| daniel-dan-conrad/ui-designer-skill | 3,679 | 1 | Green |
| openzeppelin/openzeppelin-skills | 3,582 | 12 | Orange |
| aicodeking/leanrea | 3,569 | 1 | Yellow |
| vercel-labs/agent-eval | 3,261 | 3 | Green |
| felipebasurto/unslop-ui | 2,924 | 1 | Green |
| avdlee/core-data-agent-skill | 2,596 | 1 | Green |

Four guides are Green, nine Yellow and two Orange, and every Warn and Fail cell is named inside its own guide. The two Orange pages are the Seedance 2.0 prompt skill, where the English listing carries a Fail on Gen Agent Trust Hub while the Chinese listing passes all three auditors, and OpenZeppelin Skills, where one of the twelve sampled listings carries a Fail on Gen Agent Trust Hub and four carry Snyk Warn cells.

Topics the batch covers that the catalog handled thinly or not at all before: .NET 10 and C# 14 engineering standards, design-on-canvas workflows that sit inside an agent loop, the Vercel UI SDK behavior library, durable TypeScript workflows, Next.js App Router eval skills, local diff review, smart contract development across five chains, reverse engineering with plain CLI tools, and Apple Core Data.

## Held On Evidence

- equinor/fusion-skills, 40,671 installs across 38 listings: skills.sh serves the listings but the GitHub repository does not resolve on the REST repo endpoint, so there is no tree or README to ground a guide against. This is the second fire in a row it has been held for the same reason.
- 404kidwiz/claude-supercode-skills, 20,036 across 96 listings, and shajith003/awesome-claude-skills, 4,820 across 12 listings: the same unreachable-repository condition.
- beltsh/superpowers (1,203,545 across 21 listings), whytryharder/superpowers (195,813 across 15) and styleof/superpowers (7,008 across 6): forks of the inference.sh skills corpus that is already documented through the inference-sh and superpowers guides. The cross-reference tests the source string, so forks always read as uncovered.
- Sources that are documentation hosts rather than repositories (mintlify.com, evlog.dev, archify.si, modelscope.cn, docs.fish.audio) are excluded by the reachability check rather than counted as publishers.
- Deferred, not held: 0xdesign/design-plugin (2,209 across 1 listing) and delineas/astro-framework-agents (2,367 across 2 listings) both resolve cleanly and are queued for the next fire so this batch stays inside its size.

## Method Notes

The probe ran as four foreground slices of 80 lanes through one per-lane JSONL runner at 2.7 seconds per lane, which keeps every collected row on disk if a slice is interrupted. Writing a partial row set per lane matters: an earlier fire lost 32,101 rows when a single-shot background write was reaped. Each candidate was then built into a pack in one call (exact-source rows, the full repository tree, per-skill frontmatter descriptions and sampled skills.sh verdicts), and every guide passed the three drafting gates on the orchestrator re-run.

## Related

- [Skills Catalog](/hermes/skills/catalog)
- [Skills Marketplace](/hermes/skills/marketplace)

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
