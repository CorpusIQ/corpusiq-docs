---
title: "Marketing Growth Skills - Israeli Market Setup Guide"
description: "skills-il/marketing-growth: 0.4K combined installs across 13 listings; marketing and growth skills for the Israeli market."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/skills-il-marketing-growth-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "marketing", "growth", "hebrew", "israel"]
---

# Marketing Growth Skills - Setup Guide

**Source:** [skills-il/marketing-growth](https://www.skills.sh/skills-il/marketing-growth) via skills.sh - 0.4K combined installs across 13 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 7 stars, MIT license, `master` branch, last pushed 2026-11-30, skills at `<name>/SKILL.md` with per-skill SKILL_HE.md, metadata.json and references (147 files).
**Category:** Marketing / growth (Israeli market)
**Quality Tier:** 🟡 Yellow. 13 of 13 sampled skills, 3 scanners each: 34 Pass, 5 Warn, 0 Fail.

Marketing and Growth Skills is a collection of AI agent skills for Israeli marketing, growth hacking and content strategy, part of the Skills IL organization of curated agent skills for Israeli developers. Each skill ships an English SKILL.md, a Hebrew SKILL_HE.md, a metadata.json, an evidence.json and a references directory, plus small Python scripts where a skill needs calculation or automation.

The thirteen skills cover the Israeli marketing stack end to end: social content, paid ads, content marketing, email sequences, Hebrew SEO and GEO, LinkedIn strategy, surveys, presentations, market-fit assessment, product launch, salary negotiation, app store optimization, and Hebrew podcast post-production. The Hebrew-language skills handle RTL rendering, Israeli holidays and local regulations, which generic marketing tools mishandle.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add skills-il/marketing-growth
```

The README's install paths are Claude Code or a full clone:

```bash
# Claude Code
claude install github:skills-il/marketing-growth/hebrew-seo-toolkit

# Or clone the full repo
git clone https://github.com/skills-il/marketing-growth.git
```

Each skill directory holds a SKILL.md plus a SKILL_HE.md (Hebrew) and its own scripts and references, so a single skill can be pointed at directly from the clone.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| israeli-social-content | 206 | Create social media content optimized for Israeli audiences across Facebook, Instagram, TikTok and LinkedIn. |
| israeli-paid-ads | 28 | Create and optimize paid ad campaigns for the Israeli market across Google Ads, Meta and Israeli platforms. |
| israeli-content-marketing | 26 | Plan Israeli content marketing: Hebrew SEO, AI-search AEO, tech media outreach and B2B content. |
| israeli-email-sequences | 22 | Design email sequences for the Israeli market with Hebrew RTL rendering and anti-spam compliance. |
| hebrew-seo-geo-toolkit | 22 | Audit Israeli sites for Hebrew SEO and GEO across Google.co.il and AI search engines. |
| israeli-linkedin-strategy | 21 | Develop bilingual Hebrew/English LinkedIn strategy for the Israeli tech ecosystem. |
| hebrew-survey-builder | 21 | Write Hebrew surveys (NPS, CSAT, event feedback) and deploy as Google Forms or paste into survey tools. |
| presentation-generator | 19 | Generate RTL-first Hebrew presentations with full right-to-left support. |
| israeli-market-fit | 18 | Assess whether a product fits the Israeli market before building, launching or localizing. |
| israeli-product-launch | 17 | Plan and execute product launches for the Israeli tech market: media outreach and VC demo day prep. |
| israeli-tech-salary-negotiator | 14 | Benchmark Israeli tech salaries and craft data-driven negotiation strategies. |
| israeli-aso | 13 | Optimize app store listings for Israeli users with Hebrew metadata, keywords and screenshots. |
| hebrew-podcast-postproduction | 10 | Generate Hebrew podcast post-production packages: RTL show notes, chapter markers and clips. |

No indexed listings fall below the threshold; all 13 appear above.

## Why This Matters for Hermes Agents

Marketing skills that assume a US market fail in Israel in concrete ways: right-to-left Hebrew text breaks in generic tools, the Jewish and national holiday calendar changes send timing, and Israel's anti-spam law (Chok HaSpam) and ad regulations impose compliance steps a general skill will not know. These skills encode that local context in references and scripts.

The dual-language layout is the pattern worth copying: every skill ships an English SKILL.md and a Hebrew SKILL_HE.md, so the same skill serves an agent working in either language, and the metadata.json and evidence.json make the skill's claims auditable.

For a builder targeting the Israeli tech ecosystem, the suite closes the loop from market-fit assessment through launch, paid and organic distribution, and the salary-negotiation skill even covers the hiring side of the market.

## Usage

| You say | What happens |
|---|---|
| "Plan social content for our Israeli launch" | israeli-social-content drafts Hebrew posts with platform-specific timing and hashtags. |
| "Will this product work in Israel?" | israeli-market-fit produces a market-fit report with segment sizing and a go/pivot/no-go verdict. |
| "Audit our site's Hebrew SEO and AI visibility" | hebrew-seo-geo-toolkit audits the site and returns a prioritized fix list. |
| "Write a Hebrew NPS survey" | hebrew-survey-builder writes the survey and can deploy it as a live Google Form. |
| "Set up an Israeli email sequence" | israeli-email-sequences designs the sequence with RTL rendering and Chok HaSpam compliance. |
| "Make a Hebrew pitch deck" | presentation-generator produces an RTL-first Hebrew presentation. |
| "Prepare our Israeli product launch" | israeli-product-launch plans media outreach and VC demo day preparation. |

## Verification

Confirm a skill file exists on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/skills-il/marketing-growth/master/israeli-social-content/SKILL.md | head -12
```

After installing, confirm the skill directory holds both SKILL.md and SKILL_HE.md, then run the skill's self-checks if it ships scripts (for example hebrew-seo-geo-toolkit's audit script).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| israeli-social-content | Pass | Pass | Pass |
| israeli-paid-ads | Pass | Pass | Pass |
| israeli-content-marketing | Pass | Pass | Pass |
| israeli-email-sequences | Pass | Pass | Pass |
| hebrew-seo-geo-toolkit | Pass | Pass | Pass |
| israeli-linkedin-strategy | Pass | Pass | Pass |
| hebrew-survey-builder | Pass | Pass | Warn |
| presentation-generator | Pass | Pass | Pass |
| israeli-market-fit | Pass | Pass | Warn |
| israeli-product-launch | Pass | Pass | Pass |
| israeli-tech-salary-negotiator | Pass | Pass | Warn |
| israeli-aso | Pass | Pass | Pass |
| hebrew-podcast-postproduction | Warn | Warn | Pass |

