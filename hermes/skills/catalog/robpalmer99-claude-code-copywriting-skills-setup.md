---
title: "Copywriting Skills - Direct Response Ads and Pages Setup"
description: "robpalmer99/claude-code-copywriting-skills: 1.1K combined installs across 8 listings; direct-response copy, ads, and landing pages."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/robpalmer99-claude-code-copywriting-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "copywriting", "direct response", "advertising"]
---

# Copywriting Skills - Setup Guide

**Source:** [robpalmer99/claude-code-copywriting-skills](https://www.skills.sh/robpalmer99/claude-code-copywriting-skills) via skills.sh - 1.1K combined installs across 8 indexed listings; first seen Dec 15, 2026 (evening sweep)
**GitHub:** 67 stars, `main` branch, last pushed 2026-11-10, one skill directory per skill at the repo root with `references/` folders. GitHub reports NOASSERTION; the README and LICENSE file state CC-BY-4.0.
**Category:** Copywriting / direct response advertising skills
**Quality Tier:** 🟡 Yellow. 8 of 8 sampled skills, 3 scanners each: 21 Pass, 3 Warn, 0 Fail.

`robpalmer99/claude-code-copywriting-skills` ships eight Claude Code skills for direct response copywriting, built by Rob Palmer on 40+ years of direct response experience and $523M+ in tracked campaign results (per the README). The skills are designed to chain: find an angle, draft the copy, review it, run a compliance pass, then tear down a live funnel.

The suite spans the whole copy workflow: long form sales copy, Meta ad copy, short form landing pages, static ad concepts, copy review, compliance checking, angle generation and funnel teardowns. Each skill lives in its own directory and triggers automatically from the YAML description in its SKILL.md.

## Installation

The README documents a manual install. Clone the repository and copy the skill folders you want into your project's `.claude/skills/` directory:

```bash
git clone https://github.com/robpalmer99/claude-code-copywriting-skills.git
cp -r claude-code-copywriting-skills/direct-response-copy /path/to/your/project/.claude/skills/
cp -r claude-code-copywriting-skills/ad-copy             /path/to/your/project/.claude/skills/
```

Or copy individual SKILL.md files and their `references/` folders by hand. Claude Code auto-detects skills from `.claude/skills/`; the YAML description in each SKILL.md triggers the skill when a request matches its purpose.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| direct-response-copy | 232 | Write sales copy that converts: landing pages, VSLs, emails, headlines, CTAs, Meta ads and upsell sequences, applying Schwartz, Hopkins, Ogilvy, Halbert, Caples, Sugarman and Collier frameworks. |
| copychief | 197 | Review and copychief sales copy, VSLs, emails, ads and landing pages line by line using direct response principles, with specific rewrites. |
| ad-copy | 193 | Write high-converting Meta (Facebook and Instagram) ad copy: primary text, headlines, descriptions and UGC/video ad scripts. |
| compliance-checker | 167 | Audit ads, landing pages, VSLs and emails against Meta, Google, TikTok, YouTube and ClickBank policies, flagging trigger words. |
| landing-page-copy | 157 | Write short-form landing page copy: bridge pages, pre-sell pages and landers that warm traffic and drive clickthrough to a VSL or offer. |
| angle-finder | 48 | Generate fresh ad angles, hooks and big ideas by mining customer language and forcing cross-domain bridges, outputting scored angle cards. |
| static-ad | 47 | Build a complete Meta static ad concept (hook, headline, description, paired image direction) and expand it with a locking variation matrix. |
| funnel-teardown | 41 | Tear down a live competitor funnel or video ad page by page, or model a proven page structure into original copy behind a compliance gate. |

No indexed listings fall below the threshold; all 8 appear above.

## Why This Matters for Hermes Agents

Direct response copywriting is a structured discipline: a hook, an angle, a bridge, a call to action, and a compliance pass before anything ships. Naming each step as a skill means a Hermes agent can invoke a known sequence instead of improvising copy each time.

The suite's chaining design is the standout: angle-finder feeds the drafting skills, copychief reviews the output, and compliance-checker gates paid submissions. That pipeline maps cleanly onto agent orchestration, where one skill's output file becomes the next skill's input.

For builders, the layout is simple to adopt: one folder per skill, a YAML description that auto-triggers, and reference files that stay beside the SKILL.md. No build step, no package manifest.

The funnel-teardown skill is worth noting for competitive work: it can model a proven page's structure into original copy behind a mandatory compliance gate, which is the kind of guardrail that keeps an agent from reproducing a competitor's page wholesale.

## Usage

| You say | What happens |
|---|---|
| "Write copy for my offer" | direct-response-copy drafts persuasive sales copy using proven direct response frameworks. |
| "Write Meta ads for this product" | ad-copy produces primary text, headlines, descriptions and UGC scripts for Facebook and Instagram. |
| "Review this sales page" | copychief critiques the copy line by line with specific rewrites. |
| "Is this ad compliant?" | compliance-checker audits the copy against platform policies and flags trigger words. |
| "Find fresh angles for my offer" | angle-finder mines customer language and outputs scored angle cards. |
| "Tear down this competitor funnel" | funnel-teardown walks the funnel page by page and flags congruency breaks. |

## Verification

Probe the skills before installing. The README and two SKILL.md files return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/robpalmer99/claude-code-copywriting-skills/main/README.md | head -20
curl -fsSL https://raw.githubusercontent.com/robpalmer99/claude-code-copywriting-skills/main/direct-response-copy/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/robpalmer99/claude-code-copywriting-skills/main/compliance-checker/SKILL.md | head -12
```

Skills live at the repo root as one directory per skill, most with a `references/` folder. Confirm the skill you want exists in the current tree before copying it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| direct-response-copy | Pass | Pass | Pass |
| copychief | Pass | Pass | Pass |
| ad-copy | Pass | Pass | Pass |
| compliance-checker | Pass | Pass | Pass |
| landing-page-copy | Pass | Pass | Pass |
| angle-finder | Pass | Pass | Warn |
| static-ad | Pass | Pass | Warn |
| funnel-teardown | Pass | Pass | Warn |

The sample covers 8 of 8 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 1,082 combined installs across 8 indexed listings; 67 GitHub stars; NOASSERTION; last pushed 2026-11-10. Counts drift over time.
- License is ambiguous: GitHub reports NOASSERTION while the README and LICENSE file state CC-BY-4.0, which asks for attribution (a link back to the blog post).
- Installation is manual (git clone plus copying folders into `.claude/skills/`); there is no skills CLI command.
- Install volume concentrates in the top four skills; angle-finder, static-ad and funnel-teardown each sit under 50 installs.
- The skills are written for Claude Code specifically, so other hosts need the folder layout adjusted.

## Related

- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [Claude Marketing - Full Marketing Department Skills Setup](/hermes/skills/catalog/claude-marketing-setup)
- [Anti-Slop - AI Copywriting Quality Skill](/hermes/skills/catalog/anti-slop-setup)
- [Marketing Skills - AI Agent Marketing Suite Setup](/hermes/skills/catalog/syntax-syndicate-marketing-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the skills you need selectively; each folder is self-contained and safe to copy alone.
- Keep each skill's `references/` folder beside its SKILL.md; the skill reads those files automatically.
- Run compliance-checker before submitting paid ads, and let funnel-teardown model proven pages rather than copy them.
- The skills chain in README order: angle-finder, then a drafting skill, then copychief, then compliance-checker.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
