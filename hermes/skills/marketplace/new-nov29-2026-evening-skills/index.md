---
title: "New Skills - November 29, 2026 Evening"
description: "Skills.sh sweep (Nov 29 evening): 16 guides, 163,975 combined installs across 121 listings, led by Design with Intent, I Have ADHD and Sports Skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/marketplace/new-nov29-2026-evening-skills/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skills.sh", "sweep", "marketplace", "hermes agent"]
---

# New Skills - November 29, 2026 Evening Sweep

Sweep of [skills.sh](https://skills.sh) for Hermes-relevant agent skills, cross-referenced against the existing catalog.

The standing 20-query window returned 887 unique listings with 72 uncovered rows, 182 partial rows and no failed queries. Its largest uncovered row was 54 installs and its uncovered side was 288 installs across 49 sources, so the window held nothing convertible and a fresh topic probe did the discovery work.

This fire probed 300 lanes on product and platform names rather than languages: CRM and support desks, finance and ERP, commerce and CMS platforms, observability and data tooling, identity and security products, cloud and edge platforms, media production tools, clinical and practice software, vertical SaaS across trades and regulated practice, and the hardware, robotics and industrial vendors behind them. It returned 6,655 rows with no failed lanes, and after merging with the standing window it held 7,432 unique listings across 3,383 sources and 5,793 distinct skill names. A plain substring cross-reference over the 1,600 Markdown files in the skills tree left 2,097 sources without a catalog page, 16 of them above 1,000 installs.

Two publishers carried the batch, and both were undercounted by more than an order of magnitude in the probe: ghaida/intent resolved at 63,984 installs across 23 listings against a probe reading of 3,674, and machina-sports/sports-skills at 22,500 across 31 listings against 1,297. The single largest single-listing publisher was ayghri/i-have-adhd at 37,077 installs, where the probe read the same figure and the repository has 63,048 stars. The ranking lesson from earlier fires held again: probe rows order a batch backwards, so every candidate here was sized by its own exact-source filter before it was drafted.

## Sweep Summary

| Metric | Value |
|---|---|
| Unique listings in the standing 20-query window | 887 |
| Uncovered rows in the standing window | 72 |
| Partial rows in the standing window | 182 |
| Failed standing-window queries | 0 |
| Top uncovered standing-window row | 54 installs |
| Uncovered install mass in the standing window | 288 |
| Fresh topic lanes completed | 300 |
| Probe rows collected | 6,655 |
| Unique listings after merging the probe and the window | 7,432 |
| Distinct skill names in that merged set | 5,793 |
| Distinct sources in that merged set | 3,383 |
| Uncovered sources after cross-reference | 2,097 |
| Candidates packed and sized by exact source | 16 |
| Publishers published | 16 |
| Indexed listings behind those guides | 121 |
| Combined installs behind those guides | 163,975 |

## Published Guides

| Publisher | Combined | Listings | Tier |
|---|---:|---:|---|
| ghaida/intent | 63,984 | 23 | Yellow |
| ayghri/i-have-adhd | 37,077 | 1 | Green |
| machina-sports/sports-skills | 22,500 | 31 | Orange |
| sfkislev/the-news | 17,312 | 1 | Yellow |
| yyh211/claude-meta-skill | 3,300 | 11 | Orange |
| unicodeveloper/shannon | 3,041 | 1 | Yellow |
| nodeops-app/skills | 2,699 | 9 | Orange |
| pinecone-io/skills | 2,480 | 15 | Orange |
| 0xdesign/design-plugin | 2,211 | 1 | Green |
| marks97/runpod-vllm-claude-code | 1,767 | 1 | Yellow |
| southleft/skills-for-figma | 1,694 | 18 | Yellow |
| adamlipecz/esp32-firmware-engineer-skill | 1,566 | 1 | Orange |
| jesseovo/last30days-skill-cn | 1,423 | 1 | Yellow |
| cnkang/skills | 1,194 | 4 | Yellow |
| bangtutorial/bang-motion | 1,011 | 1 | Green |
| teableio/agent-skills | 716 | 2 | Orange |

Three guides are Green, seven Yellow and six Orange, and every Warn and Fail cell is named inside its own guide. The six Orange pages are Sports Skills, where six of twenty sampled listings carry a Snyk Fail on top of eleven Warn cells; Claude Meta Skill, where two listings fail and five more warn; NodeOps Skills, with one Snyk Fail on its CreateOS migration skill and seven Warn cells; Pinecone Skills, where four of the fifteen listings fail across the three auditors; ESP32 Firmware Engineer Skill, which fails Gen Agent Trust Hub and warns on Snyk; and Teable Agent Skills, where both sampled listings fail Snyk.

Topics the batch covers that the catalog handled thinly or not at all before: experience design and strategy agents for product work, action-first output formatting for agents, sports data and prediction markets, a newsstand API for headline access, a skill-authoring collection, autonomous AI pentesting, CreateOS cloud deployment, Pinecone's own vector database library, rapid UI iteration, local model serving on RunPod through vLLM, the native Figma MCP surface, ESP-IDF firmware engineering, Chinese-language research, Qdrant memory operations, agent-ready motion graphics, and AI spreadsheet operations.

## Held On Evidence

- 404kidwiz/claude-supercode-skills (2,074 installs in the probe) and sales-skills/sales (1,462): skills.sh serves the listings but neither repository resolves on the GitHub REST repo endpoint, so there is no tree or README to ground a guide against.
- equinor/fusion-skills (956 in the probe): the same unreachable-repository condition, held for a second fire.
- Documentation hosts and non-repository sources surfaced by the product-name lanes are excluded by the reachability check rather than counted as publishers.
- Already documented and therefore partial rather than new: the southleft Figma work is split across two repositories, and the older southleft/figma-console-mcp-skills already has its own page, so the new Figma guide stands on the skills-for-figma repository and cross-links the earlier one.

## Method Notes

The probe ran as two background slices of 150 lanes through one per-lane JSONL runner at 2.7 seconds per lane, so every collected row lands on disk even if a slice is interrupted. Each candidate was then built into a pack in one call (exact-source rows, the full repository tree, per-skill frontmatter descriptions and sampled skills.sh verdicts), and every guide passed the three drafting gates on the orchestrator re-run, including a fresh pass that recounted tier emoji against the verdict cells in each guide.

## Related

- [Skills Catalog](/hermes/skills/catalog)
- [Skills Marketplace](/hermes/skills/marketplace)

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
