---
title: "New Skills - December 8, 2026 Morning"
description: "Skills.sh sweep (Dec 8 morning): 11 guides, 3,358,968 combined installs across 290 listings, led by inference.sh media skills, unslop and design.how."
canonical: "https://www.corpusiq.io/docs/hermes/skills/marketplace/new-dec8-2026-morning-skills/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skills.sh", "sweep", "marketplace", "hermes agent"]
---

# New Skills - December 8, 2026 Morning Sweep

Sweep of [skills.sh](https://skills.sh) for Hermes-relevant agent skills, cross-referenced against the existing catalog.

The standing 20-query window returned 890 unique listings with 69 new rows, 184 partial rows and 0 failed queries. Its largest uncovered row was again outclass-design, a design-tool host page at 14,658 installs with no repository behind it, and every other uncovered source in the window sat at 16 installs or fewer, so the window carried nothing convertible on its own. This fire therefore converted against the standing probe pool built at the December 7 evening fire: 12,552 distinct listings across 4,804 sources, cross-referenced an owner/repo pair pass at a time against the current tree, leaving 4,003 sources without a catalog page.

Eleven of the largest repository-shaped sources were sized by exact source and packed. Four further candidates were dropped after their GitHub repositories returned 404 (equinor/fusion-skills, 404kidwiz/claude-supercode-skills, vasilyu1983/ai-agents-public and shajith003/awesome-claude-skills), so no guide was drafted for them. Exact-source sizing again ran far above the probe: beltsh/superpowers read 3,321,529 installs across 96 listings where the probe topped out in the thousands, and arla6ka/design.how read 5,785 across 86 listings.

## Sweep Summary

| Metric | Value |
|---|---|
| Unique listings in the standing 20-query window | 890 |
| New rows in the standing window | 69 |
| Partial rows in the standing window | 184 |
| Failed standing-window queries | 0 |
| Distinct listings in the pooled probe | 12,552 |
| Sources in the pooled probe | 4,804 |
| Sources without a catalog page before this fire | 4,003 |
| Candidates sized by exact source | 15 |
| Exact-source packs built | 11 |
| Publishers published | 11 |
| Indexed listings behind those guides | 290 |
| Combined installs behind those guides | 3,358,968 |

## Publishers This Sweep

inference.sh Skills - AI Media and Agent Tools Setup (beltsh/superpowers, 3321.5K combined, 96 listings), Unslop - AI-Looking UI Redesign Skill Setup (heydamir/unslop, 9.2K combined, 1 listing), design.how - Design Systems and UI Skills Setup (arla6ka/design.how, 5.8K combined, 86 listings), GitLab MCP Skill - GitLab API Access for Agents (zereight/gitlab-mcp, 3.8K combined, 24 listings), Visual Skills - Cinematic Image and Video Prompts (smixs/visual-skills, 3.3K combined, 2 listings), Alexander Zuev Agent Skills - Architecture Setup (alexander-zuev/agent-skills, 3.3K combined, 6 listings), Thesys OpenUI - Generative UI Skill Setup (thesysdev/skills, 2.9K combined, 2 listings), Astro Framework Agents - Astro Build Skills Setup (delineas/astro-framework-agents, 2.4K combined, 2 listings), Good CSS - Opinionated Modern CSS Skill Setup (vojtaholik/good-css, 2.3K combined, 1 listing), Duyet Plugins - Codex and Claude Code Plugin Suite (duyet/codex-claude-plugins, 2.3K combined, 69 listings), Context7 Skill - Live Library Docs for Agents (lufox-digital/context7-skill, 2.2K combined, 1 listing).

## The Guides

- [inference.sh Skills - AI Media and Agent Tools Setup](/hermes/skills/catalog/beltsh-superpowers-setup) - beltsh/superpowers, 3321.5K combined, 96 listings, 8 stars, no LICENSE file (the README carries an MIT badge)
- [Unslop - AI-Looking UI Redesign Skill Setup](/hermes/skills/catalog/heydamir-unslop-setup) - heydamir/unslop, 9.2K combined, 1 listing, 27,600 stars, CC-BY-4.0
- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup) - arla6ka/design.how, 5.8K combined, 86 listings, 669 stars, MIT
- [GitLab MCP Skill - GitLab API Access for Agents](/hermes/skills/catalog/zereight-gitlab-mcp-setup) - zereight/gitlab-mcp, 3.8K combined, 24 listings, 2,141 stars, MIT
- [Visual Skills - Cinematic Image and Video Prompts](/hermes/skills/catalog/smixs-visual-skills-setup) - smixs/visual-skills, 3.3K combined, 2 listings, 853 stars, CC-BY-4.0
- [Alexander Zuev Agent Skills - Architecture Setup](/hermes/skills/catalog/alexander-zuev-agent-skills-setup) - alexander-zuev/agent-skills, 3.3K combined, 6 listings, 0 stars, Apache-2.0
- [Thesys OpenUI - Generative UI Skill Setup](/hermes/skills/catalog/thesysdev-skills-setup) - thesysdev/skills, 2.9K combined, 2 listings, 27 stars, no LICENSE file
- [Astro Framework Agents - Astro Build Skills Setup](/hermes/skills/catalog/delineas-astro-framework-agents-setup) - delineas/astro-framework-agents, 2.4K combined, 2 listings, 51 stars, MIT
- [Good CSS - Opinionated Modern CSS Skill Setup](/hermes/skills/catalog/vojtaholik-good-css-setup) - vojtaholik/good-css, 2.3K combined, 1 listing, 416 stars, MIT
- [Duyet Plugins - Codex and Claude Code Plugin Suite](/hermes/skills/catalog/duyet-codex-claude-plugins-setup) - duyet/codex-claude-plugins, 2.3K combined, 69 listings, 16 stars, no LICENSE file
- [Context7 Skill - Live Library Docs for Agents](/hermes/skills/catalog/lufox-digital-context7-skill-setup) - lufox-digital/context7-skill, 2.2K combined, 1 listing, 98 stars, NOASSERTION

## Quality Tiers

Three guides ship Green, three ship Yellow and five ship Orange. Orange means at least one sampled skill carries a Fail cell on one of the three scanners, and each of those guides names the failing skills: beltsh/superpowers carries a Snyk Fail on ai-image-generation, design.how carries a Snyk Fail on migrate-design-system, thesysdev/skills carries a Gen Agent Trust Hub Fail on thesys-c1-genui, zereight/gitlab-mcp carries a Snyk Fail on gitlab-mcp-skill and a Gen Agent Trust Hub Fail on ccg, and alexander-zuev/agent-skills carries a Gen Agent Trust Hub Fail on tanstack-frontend. Four publishers ship no LICENSE file (beltsh/superpowers, thesysdev/skills, duyet/codex-claude-plugins and lufox-digital/context7-skill reports NOASSERTION), and each guide records that in its GitHub line and a Limitations bullet; the beltsh repo carries an MIT badge in its README with no LICENSE file in the tree.

## Method

Each guide is drafted from a pre-verified pack: exact-source install rows from the skills.sh search API with strict source equality, the full GitHub tree, per-skill SKILL.md descriptions, sampled security verdicts from all three scanners, and the repository README. Every What It Provides integer is checked against the pack by a gate that also reconciles the combined-install figure, the tier emoji count, the section order and the footer. Verification snippets use raw.githubusercontent paths that were curl-probed before publication.