The sample covers all 13 indexed listings. Three skills carry a Snyk Warn and hebrew-podcast-postproduction carries a Gen Agent Trust Hub Warn plus a Socket Warn; none carries a Fail. Review hebrew-podcast-postproduction before running it, as it is the only listing with a Gen Agent Trust Hub Warn.

## Limitations

- Snapshot data, verified 2026-12-19: 437 combined installs across 13 indexed listings; 7 GitHub stars; MIT license; last pushed 2026-11-30. Counts drift over time.
- The install index lists 13 skills, while the README's own skills table names only three (hebrew-seo-toolkit, israeli-product-launch, israeli-linkedin-strategy); the tree carries all 13.
- The repo is built for the Israeli market specifically; the Hebrew-language references and holiday timings do not generalize to other markets.
- Some skills carry legal disclaimers in their descriptions (for example israeli-email-sequences is not legal advice, israeli-market-fit is commercial analysis only).
- The `master` branch is the default; do not assume `main`.

## Related

- [Infrasity Dev GTM Skills - SEO, GEO and Marketing Setup](/hermes/skills/catalog/infrasity-dev-gtm-skills-setup)
- [OpenClaudia Skills - 78-Skill Marketing Toolkit Setup](/hermes/skills/catalog/openclaudia-skills-setup)
- [AI Business Skills - 147-Skill Marketing Team for Agents](/hermes/skills/catalog/ai-business-skills-setup)
- [Claude Marketing Skills - Marketer Agent Suite Setup](/hermes/skills/catalog/dgtldept-claude-marketing-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the Hebrew SKILL_HE.md when the target audience is Hebrew-first; it carries RTL and local wording the English file omits.
- Respect the legal disclaimers: email-sequences and salary-negotiator are not legal or tax advice, and market-fit is commercial analysis only.
- Use the skill's own scripts (keyword research, audit, calculators) rather than hand-rolling Hebrew tooling.
- Time sends around Israeli holidays and the Sunday-Thursday work week, which the references encode.
- Point the agent at a single skill directory from the clone when you only need one skill, rather than the full repo.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
