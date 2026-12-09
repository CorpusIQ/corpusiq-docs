---
title: "New Skills - December 9, 2026 Morning"
description: "Skills.sh sweep (Dec 9 morning): 8 guides, 10,262 combined installs across 13 listings, led by anti-slop design, Swiss and AWS diagram skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/marketplace/new-dec9-2026-morning-skills/"
robots: "index,follow"
last_updated: "2026-12-09"
tags: ["hermes skill", "agent skill", "skills.sh", "sweep", "marketplace", "hermes agent"]
---

# New Skills - December 9, 2026 Morning Sweep

Sweep of [skills.sh](https://skills.sh) for Hermes-relevant agent skills, cross-referenced against the existing catalog.

The standing 20-query window remains structurally spent (its uncovered remainder sits entirely below 17 installs or on host pages with no repository behind them), so this fire re-cross-referenced the December 8 pooled probe (16,303 distinct listings across 5,911 sources) against the current origin/main tree, leaving 5,035 sources without a catalog page, and re-sized the strongest uncovered publishers by exact source through the skills.sh search API. The top candidates were reachability-checked before sizing: five repositories had been deleted (sales-skills/sales, 404kidwiz/claude-supercode-skills, shajith003/awesome-claude-skills, equinor/fusion-skills, vasilyu1983/ai-agents-public) and were dropped, the superpowers fork family was skipped, and two sources turned out to be documented projects under a moved source (neo4j/agent-skills is catalogued as neo4j-skills-setup, and openartifactsai/open-artifacts is the renamed jimliu/open-artifact), so they were reconciled rather than re-documented. Eight distinct publishers were packed and drafted.

## Sweep Summary

| Metric | Value |
|---|---|
| Pooled listings re-cross-referenced | 16,303 |
| Sources in the pooled probe | 5,911 |
| Sources without a catalog page before this fire | 5,035 |
| Candidates exact-sized via the skills.sh API | 22 |
| Exact-source packs built | 8 |
| Publishers published | 8 |
| Indexed listings behind those guides | 13 |
| Combined installs behind those guides | 10,262 |

## Publishers This Sweep

Mobile Taste Skills - Anti-Slop React Native Design (draftbit/mobile-taste-skill, 1.2K combined, 6 listings, 48 stars, NOASSERTION), Avoid AI Design - De-Slop AI-Generated Frontends (funboy322/avoid-ai-design, 1.3K combined, 1 listing, 189 stars, MIT), Finesse Skills - High-Craft Web Interface Design (mouse-lin/finesse-skill, 1.4K combined, 1 listing, 1,092 stars, MIT), Craft - Design Engineering Concepts (gustavo-fior/craft, 0.9K combined, 1 listing, 460 stars, no LICENSE file), Social Media Image Sizes - Check and Resize Setup (branding5/social-media-image-sizes, 1.9K combined, 1 listing, 7 stars, MIT), Swiss Design Skill - Swiss Style Tailwind System Setup (zeke/swiss-design-skill, 1.1K combined, 1 listing, 168 stars, MIT), AWS Architecture Diagram Skill - Draw.io Diagram Setup (vidanov/aws-architecture-diagram-skill, 1.0K combined, 1 listing, 183 stars, MIT), Talking Head Skills - AI Presenter Film Setup (iart-ai/talking-head-skills, 1.5K combined, 1 listing, 2 stars, MIT).

## The Guides

- [Mobile Taste Skills - Anti-Slop React Native Design](/hermes/skills/catalog/mobile-taste-skill-setup) - draftbit/mobile-taste-skill, 1.2K combined, 6 listings, 48 stars, NOASSERTION
- [Avoid AI Design - De-Slop AI-Generated Frontends](/hermes/skills/catalog/avoid-ai-design-setup) - funboy322/avoid-ai-design, 1.3K combined, 1 listing, 189 stars, MIT
- [Finesse Skills - High-Craft Web Interface Design](/hermes/skills/catalog/finesse-skill-setup) - mouse-lin/finesse-skill, 1.4K combined, 1 listing, 1,092 stars, MIT
- [Craft - Design Engineering Concepts](/hermes/skills/catalog/craft-setup) - gustavo-fior/craft, 0.9K combined, 1 listing, 460 stars, no LICENSE file
- [Social Media Image Sizes - Check and Resize Setup](/hermes/skills/catalog/social-media-image-sizes-setup) - branding5/social-media-image-sizes, 1.9K combined, 1 listing, 7 stars, MIT
- [Swiss Design Skill - Swiss Style Tailwind System Setup](/hermes/skills/catalog/swiss-design-skill-setup) - zeke/swiss-design-skill, 1.1K combined, 1 listing, 168 stars, MIT
- [AWS Architecture Diagram Skill - Draw.io Diagram Setup](/hermes/skills/catalog/aws-architecture-diagram-skill-setup) - vidanov/aws-architecture-diagram-skill, 1.0K combined, 1 listing, 183 stars, MIT
- [Talking Head Skills - AI Presenter Film Setup](/hermes/skills/catalog/talking-head-skills-setup) - iart-ai/talking-head-skills, 1.5K combined, 1 listing, 2 stars, MIT

## Quality Tiers

Four guides ship Green and four ship Yellow; none ship Orange this fire. Yellow means a single Warn cell on one of the three scanners (avoid-ai-design carries a Snyk Warn, finesse-ui a Gen Agent Trust Hub Warn and swiss-design a Snyk Warn) or no LICENSE file at the repository root (gustavo-fior/craft ships none despite stating MIT in its README). mobile-taste-skill reports NOASSERTION while its README states MIT, and each guide records the license and any drift in its GitHub line and a Limitations bullet.

## Method

Each guide is drafted from a pre-verified pack: exact-source install rows from the skills.sh search API with strict source equality, the full GitHub tree, per-skill SKILL.md descriptions, sampled security verdicts from all three scanners, and the repository README. Every What It Provides integer is checked against the pack by a gate that also reconciles the combined-install figure, the tier emoji count, the section order and the footer. Verification snippets use raw.githubusercontent paths that were curl-probed before publication.
