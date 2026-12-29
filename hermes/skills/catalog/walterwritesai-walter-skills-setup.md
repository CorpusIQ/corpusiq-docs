---
title: "Walter Skills - 12 SEO Content Skills for Claude Setup"
description: "walterwritesai/walter-skills: 0.7K combined installs across 12 listings; Claude SEO content skills for humanizing, keyword locking, and agency QC."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/walterwritesai-walter-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-28"
tags: ["hermes skill", "agent skill", "skill setup", "seo", "content writing", "humanizer", "programmatic seo"]
---

# Walter Skills - Setup Guide

**Source:** [walterwritesai/walter-skills](https://www.skills.sh/walterwritesai/walter-skills) via skills.sh - 0.7K combined installs across 12 indexed listings; first seen Dec 28, 2026 (evening sweep)
**GitHub:** 16 stars, MIT license, `main` branch, last pushed 2026-06-18, one skill per folder (`skills/<name>/SKILL.md`), 14 files.
**Category:** SEO content and AI writing (humanization, keyword preservation, agency QC, programmatic SEO, content repurposing).
**Quality Tier:** 🟠 Orange. 12 of 12 sampled skills, 3 scanners each: 35 Pass, 0 Warn, 1 Fail.

walterwritesai/walter-skills is a set of 12 drop-in Claude project skills for SEO content: AI humanization, AI-detection scoring, keyword preservation, agency QC, local SEO, programmatic SEO and content repurposing. Each skill is a markdown file you paste once into a Claude project's instructions, after which every chat in that project knows how to use Walter Writes for humanization, detection and keyword protection. The suite is free, needs no signup, and is MIT licensed.

Each skill follows one consistent structure: what Claude does by default, which humanization mode to use (Light, Balanced or Aggressive), edge cases, and the output format. The skills give Claude the instructions; Walter MCP gives it the tools (humanize text, run AI detection, lock keywords), so both are needed for the full workflow.

## Installation

The fastest path, for Claude Code, Cursor, Windsurf and 60+ other agents:

```bash
npx skills add walterwritesai/walter-skills
npx skills add walterwritesai/walter-skills --skill walter-seo-writer
```

For Claude.ai web, ChatGPT, or any system that takes a system prompt, open the relevant skill folder (for example `skills/seo-writer/`) and paste the contents of `SKILL.md` into the project instructions. Either way, install Walter MCP so Claude can actually call the humanizer, detector and keyword-preservation tools; without it the skills provide instructions but no tools.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| walter-seo-writer | 65 | SEO content production with Claude, keeping target keywords locked through the draft. |
| walter-docs-writer | 65 | Product teams writing help center and documentation articles. |
| walter-social-media | 62 | Social teams adapting copy for each platform. |
| walter-local-seo | 62 | Local agencies and multi-location businesses. |
| walter-content-refresh | 62 | Sites updating old content for new ranking potential. |
| walter-newsletter-writer | 61 | Newsletter operators producing weekly content. |
| walter-content-repurposer | 61 | Content teams turning one post into many formats. |
| walter-programmatic-seo | 60 | Teams building large numbers of templated pages. |
| walter-lead-magnet-writer | 60 | B2B teams producing gated content. |
| walter-ecommerce | 60 | Stores writing product descriptions at scale. |
| walter-brand-voice-adapter | 60 | In-house teams and agencies serving multiple clients. |
| walter-agency-qc | 60 | Agencies running content through a team of writers. |

No indexed listings fall below the threshold; all 12 appear above.

## Why This Matters for Hermes Agents

SEO content is a volume game with a quality bar: the keyword has to stay locked, the register has to match the channel, and the copy has to pass AI-detection scoring without tripping the humanizer. This suite turns that recurring brief into a loaded skill, so a Hermes agent gets the workflow, humanization modes and output format once instead of re-prompting them every job.

The per-skill structure matters for builders because it is consistent across all 12: default behavior, when to use Light versus Balanced versus Aggressive humanization, edge cases, and the final output shape. An agent routes on intent and gets the same predictable result.

The Walter MCP split is the key constraint: the skills are markdown instructions, and the actual humanize, detect and keyword-lock operations live in the MCP tools. Wiring both is what makes the suite do work rather than just advise.

## Usage

| You say | What happens |
|---|---|
| "Write an SEO article that keeps my keyword" | Loads walter-seo-writer and drafts content with the target keyword preserved. |
| "Humanize this draft" | Routes the text through Walter MCP in the chosen Light, Balanced or Aggressive mode. |
| "Refresh this old post for rankings" | Loads walter-content-refresh and updates the content for new ranking potential. |
| "Turn this post into a thread and a newsletter" | Loads walter-content-repurposer and adapts one post across formats. |
| "Build templated pages for every city" | Loads walter-programmatic-seo for large-scale templated page generation. |
| "QC this agency's content before delivery" | Loads walter-agency-qc and runs the content through a QA pipeline. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/walterwritesai/walter-skills/main/skills/seo-writer/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/walterwritesai/walter-skills/main/skills/agency-qc/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-28) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| walter-seo-writer | Pass | Pass | Pass |
| walter-docs-writer | Pass | Pass | Pass |
| walter-social-media | Pass | Pass | Pass |
| walter-local-seo | Pass | Pass | Pass |
| walter-content-refresh | Pass | Pass | Pass |
| walter-newsletter-writer | Pass | Pass | Pass |
| walter-content-repurposer | Pass | Pass | Pass |
| walter-programmatic-seo | Pass | Pass | Fail |
| walter-lead-magnet-writer | Pass | Pass | Pass |
| walter-ecommerce | Pass | Pass | Pass |
| walter-brand-voice-adapter | Pass | Pass | Pass |
| walter-agency-qc | Pass | Pass | Pass |

The sample covers all 12 indexed listings, with 35 Pass, 0 Warn and 1 Fail across the three scanners. The single Fail cell is walter-programmatic-seo (Snyk); every other verdict is Pass.

## Limitations

- Snapshot data, verified 2026-12-28: 738 combined installs across 12 indexed listings; 16 GitHub stars; MIT; last pushed 2026-06-18. Counts drift over time.
- The skills carry instructions only; humanization, detection and keyword locking require Walter MCP to be installed alongside them.
- The skills.sh listing names are prefixed (walter-seo-writer and so on) while the repo folders use shorter names (seo-writer, agency-qc); the mapping is one to one.
- Each skill is plain markdown, so behavior is only as current as the copy you installed; fork the repo to adjust the prompts.
- The suite's stated scope includes AI-detection bypass, so evaluate the output against your own editorial and platform policies.

## Related

- [Humanizer - Anti-AI-Slop Text Humanizer Setup Guide](/hermes/skills/catalog/humanizer-setup)
- [Ultimate Humanizer - Anti-AI-Slop Skill Setup Guide](/hermes/skills/catalog/ultimate-humanizer-setup)
- [Suede Skills - SEO, AI Search and Code Review Setup](/hermes/skills/catalog/jasoncolapietro-suede-creator-skills-setup)
- [AI Marketing Skills - Growth, SEO and Content Ops Setup](/hermes/skills/catalog/ericosiu-ai-marketing-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills your workflow uses; all 12 at once lengthen the skill list for little benefit.
- Install Walter MCP first, then the skill, so the humanize and detect tools are available on first use.
- Paste the SKILL.md manually for Claude.ai web or any harness that only takes a system prompt.
- Fork the repo before editing a skill; the whole point of markdown skills is that they are readable and editable.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
