---
title: "New Skills - December 6, 2026 Morning"
description: "Skills.sh sweep (Dec 6 morning): 8 guides, 19,860 combined installs across 95 listings, led by Super UX, Jam, Motion Design and Agently."
canonical: "https://www.corpusiq.io/docs/hermes/skills/marketplace/new-dec6-2026-morning-skills/"
robots: "index,follow"
last_updated: "2026-12-06"
tags: ["hermes skill", "agent skill", "skills.sh", "sweep", "marketplace", "hermes agent"]
---

# New Skills - December 6, 2026 Morning Sweep

Sweep of [skills.sh](https://skills.sh) for Hermes-relevant agent skills, cross-referenced against the existing catalog.

The standing 20-query window returned 888 unique listings with 69 new rows, 182 partial rows and 0 failed queries. Its largest new row carried 6,174 installs (outclass-design) with no repository behind it, and the rest of the uncovered side was small personal repos under 20 installs, so the standing window again carried nothing convertible on its own.

A 120-lane probe covered AI coding assistants and agent tools by name, agent frameworks and orchestration, the MCP ecosystem, data engineering and observability platforms, finance, HR, marketing and support suites, design tooling and less-covered verticals. It returned 3,659 rows with 0 failed lanes at 2.7-second pacing, twelve of the lanes reading zero rows where the semantic index had nothing fresh to return. Merging those rows with the standing window produced 4,131 distinct listings across 2,002 sources, and a plain-substring cross-reference against the skills tree left 1,067 sources without a catalog page. Twelve candidates were sized by exact source, and the probe understated several by a factor of two or more.

## Sweep Summary

| Metric | Value |
|---|---|
| Unique listings in the standing 20-query window | 888 |
| New rows in the standing window | 69 |
| Partial rows in the standing window | 182 |
| Failed standing-window queries | 0 |
| Fresh probe lanes this fire | 120 |
| Rows returned by the probe | 3,659 |
| Distinct listings after the merge | 4,131 |
| Sources after the merge | 2,002 |
| Sources without a catalog page after the merge | 1,067 |
| Exact-source packs built | 12 |
| Publishers published | 8 |
| Indexed listings behind those guides | 95 |
| Combined installs behind those guides | 19,860 |

## Publishers This Sweep

Super UX Skills (ssheleg/super-ux, 4.3K combined, 7 listings), Jam Skills (jamdotdev/skills, 3.4K combined, 13 listings), Motion Design Skills (frankxai/awesome-motion-design-agent-skills, 2.6K combined, 5 listings), Agently Skills (agentera/agently-skills, 2.4K combined, 42 listings), nao Skills (getnao/nao, 1.9K combined, 9 listings), AgentSeek Skills (ob-labs/agentseek, 1.8K combined, 6 listings), MariaDB Skills (mariadb/skills, 1.8K combined, 8 listings), Agent Sprite Forge (0x0funky/agent-sprite-forge, 1.7K combined, 5 listings).

## The Guides

- [Super UX Skills - Product Behavior and UX Setup](/hermes/skills/catalog/super-ux-setup) - ssheleg/super-ux, 4.3K combined, 7 listings, 8 stars, MIT
- [Jam Skills - Record, Prove and Test Coding Changes](/hermes/skills/catalog/jamdotdev-skills-setup) - jamdotdev/skills, 3.4K combined, 13 listings, 14 stars, MIT
- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup) - frankxai/awesome-motion-design-agent-skills, 2.6K combined, 5 listings, 339 stars, CC0-1.0
- [Agently Skills - Framework Agent Development Setup](/hermes/skills/catalog/agently-skills-setup) - agentera/agently-skills, 2.4K combined, 42 listings, 37 stars, None
- [nao Skills - Agentic BI Context Setup](/hermes/skills/catalog/nao-setup) - getnao/nao, 1.9K combined, 9 listings, 2,053 stars, NOASSERTION
- [AgentSeek Skills - LangChain and LangSmith Dev Setup](/hermes/skills/catalog/agentseek-setup) - ob-labs/agentseek, 1.8K combined, 6 listings, 210 stars, Apache-2.0
- [MariaDB Skills - Database Engineering for Agents](/hermes/skills/catalog/mariadb-skills-setup) - mariadb/skills, 1.8K combined, 8 listings, 21 stars, MIT
- [Agent Sprite Forge - 2D Game Art Generation Setup](/hermes/skills/catalog/agent-sprite-forge-setup) - 0x0funky/agent-sprite-forge, 1.7K combined, 5 listings, 6,542 stars, MIT

## Quality Tiers

No guide ships Green this sweep, four ship Yellow and four ship Orange. Orange means at least one sampled skill carries a Fail cell on one of the three scanners, and each of those guides names the failing skills: Super UX carries two Snyk Fails on copywriting and brand-voice, Jam carries six Snyk Fails across the record and file-filing skills, Agently carries two Fails on agently-collaboration and the langchain-langgraph migration playbook, and Agent Sprite Forge carries a Trust Hub Fail on generate2dmedia. Two publishers ship without a standard license - Agently declares no license file and nao reports NOASSERTION - and both are recorded with that gap named in the guide.

## Method

Every guide pack carries the exact-source install rows, the full repository tree, the sampled skills.sh verdicts and the README quotes. Guide tables use the exact install integers from that snapshot, cross-checked by script against the pack, and every security verdict row is copied from the skills.sh sample rather than inferred. Frontmatter limits, section order, dash rules and the two-line footer are enforced by the same gates the catalog uses for every sweep.

## Notes for the Next Sweep

- The standing window is exhausted for pack building again: its uncovered side is host-style pages and personal repos with installs in the single digits.
- The probe backlog carries 1,067 uncovered sources after this batch, which is the worklist for the next fire.
- Agent Sprite Forge and nao are the two publishers here with four-figure star counts (6,542 and 2,053), and both are toolchains rather than prompt collections; expect the game-art and BI-audit lanes to keep producing.
- Held this fire with a reason each: ag2-skills (27 listings, top row 77 installs, spread thin), langchain-ai/skills-benchmarks and continuedev/skills (the latter's GitHub repo 404s), willbooster/agent-skills (repo 404s), and several sub-1,500 publishers that did not clear the guide bar.
- Probe files from this fire are kept in the scratch directory until the next sweep merges them.
