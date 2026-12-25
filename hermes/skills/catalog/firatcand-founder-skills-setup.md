---
title: "Founder Skills - B2B SaaS Go-to-Market Setup"
description: "firatcand/founder-skills: 1.2K combined installs across 20 listings; founder skills for B2B SaaS GTM, product, engineering, design and content."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/firatcand-founder-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "founder", "gtm", "b2b saas"]
---

# Founder Skills - Setup Guide

**Source:** [firatcand/founder-skills](https://www.skills.sh/firatcand/founder-skills) via skills.sh - 1.2K combined installs across 20 indexed listings; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 47 stars, MIT license, `main` branch, last pushed 2026-07-02, one SKILL.md per top-level folder with a references/ knowledge base, 51 files.
**Category:** Founder operations and B2B SaaS go-to-market (GTM, product, engineering, design, content)
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 56 Pass, 2 Warn, 2 Fail.

firatcand/founder-skills is a catalog of Claude Code skills for founders building B2B SaaS, covering go-to-market, product, engineering, design and content. It is built by a three-time founder who scaled an open-source authorization platform to Fortune 100 companies and acquisition, and it encodes those playbooks as reusable agent instructions.

The 20 indexed listings span pricing, positioning, copywriting, sales, prospecting, PLG, SEO, product specs, architecture, DevOps, data analysis, video scripting and design. Each skill is a SKILL.md file with an optional references/ knowledge base that loads only when the skill activates.

## Installation

Install every skill or one by name with the skills CLI. The repository README shows the Claude Code agent flag plus a cross-agent installer:

```bash
npx skills add firatcand/founder-skills --list
npx skills add firatcand/founder-skills --skill copywriter-skill -a claude-code
npx skills add firatcand/founder-skills --all -a claude-code
npx skills add firatcand/founder-skills --skill copywriter-skill -g -a claude-code
npx openskills install firatcand/founder-skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| product-position | 111 | Positioning and messaging: who a B2B SaaS product is for, its category, alternatives, differentiation and value props. |
| pricing | 82 | Set, audit or redesign SaaS pricing: value metric, tier structure, packaging, discounts and pricing page. |
| copywriter-skill | 82 | Commercial copy that drives action: landing pages, emails, CTAs, headlines and value props. |
| software-architect | 81 | Architecture and tech-stack decisions: monolith vs microservices, database type, caching, CQRS, migrations. |
| sales-skill | 80 | B2B SaaS sales execution: discovery, demos, objection handling, MEDDPICC, deal reviews and negotiation. |
| plg-skill | 80 | Product-led growth: freemium and trial design, activation metrics, PQL definitions and viral loops. |
| prospecting | 79 | Find and prioritize B2B prospects: ICP definition, account tiering, cadences, cold calling and LinkedIn outreach. |
| motion-picture | 77 | Plan video motion and visual craft: shot lists, storyboards, color scripts, pacing and transitions. |
| product-spec | 76 | Scope and audit product specs: PRDs, feature specs, user stories and acceptance criteria. |
| data-analysis | 76 | Product and GTM analytics: metric hierarchies, funnels, cohort retention, churn and A/B tests. |
| script-writer-skill | 75 | Spoken-word scripts for video and podcast: hooks, retention and CTAs for short-form and long-form. |
| channel-expert | 75 | Acquisition channel strategy: outbound vs inbound, paid vs PLG, budget allocation and CAC checks. |
| seo | 71 | SEO and AI-engine visibility for early-stage sites: keyword strategy, audits, schema and AEO. |
| devops | 70 | Cloud architecture, CI/CD, Kubernetes, infrastructure-as-code, observability and SRE. |
| design | 63 | UI/UX audits, design specs and brand foundations for non-designers. |
| ui-design | 13 | Indexed listing with no directory or description in the repository tree; confirm behavior before use. |

The remaining 4 indexed listings range from 10 to 12 installs.

## Why This Matters for Hermes Agents

Founders ask agents for everything from pricing to landing-page copy, and a generic agent answers from priors instead of a playbook. This suite packages founder-specific craft into small, task-scoped skills so a Hermes agent reaches for positioning, pricing or prospecting rules rather than improvising.

Each skill separates a lightweight description (always loaded for triggering) from a references/ knowledge base that loads only on activation, so the context stays lean and the depth arrives when a job needs it.

The suite covers the whole founder loop: position and price before writing copy, run sales and prospecting for pipeline, spec and architect the product, then measure it with data-analysis and tune the channel mix with channel-expert. For builders wiring agents into an actual SaaS workflow, that is a single repository spanning GTM through engineering.

## Usage

| You say | What happens |
|---|---|
| "Position my B2B SaaS product" | Loads product-position and builds a category, differentiation and messaging hierarchy. |
| "Write landing page copy" | Loads copywriter-skill and produces action-driving copy grounded in Ogilvy and Hopkins. |
| "Review my pricing" | Loads pricing and audits the value metric, tiers and packaging. |
| "Design a cold outreach cadence" | Loads prospecting and builds an ICP, account tiers and a multi-channel cadence. |
| "Spec out this feature" | Loads product-spec and writes a PRD with user stories and acceptance criteria. |
| "Which channels should we invest in" | Loads channel-expert and sanity-checks CAC, LTV:CAC and budget allocation. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/firatcand/founder-skills/main/copywriter-skill/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/firatcand/founder-skills/main/product-position/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| product-position | Pass | Pass | Pass |
| pricing | Fail | Pass | Pass |
| copywriter-skill | Pass | Pass | Warn |
| software-architect | Pass | Pass | Pass |
| sales-skill | Pass | Pass | Pass |
| plg-skill | Pass | Pass | Pass |
| prospecting | Pass | Pass | Pass |
| motion-picture | Pass | Pass | Pass |
| product-spec | Pass | Pass | Pass |
| data-analysis | Fail | Pass | Pass |
| script-writer-skill | Pass | Pass | Pass |
| channel-expert | Pass | Pass | Pass |
| seo | Pass | Pass | Pass |
| devops | Pass | Pass | Pass |
| design | Pass | Pass | Pass |
| ui-design | Pass | Pass | Pass |
| graphic-design | Pass | Pass | Warn |
| prompt-architect | Pass | Pass | Pass |
| ux-design | Pass | Pass | Pass |
| prompt-engineering-patterns | Pass | Pass | Pass |

The sample covers all 20 indexed listings, with 56 Pass, 2 Warn and 2 Fail across the three scanners. The two Fail cells sit on pricing and data-analysis (Gen Agent Trust Hub); the two Warn cells sit on copywriter-skill (Snyk) and graphic-design (Socket).

## Limitations

- Snapshot data, verified 2026-12-24: 1,234 combined installs across 20 indexed listings; 47 GitHub stars; MIT; last pushed 2026-07-02. Counts drift over time.
- Five indexed listings (ui-design, graphic-design, prompt-architect, ux-design, prompt-engineering-patterns) carry install counts but have no matching directory in the current repository tree, so their contents could not be reviewed here.
- The README install examples target Claude Code with `-a claude-code`; other agents use the `npx openskills install` alternative.
- Skills load a full SKILL.md plus references only when activated, so capability depth depends on those files being present.

## Related

- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [Claude Cybersecurity Skills - Security Operations Setup](/hermes/skills/catalog/claude-cybersecurity-skills-setup)
- [Julianromli Skills - Frontend and Product Craft](/hermes/skills/catalog/julianromli-ai-skills-setup)
- [OneWave Claude Skills - Business and Agent Skills Setup](/hermes/skills/catalog/onewave-claude-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Browse first with `--list`, then install one skill at a time with `--skill <name>`.
- Ask for the outcome (positioning, pricing, a spec), not the skill name; the agent picks from the description.
- Install globally with `-g` only when you want the skill in every project.
- Pair data-analysis with product-spec so success metrics are defined inside the spec.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
