---
title: "New Skills - December 7, 2026 Morning"
description: "Skills.sh sweep (Dec 7 morning): 13 guides, 50,794 combined installs across 436 listings, led by reverse engineering, SigNoz, Android testing, Java and Rust."
canonical: "https://www.corpusiq.io/docs/hermes/skills/marketplace/new-dec7-2026-morning-skills/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skills.sh", "sweep", "marketplace", "hermes agent"]
---

# New Skills - December 7, 2026 Morning Sweep

Sweep of [skills.sh](https://skills.sh) for Hermes-relevant agent skills, cross-referenced against the existing catalog.

The standing 20-query window returned 890 unique listings with 69 new rows, 185 partial rows and 0 failed queries. Its largest new row carried 10,410 installs (outclass-design, a design-tool host page with no repository behind it), and every other uncovered source in the window sat at 16 installs or fewer, so the window again carried nothing convertible on its own.

A 234-lane probe moved onto axes the recent fires had not swept: language and framework ecosystems, domain engineering (embedded, automotive, robotics, CAD, audio, GIS), compliance frameworks, data and cloud platform names, security tooling, scientific domains, nineteen non-English market phrases and industry SaaS vendor names. It returned 9,828 rows with 0 failed lanes at 2.7-second pacing. Merging those rows with the standing window produced 10,679 distinct listings across 3,619 sources, and a one-pass owner/repo pair cross-reference against the skills tree left 3,030 sources without a catalog page, 3,012 of them repository-shaped. Forty-two candidates were sized by exact source, and the probe understated the multi-listing publishers again: dslsdzc/rev-skills read 687 rows in the probe against 8,578 exact installs across 96 listings, signoz/agent-skills read 690 against 5,959 across 15, and skydoves/android-testing-skills read 561 against 5,721 across 54.

## Sweep Summary

| Metric | Value |
|---|---|
| Unique listings in the standing 20-query window | 890 |
| New rows in the standing window | 69 |
| Partial rows in the standing window | 185 |
| Failed standing-window queries | 0 |
| Fresh probe lanes this fire | 234 |
| Rows returned by the probe | 9,828 |
| Distinct listings after the merge | 10,679 |
| Sources after the merge | 3,619 |
| Sources without a catalog page after the merge | 3,030 |
| Candidates sized by exact source | 42 |
| Exact-source packs built | 13 |
| Publishers published | 13 |
| Indexed listings behind those guides | 436 |
| Combined installs behind those guides | 50,794 |

## Publishers This Sweep

Reverse Engineering Skills (dslsdzc/rev-skills, 8.6K combined, 96 listings), SigNoz Agent Skills (signoz/agent-skills, 6.0K combined, 15 listings), Android Testing Skills (skydoves/android-testing-skills, 5.7K combined, 54 listings), Java Skills (full-stack-skills/java-skills, 4.0K combined, 45 listings), WeChat Article Extractor (freestylefly/wechat-article-extractor-skill, 3.9K combined, 1 listing), Rust Skills (rewrite-rs/skills, 3.7K combined, 28 listings), Academic Skills (crazymsn/academic-skills, 3.7K combined, 96 listings), Color Expert (meodai/skill.color-expert, 3.4K combined, 1 listing), Mark Pitt Skills (markpitt/claude-skills, 3.4K combined, 31 listings), Noartem Skills (noartem/skills, 2.7K combined, 31 listings), Terma (bfollington/terma, 2.6K combined, 30 listings), Pashov Audit Skills (pashov/skills, 1.7K combined, 5 listings), Laravel Agent Skills (laravel/agent-skills, 1.4K combined, 3 listings).

## The Guides

- [Reverse Engineering Skills - 122 RE Agent Skills](/hermes/skills/catalog/dslsdzc-rev-skills-setup) - dslsdzc/rev-skills, 8.6K combined, 96 listings, 297 stars, Apache-2.0
- [SigNoz Agent Skills - Dashboards, Queries, Alerts](/hermes/skills/catalog/signoz-agent-skills-setup) - signoz/agent-skills, 6.0K combined, 15 listings, 22 stars, MIT
- [Android Testing Skills - Compose, ADB and JUnit](/hermes/skills/catalog/skydoves-android-testing-skills-setup) - skydoves/android-testing-skills, 5.7K combined, 54 listings, 357 stars, Apache-2.0
- [Java Skills - MyBatis, Jackson and JUnit Patterns](/hermes/skills/catalog/full-stack-skills-java-skills-setup) - full-stack-skills/java-skills, 4.0K combined, 45 listings, 11 stars, Apache-2.0
- [WeChat Article Extractor - Article Extraction Setup](/hermes/skills/catalog/wechat-article-extractor-skill-setup) - freestylefly/wechat-article-extractor-skill, 3.9K combined, 1 listing, 146 stars, no LICENSE file
- [Rust Skills - Idiomatic Rust and Language Porting](/hermes/skills/catalog/rewrite-rs-skills-setup) - rewrite-rs/skills, 3.7K combined, 28 listings, 44 stars, BSD-3-Clause
- [Academic Skills - Research and Paper Workflow](/hermes/skills/catalog/crazymsn-academic-skills-setup) - crazymsn/academic-skills, 3.7K combined, 96 listings, 22 stars, MIT
- [Color Expert - Color Science for Design Agents](/hermes/skills/catalog/meodai-color-expert-setup) - meodai/skill.color-expert, 3.4K combined, 1 listing, 688 stars, CC-BY-4.0
- [Mark Pitt Skills - Blazor, .NET and Azure Setup](/hermes/skills/catalog/markpitt-claude-skills-setup) - markpitt/claude-skills, 3.4K combined, 31 listings, 26 stars, Apache-2.0
- [Noartem Skills - shadcn-vue and Laravel Setup](/hermes/skills/catalog/noartem-skills-setup) - noartem/skills, 2.7K combined, 31 listings, 13 stars, no LICENSE file
- [Terma - Shadertoy, Bevy and Creative Coding Skills](/hermes/skills/catalog/bfollington-terma-setup) - bfollington/terma, 2.6K combined, 30 listings, 53 stars, CC-BY-SA-4.0
- [Pashov Audit Skills - Solidity Security Auditing](/hermes/skills/catalog/pashov-skills-setup) - pashov/skills, 1.7K combined, 5 listings, 1,342 stars, MIT
- [Laravel Agent Skills - Official Laravel Collection](/hermes/skills/catalog/laravel-agent-skills-setup) - laravel/agent-skills, 1.4K combined, 3 listings, 750 stars, no LICENSE file

## Quality Tiers

Three guides ship Green, five ship Yellow and five ship Orange. Orange means at least one sampled skill carries a Fail cell on one of the three scanners, and each of those guides names the failing skills: rev-skills carries a Socket Fail on re-frida, SigNoz carries a Snyk Fail on signoz-creating-alerts, Academic Skills carries a Snyk Fail on scientific-schematics and a Gen Agent Trust Hub Fail on research-lookup, Noartem carries Gen Agent Trust Hub Fails on shadcn-vue and laravel-internationalization-and-translation, and Pashov carries a Snyk Fail on fizz and a Gen Agent Trust Hub Fail on fizz-sync. Three publishers declare no license at all (freestylefly/wechat-article-extractor-skill, noartem/skills and laravel/agent-skills); all three record that gap in the guide, and the Laravel guide also notes that the individual SKILL.md files declare MIT while the repository root has no LICENSE file.

## Method

Every guide carries the exact-source install rows, the full repository tree, the sampled skills.sh verdicts and README facts. Guide tables use the exact install integers from that snapshot, cross-checked by script against the source data, and every security verdict row is copied from the skills.sh sample rather than inferred. Frontmatter limits, section order, dash rules and the two-line footer are enforced by the same gates the catalog uses for every sweep.

## Notes for the Next Sweep

- The standing window is exhausted again: outside one design-tool host page its uncovered side is personal repositories under 20 installs.
- Three of the publishers accepted this fire are 96-row capped at the API, so their combined installs are floors rather than exact totals (dslsdzc/rev-skills 8,578, crazymsn/academic-skills 3,654, plus thegovind/claude-scientific-skills at 2,334 which was held).
- Held with a reason each: tasteskill/tasteskill (6,025 across 14 listings, GitHub repository returns 404), farworld-labs/remix-skills (1,254, repository 404), materializeinc/agent-skills (2,454, keeps for a vendor-focused fire) and thegovind/claude-scientific-skills (2,334, overlaps the two academic guides shipped today).
- Rename found and reconciled: honeycombio/agent-skill now 301-redirects to honeycombio/agent-skills, so the existing Honeycomb guide was updated in place to the new source name, 11 listings and 4,271 combined installs rather than duplicated.
- The probe backlog carries 3,030 uncovered sources after this batch, which is the worklist for the next fire.
