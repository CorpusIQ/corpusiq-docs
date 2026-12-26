---
title: "LOGIN Claude Skills - German Marketing and Writing Suite"
description: "login-tb/claude-skills: 0.4K combined installs across 16 listings; German-language Claude skills for natural writing, DACH marketing and SEO/GEO."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/login-tb-claude-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "german writing", "seo", "geo", "marketing"]
---

# LOGIN Claude Skills - Setup Guide

**Source:** [login-tb/claude-skills](https://www.skills.sh/login-tb/claude-skills) via skills.sh - 0.4K combined installs across 16 indexed listings; first seen Dec 26, 2026 (morning sweep)
**GitHub:** 95 stars, MIT license, `main` branch, last pushed 2026-12-18, one folder per skill under `skills/<name>/SKILL.md` with docs, tests and license files, 63 files.
**Category:** German-language marketing, writing and research skills (natural German writing, DACH SEO/GEO, cold email, email deliverability, Apple HIG)
**Quality Tier:** 🟡 Yellow. 16 of 16 sampled skills, 3 scanners each: 42 Pass, 6 Warn, 0 Fail.

LOGIN-TB/claude-skills is a German-language skill collection for Claude Code, the Claude app and the API. The flagship skill vermenschlichen rewrites German text to strip AI-typical patterns, a thirteen-skill DACH marketing suite (curated German adaptations of coreyhaines31/marketingskills) covers SEO, copywriting, social, cold email, research and more, and apple-hig plus zustellbarkeit add Apple HIG auditing and email deliverability checks. Sixteen listings are indexed on skills.sh, with vermenschlichen carrying almost all of the traction (221 of 417 installs).

The collection is German-first: the skills are written in German, invoke via slash commands like `/vermenschlichen`, and target the DACH region with explicit evidence discipline, where claims need a source and a date and estimates stay labeled.

## Installation

The README installs skills as a Claude Code plugin marketplace; it carries no `npx skills add` line. The skills.sh listing command is:

```bash
npx skills add login-tb/claude-skills
```

Register the repo as a plugin marketplace, then install individual skills:

```text
/plugin marketplace add LOGIN-TB/claude-skills
/plugin install vermenschlichen@login-skills
/plugin install seo-audit@login-skills
```

Install the whole marketing bundle with `/plugin install marketing-dach@login-skills` (either the bundle or individual marketing skills, not both). From Claude Code 2.1.275 you can combine marketplace and install in one step with `/plugin install gegenprobe --marketplace LOGIN-TB/claude-skills`. Manual install clones the repo and copies a skill folder into `~/.claude/skills/` (global) or `.claude/skills/` (per project); newly copied skills only appear in a new session. For the Claude app, zip one skill folder at a time and upload it at claude.ai/customize/skills.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| vermenschlichen | 221 | Natural, factual German writing: rewrite drafts to strip AI-typical patterns, with a self-check. |
| cold-email | 17 | B2B cold outreach drafts with section 7 UWG checks and a visible send blocker. |
| copywriting | 16 | Website copy that pairs capability, effect and evidence without manipulative patterns. |
| social | 15 | Organic social posts with ad labeling, rights checks and alt text. |
| seo-audit | 15 | Technical, on-page and international SEO checks for DACH with reproducible evidence. |
| competitor-profiling | 15 | Source-based profiles of single competitors with a claim ledger. |
| product-marketing | 14 | Keep ICP, jobs-to-be-done and objections in .agents/product-marketing.md. |
| content-strategy | 14 | Content portfolios from demand, evidence and production capacity. |
| ai-seo | 14 | Visibility and citation in AI answer systems (AEO/GEO) for DACH. |
| lead-magnets | 13 | Gated content with minimal forms and consent separated from delivery. |
| image | 13 | Image briefings, screenshots, generative images and German alt text. |
| customer-research | 13 | Interviews and surveys with consent, pseudonymization and sampling discipline. |
| zustellbarkeit | 12 | Check email drafts and received spam for deliverability signals (RFC 8058, tracking pixels). |
| marketing-ideas | 12 | Marketing hypotheses ranked into measurable experiment briefs. |
| competitors | 12 | Comparison and alternative pages with a claim ledger and price date. |
| apple-hig | 1 | Apple Human Interface Guidelines for native and HIG-inspired UI, with a local validator. |

No indexed listings fall below the threshold; all 16 appear above.

## Why This Matters for Hermes Agents

These skills encode a working attitude, not just prompts: claims need evidence with a source and date, estimates stay labeled as estimates, personal data is minimized, and external actions such as send, publish, track or buy need a separate approval. For a Hermes agent writing German-facing content, that discipline is the differentiator from generic marketing skills. vermenschlichen in particular targets the AI-writing tells that hurt credibility, ending with a self-check before output. The DACH suite gives marketing, SEO/GEO and research skills that already know the German legal context (section 7 UWG for cold email) and DACH conventions. The apple-hig skill turns Apple's guidelines into verifiable acceptance criteria with a local Python validator. The cost is that everything is German-first, so English or non-DACH workflows are out of scope.

## Usage

| You say | What happens |
|---|---|
| "Rewrite this German draft so it does not read like AI" | Loads vermenschlichen and rewrites toward natural, factual German with a self-check. |
| "Why did this email land in spam?" | Loads zustellbarkeit and checks link text, headers and tracking pixels, then explains. |
| "Check our SEO after this relaunch" | Loads seo-audit and returns reproducible crawling, indexing and rendering findings. |
| "Will people find us in ChatGPT or Perplexity?" | Loads ai-seo to assess AEO/GEO visibility, citation and extractability. |
| "Draft a cold email to these prospects" | Loads cold-email and returns a draft with a visible send blocker pending approval. |
| "Audit our iOS app against the Apple HIG" | Loads apple-hig and produces findings with sources and a validation script. |
| "Plan our content portfolio for next quarter" | Loads content-strategy to build topics from demand, evidence and production capacity. |

## Verification

Confirm the README and a sample skill file exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/login-tb/claude-skills/main/README.md | head -40
curl -fsSL https://raw.githubusercontent.com/login-tb/claude-skills/main/skills/vermenschlichen/SKILL.md | head -12
```

After installing, confirm the skill folder exists under `skills/` and read the SKILL.md frontmatter for the trigger wording. The README's Enthaltene Skills section describes each skill; several SKILL.md files carry no frontmatter description, so the README is the fuller reference.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| vermenschlichen | Pass | Pass | Warn |
| cold-email | Pass | Pass | Pass |
| copywriting | Pass | Pass | Pass |
| social | Pass | Pass | Pass |
| seo-audit | Pass | Pass | Pass |
| competitor-profiling | Pass | Pass | Warn |
| product-marketing | Pass | Pass | Pass |
| content-strategy | Pass | Pass | Pass |
| ai-seo | Pass | Pass | Warn |
| lead-magnets | Pass | Pass | Pass |
| image | Pass | Pass | Pass |
| customer-research | Pass | Pass | Warn |
| zustellbarkeit | Pass | Pass | Pass |
| marketing-ideas | Pass | Pass | Pass |
| competitors | Pass | Pass | Pass |
| apple-hig | Warn | Pass | Warn |

The sample covers all 16 indexed listings, with 42 Pass, 6 Warn and no Fail across the three scanners. The six Warn cells sit in Snyk for vermenschlichen, competitor-profiling, ai-seo and customer-research, and in Gen Agent Trust Hub plus Snyk for apple-hig. No scanner reported a Fail.

## Limitations

- Snapshot data, verified 2026-12-26: 417 combined installs across 16 indexed listings; 95 GitHub stars; MIT; last pushed 2026-12-18. Counts drift over time.
- The skills are German-language and DACH-focused; English and non-DACH workflows are out of scope.
- The repo also ships a four-skill gegenprobe plugin (zielklar, pruefstand, pruefen, nachlese) that is not in the skills.sh index.
- The thirteen marketing skills are curated German adaptations of coreyhaines31/marketingskills, not official versions; provenance and diffs live in THIRD_PARTY_NOTICES.md and docs/UPSTREAM-AENDERUNGEN.md.
- Installing a skill does not authorize the external actions it describes; send, publish, track and buy still need a separate approval, and legal references are checkpoints, not legal advice.

## Related

- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)
- [Infrasity Dev GTM Skills - SEO, GEO and Marketing Setup](/hermes/skills/catalog/infrasity-dev-gtm-skills-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [Claude Marketing Skills - Marketer Agent Suite Setup](/hermes/skills/catalog/dgtldept-claude-marketing-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Invoke skills by slash command (/vermenschlichen, /seo-audit) or let the frontmatter description route them automatically.
- Install the marketing-dach bundle or individual marketing skills, never both, to avoid double loading.
- Newly copied skills only appear in a new session, so restart the agent after a manual copy.
- For the Claude app, zip one skill folder at a time; the archive folder name must match the skill name.
- Treat the SKILL.md frontmatter description as the loading trigger; most skills rely on it to be picked up at the right moment.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
