---
title: "New Skills - December 10, 2026 Evening"
description: "Skills.sh sweep (Dec 10 evening): 6 guides, 24,751 installs across 65 listings, led by a Claude Code best-practices suite, ads ops, Magic UI and dev workflows."
canonical: "https://www.corpusiq.io/docs/hermes/skills/marketplace/new-dec10-2026-evening-skills/"
robots: "index,follow"
last_updated: "2026-12-10"
tags: ["hermes skill", "agent skill", "skills.sh", "sweep", "marketplace", "hermes agent"]
---

# New Skills - December 10, 2026 Evening Sweep

Sweep of [skills.sh](https://skills.sh) for Hermes-relevant agent skills, cross-referenced against the existing catalog.

The standing 20-query window was re-run this fire and returned 891 unique listings (69 new, 187 partial, 0 failed queries). Its uncovered remainder is structurally spent: apart from one host page with no repository behind it (outclass.design), every uncovered row sits below 100 installs. The fire therefore re-cross-referenced the December 10 morning pooled probe (7,452 distinct listings across 3,846 sources) against the current origin/main tree, leaving 3,271 sources without a catalog page. From the top of that uncovered set, 18 repository-shaped candidates were checked for a missing sibling owner token across the catalog and then exact-sized through the skills.sh search API with strict source equality. Seven exact-source packs were built and six publishers had enough indexed surface and documentation to publish; one candidate (jin-doh/traceknot) was dropped because Gen Agent Trust Hub returned Fail on its only skill.

## Sweep Summary

| Metric | Value |
|---|---|
| Standing window listings | 891 |
| Standing window new / partial / failed | 69 / 187 / 0 |
| Pooled listings re-cross-referenced | 7,452 |
| Sources in the pooled probe | 3,846 |
| Sources without a catalog page after the cross-reference | 3,271 |
| Candidates checked for a sibling owner token | 18 |
| Candidates exact-sized via the skills.sh API | 18 |
| Exact-source packs built | 7 |
| Publishers dropped on a trust-hub Fail | 1 |
| Publishers published | 6 |
| Indexed listings behind those guides | 65 |
| Combined installs behind those guides | 24,751 |

## Publishers This Sweep

Allen Eubank Claude Code - Best-Practices Skills Setup (alleneubank/claude-code, 16.1K combined, 40 listings, 49 stars, Apache-2.0), Ads Skills - Meta, Google and Multi-Platform Ad Ops Setup (adkit/ads-skills, 2.6K combined, 12 listings, 52 stars, MIT), DonnFelker Plugin Marketplace - Dev Workflow Skills Setup (donnfelker/donnfelker-plugin-marketplace, 2.5K combined, 10 listings, 4 stars, MIT), Magic UI - Animated React Component Skill Setup (magicuidesign/magicui, 2.0K combined, 1 listings, 24,158 stars, MIT), WhatsApp Cloud API - Messaging Integration Skill Setup (bellopushon/whatsapp-cloud-api, 0.8K combined, 1 listings, 15 stars, MIT), SwiftUI Skills - Apple Xcode Guidance for Agents Setup (ameyalambat/swiftui-skills, 0.8K combined, 1 listings, 127 stars, MIT).

## The Guides

- [Allen Eubank Claude Code - Best-Practices Skills Setup](/hermes/skills/catalog/alleneubank-claude-code-setup) - alleneubank/claude-code, 16.1K combined, 40 listings, 49 stars, Apache-2.0
- [Ads Skills - Meta, Google and Multi-Platform Ad Ops Setup](/hermes/skills/catalog/adkit-ads-skills-setup) - adkit/ads-skills, 2.6K combined, 12 listings, 52 stars, MIT
- [DonnFelker Plugin Marketplace - Dev Workflow Skills Setup](/hermes/skills/catalog/donnfelker-plugin-marketplace-setup) - donnfelker/donnfelker-plugin-marketplace, 2.5K combined, 10 listings, 4 stars, MIT
- [Magic UI - Animated React Component Skill Setup](/hermes/skills/catalog/magicuidesign-magicui-setup) - magicuidesign/magicui, 2.0K combined, 1 listings, 24,158 stars, MIT
- [WhatsApp Cloud API - Messaging Integration Skill Setup](/hermes/skills/catalog/bellopushon-whatsapp-cloud-api-setup) - bellopushon/whatsapp-cloud-api, 0.8K combined, 1 listings, 15 stars, MIT
- [SwiftUI Skills - Apple Xcode Guidance for Agents Setup](/hermes/skills/catalog/ameyalambat-swiftui-skills-setup) - ameyalambat/swiftui-skills, 0.8K combined, 1 listings, 127 stars, MIT

## Quality Tiers

Three guides ship Yellow with a single Warn and no Fail cell plus a permissive license: bellopushon/whatsapp-cloud-api (Snyk Warn), ameyalambat/swiftui-skills (Socket Warn) and magicuidesign/magicui (Snyk Warn). Three ship Orange because a sampled listing carries a Fail: alleneubank/claude-code (Snyk Fail on axe-ios-simulator), adkit/ads-skills (Snyk Fail on the three executable connector skills adkit, meta-ads and reddit-ads) and donnfelker/donnfelker-plugin-marketplace (Snyk Fail on codebase-analyzer). Every failing skill is named in its guide and on its security table.

## Method

Each guide is drafted from a pre-verified pack: exact-source install rows from the skills.sh search API with strict source equality, the full GitHub tree, per-skill SKILL.md descriptions, sampled security verdicts from all three scanners, and the repository README. Every What It Provides integer is checked against the pack by a gate that also reconciles the combined-install figure, the tier emoji count, the section order and the footer. Verification snippets use raw.githubusercontent paths that were curl-probed before publication.
