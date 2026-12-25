---
title: "Hormozi Skills - Offer Building Suite Setup"
description: "alexsmedile/hormozi-skills: 3.5K combined installs across 18 listings; Hormozi-style offer building, pricing, objection handling and pitching skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/alexsmedile-hormozi-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "offer building", "sales copy", "pricing"]
---

# Hormozi Skills - Setup Guide

**Source:** [alexsmedile/hormozi-skills](https://www.skills.sh/alexsmedile/hormozi-skills) via skills.sh - 3.5K combined installs across 18 indexed listings; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 376 stars, MIT license, `main` branch, last pushed 2026-10-06, one skill per top-level folder (`skills/<name>/SKILL.md` with a few reference files), 40 files.
**Category:** Offer building and sales copy (Hormozi frameworks for market research, offer structure, pricing, pitch, hooks and landing pages)
**Quality Tier:** 🟠 Orange. 18 of 18 sampled skills, 3 scanners each: 53 Pass, 0 Warn, 1 Fail.

alexsmedile/hormozi-skills is an open-source skill library that turns a business idea into a complete, sellable offer using Alex Hormozi's frameworks. The repository bundles 18 skills plus a hormozi-orchestrator agent and five subagents, so a coding agent can run market research, offer structure, pricing, pitch, hooks and landing page copy in one session and write the results to files.

Every skill works standalone with no prior context needed, and the library is built on the Value Equation from $100M Offers and $100M Leads. The README documents 17 skills while the tree and skills.sh both carry 18 (create-plugin has no README entry).

## Installation

The README installs the library as a Claude Code plugin, a Codex plugin, or a manual clone. It carries no `npx skills add` line; the skills.sh listing command is `npx skills add alexsmedile/hormozi-skills`.

```bash
# Claude Code plugin
/plugin marketplace add alexsmedile/hormozi-skills
/plugin install hormozi-skills@hormozi-skills

# Codex plugin
codex plugin install https://github.com/alexsmedile/hormozi-skills
```

For the raw skill files instead of a plugin, clone the repository and copy the skill and agent folders into the Claude config:

```bash
git clone https://github.com/alexsmedile/hormozi-skills
cd hormozi-skills
cp -r skills/ agents/ ~/.claude/
```

After installing, invoke the hormozi-orchestrator agent or call a specific skill by name.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| hormozi-offer | 234 | Build a Grand Slam Offer from any idea, product, service or expertise. |
| hormozi-hooks | 222 | Generate scroll-stopping Hormozi-style hooks for posts, ads and emails. |
| objection-destroyer | 212 | Turn objections into reasons to buy by shifting beliefs, not pushing harder. |
| audit-offer | 210 | Audit an offer against the Value Equation and return specific fixes. |
| hormozi-pitch | 197 | Turn an offer into a Hormozi-style pitch ready for launch or sales. |
| pricing-strategy | 197 | Set a value-anchored price with tiers and a justification story. |
| value-perception | 196 | Raise how valuable an offer feels without raising cost. |
| offer-angles | 196 | Generate multiple positioning angles to find what converts. |
| landing-page-copy | 193 | Build a high-converting Hormozi-style landing page from an offer. |
| market-research | 191 | Find the market, extract customer pain and validate demand. |
| bonus-stack | 190 | Design a bonus stack that kills objections and lifts perceived value. |
| productize | 186 | Turn services into products with an offer ladder and upsells. |
| business-model | 183 | Choose a business model that monetizes skills and expertise. |
| idea-to-product | 182 | Run the full Lean Offer System from idea to sellable offer to pitch. |
| value-accelerator | 180 | Cut time to first result to lift conversions and cut drop-off. |
| dfy-dwy-diy | 179 | Pick the delivery model: Done For You, Done With You or Do It Yourself. |

The remaining 2 indexed listings range from 169 to 178 installs.

## Why This Matters for Hermes Agents

Offers are where founders lose money without knowing it: vague positioning, prices picked by feel, and a missing sales layer. This library turns the vague ask "help me grow my business" into a structured pipeline, so a Hermes agent produces market research, an offer, pricing, hooks, a pitch and a landing page instead of a list of vague advice.

Each skill is small and standalone, which suits agents that route by description: a builder can drop in only audit-offer or pricing-strategy for one job without loading the whole pipeline. The hormozi-orchestrator and its subagents add a dependency-ordered flow, from market to offer to value and pricing to sales, for agents that want the end-to-end run.

The value is real but bounded: the outputs are text files that encode a repeatable methodology, not verified market data. Use them to structure and write, and confirm the underlying claims against real customer conversations before shipping.

## Usage

| You say | What happens |
|---|---|
| "Turn my idea into an offer" | Loads hormozi-offer and writes a complete OFFER.md with avatar, obstacles and a value stack. |
| "Audit my current offer" | Loads audit-offer, scores each dimension and returns priority fixes. |
| "Write hooks for my ad" | Loads hormozi-hooks and returns multiple variations across hook types. |
| "Price my course" | Loads pricing-strategy and produces a value-anchored price with tiers. |
| "Write my landing page copy" | Loads landing-page-copy and writes a section-by-section sales page. |
| "Run the whole pipeline from scratch" | Runs the hormozi-orchestrator agent, which interviews you and delegates to subagents. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/alexsmedile/hormozi-skills/main/skills/hormozi-offer/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/alexsmedile/hormozi-skills/main/skills/idea-to-product/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| hormozi-offer | Pass | Pass | Pass |
| hormozi-hooks | Pass | Pass | Pass |
| objection-destroyer | Pass | Pass | Pass |
| audit-offer | Pass | Pass | Pass |
| hormozi-pitch | Pass | Pass | Pass |
| pricing-strategy | Pass | Pass | Pass |
| value-perception | Pass | Pass | Pass |
| offer-angles | Pass | Pass | Pass |
| landing-page-copy | Pass | Pass | Pass |
| market-research | Pass | Pass | Fail |
| bonus-stack | Pass | Pass | Pass |
| productize | Pass | Pass | Pass |
| business-model | Pass | Pass | Pass |
| idea-to-product | Pass | Pass | Pass |
| value-accelerator | Pass | Pass | Pass |
| dfy-dwy-diy | Pass | Pass | Pass |
| effort-reduction | Pass | Pass | Pass |
| create-plugin | Pass | Pass | Pass |

The sample covers all 18 indexed listings, with 53 Pass, 0 Warn and 1 Fail across the three scanners. The single Fail cell lands in market-research (Snyk); every other verdict is Pass.

## Limitations

- Snapshot data, verified 2026-12-24: 3,495 combined installs across 18 indexed listings; 376 GitHub stars; MIT; last pushed 2026-10-06. Counts drift over time.
- The README documents 17 skills while the tree and skills.sh both carry 18; create-plugin has no README entry.
- Outputs are generated text files that encode the Hormozi methodology; market and demand claims need real customer validation before you ship.
- The skills produce offer and pitch documents, not verified conversion data, so treat them as drafts to test.
- Install commands differ by agent: the README shows Claude Code and Codex plugin flows plus a manual clone, with no npx skills command.

## Related

- [Borghei Claude Skills - 385 Business Skill Library](/hermes/skills/catalog/borghei-claude-skills-setup)
- [Startup Validation Skills - Design, Pitch and Positioning](/hermes/skills/catalog/startup-validation-skills-setup)
- [Ecommerce SEO Audit Skill - Storefront SEO Setup](/hermes/skills/catalog/affilino-ecommerce-seo-audit-skill-setup)
- [Boring Marketing Skills - Marketing Operator Suite Setup](/hermes/skills/catalog/boring-marketing-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills a job needs instead of the whole library, so the agent's skill list stays short.
- Call any skill directly by name (for example audit-offer or pricing-strategy); each works standalone.
- Give the hormozi-orchestrator a plain-language brain dump; it interviews you and detects your funnel stage.
- Ask for the result file (OFFER.md, PITCH.md, LANDING_PAGE.md), not just a chat answer.
- Confirm market and demand claims against real customers before treating an output as final.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
