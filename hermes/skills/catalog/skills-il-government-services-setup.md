---
title: "Government Services Skills - Israeli Public API Setup"
description: "skills-il/government-services: 1.1K combined installs across 31 listings; AI agent skills for Israeli government APIs and digital services."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/skills-il-government-services-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "government", "public data", "israel"]
---

# Government Services Skills - Setup Guide

**Source:** [skills-il/government-services](https://www.skills.sh/skills-il/government-services) via skills.sh - 1.1K combined installs across 31 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 17 stars, MIT license, `master` branch, last pushed 2026-11-30, 31 skills at the repo root (`<name>/SKILL.md`) with bilingual SKILL_HE.md files, references, and Python scripts (365 files).
**Category:** Government / civic data
**Quality Tier:** 🟡 Yellow. 20 of 31 sampled skills, 3 scanners each: 54 Pass, 6 Warn, 0 Fail.

Government Services Skills is part of the Skills IL organization, a curated set of agent skills for Israeli developers. The suite covers Israeli government APIs and civic services: open data from data.gov.il, National Insurance (Bituach Leumi) benefits, real estate, reserve duty rights, vehicle ownership, land tenders, public transit, education, and the drug database.

Each skill ships a bilingual SKILL.md and SKILL_HE.md, an evidence.json, metadata.json, references, and where useful a Python script (for example a benefit or purchase-tax calculator). The skills are explicit about scope: they disclaim legal and medical advice, and route between adjacent skills so a real estate ask does not drift into a land tender ask.

## Installation

The README installs one skill at a time (it carries no `npx skills add` line; the skills.sh listing command is `npx skills add skills-il/government-services`):

```bash
claude install github:skills-il/government-services/israeli-bituach-leumi
```

Or clone the full repo and copy the skill folders you need into your agent's skills directory:

```bash
git clone https://github.com/skills-il/government-services.git
```

Each skill is self-contained at the repo root, so you can install only the services you use.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| israel-gov-api | 179 | Discover, query, and analyze Israeli government open data from data.gov.il (CKAN API). |
| israeli-bituach-leumi | 174 | Navigate National Insurance (Bituach Leumi) benefits, eligibility, contributions, and claim forms. |
| israeli-real-estate | 168 | Israeli real estate data, comparable-sales analysis, and transaction guidance. |
| israeli-miluim-manager | 162 | Guide Israeli reserve duty (miluim) rights, compensation, tax benefits, and employer obligations. |
| israeli-vehicle-manager | 157 | Manage vehicle ownership: annual test, registration renewal, used car checks, insurance. |
| israeli-land-tenders | 20 | Israeli Land Authority (RMI) tender data and bid process navigation. |
| israeli-gov-form-automator | 17 | Automate government form filling via Playwright and PDF population. |
| israeli-company-lookup | 17 | Look up Israeli companies and understand business entity types. |
| israeli-address-autocomplete | 15 | Format, validate, and geocode Israeli addresses with postal and city codes. |
| israeli-bureaucracy-decoder | 14 | Decode government letters and forms into plain language with deadlines. |
| israeli-statistics | 13 | Access Central Bureau of Statistics data: CPI, housing prices, GDP, demographics. |
| israeli-public-transit | 12 | Transit routing, schedules, and real-time arrivals for bus, train, and light rail. |
| israeli-unemployment-benefits-navigator | 12 | Walk through unemployment benefits end to end: eligibility, calculation, application. |
| israeli-education-system | 11 | Navigate education: Bagrut exams, psychometric test, university admissions. |
| israeli-drug-database | 11 | Query the pharmaceutical database for drug info, coverage, generics, and pricing. |
| israeli-digital-nomad-navigator | 11 | Guide digital-nomad life abroad for Israelis while keeping an Israeli foothold. |
| israeli-aliyah-customs-shipment-planner | 11 | Plan the 3-shipment customs exemption for new olim (immigrants). |

The remaining 14 indexed listings range from 3 to 10 installs.

## Why This Matters for Hermes Agents

Government services are a domain where a wrong form, a missed deadline, or a misread eligibility rule costs real money and time. These skills encode the domain rules, form numbers, and timelines in one place, so an agent does not have to reconstruct them from search results each time.

The routing is deliberate. Each skill names its neighbors and says when to hand off: unemployment benefits go to israeli-unemployment-benefits-navigator, war property damage to israeli-war-damage-claims, and general relocation to israeli-relocation-abroad, so a broad civic ask is routed to the right specialist rather than answered by the closest match.

The structure is also a good template for any domain skill suite: bilingual SKILL.md plus SKILL_HE.md, an evidence file, a metadata file, references, and a small calculator script per skill, with a domain checklist the agent must satisfy before answering.

## Usage

| You say | What happens |
|---|---|
| "How much maternity pay am I entitled to?" | israeli-bituach-leumi walks eligibility, contributions, and the claim form. |
| "Check eligibility for unemployment benefits" | israeli-unemployment-benefits-navigator checks the qualifying period and calculates the benefit. |
| "What does this Tax Authority letter mean?" | israeli-bureaucracy-decoder explains the letter and the deadline in plain language. |
| "Search data.gov.il for housing datasets" | israel-gov-api queries the CKAN API for matching datasets. |
| "What is the purchase tax on this apartment?" | israeli-real-estate calculates mas rechisha and maps the transaction. |
| "Look up this company number" | israeli-company-lookup reads the registrar record and explains the entity type. |
| "What are my reserve duty tax credits?" | israeli-miluim-manager covers the payment tracks and tax benefits. |

## Verification

Confirm the skill files exist on the `master` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/skills-il/government-services/master/israel-gov-api/SKILL.md | head -10
curl -fsSL https://raw.githubusercontent.com/skills-il/government-services/master/israeli-bituach-leumi/SKILL.md | head -10
```

After installing, confirm the skill folder landed in your agent's skills directory, and read the skill's `references/domain-checklist.md` before relying on its output.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| israel-gov-api | Pass | Warn | Pass |
| israeli-bituach-leumi | Pass | Pass | Pass |
| israeli-real-estate | Pass | Pass | Pass |
| israeli-miluim-manager | Pass | Pass | Pass |
| israeli-vehicle-manager | Pass | Pass | Pass |
| israeli-land-tenders | Pass | Pass | Pass |
| israeli-gov-form-automator | Pass | Pass | Warn |
| israeli-company-lookup | Pass | Pass | Warn |
| israeli-address-autocomplete | Warn | Pass | Pass |
| israeli-bureaucracy-decoder | Pass | Pass | Warn |
| israeli-statistics | Pass | Pass | Pass |
| israeli-public-transit | Pass | Pass | Warn |
| israeli-unemployment-benefits-navigator | Pass | Pass | Pass |
| israeli-education-system | Pass | Pass | Pass |
| israeli-drug-database | Pass | Pass | Pass |
| israeli-digital-nomad-navigator | Pass | Pass | Pass |
| israeli-aliyah-customs-shipment-planner | Pass | Pass | Pass |
| israeli-war-damage-claims | Pass | Pass | Pass |
| israeli-relocation-abroad | Pass | Pass | Pass |
| israeli-election-data | Pass | Pass | Pass |

The sample covers 20 of 31 indexed listings. Zero fails; six warns spread across the three scanners (one on the Gen Agent Trust Hub, one on Socket, four on Snyk). The other 11 listings carry no skills.sh verdicts.

## Limitations

- Snapshot data, verified 2026-12-20: 1,123 combined installs across 31 indexed listings; 17 GitHub stars; MIT license; last pushed 2026-11-30. Counts drift over time.
- The skills target Israeli government services and Hebrew-language forms; they are not general-purpose civic tools.
- Several skills are disclaimer-flagged: they provide general information, not legal, tax, or medical advice.
- Only 20 of 31 listings carry skills.sh security verdicts; the other 11 are unverified.
- The repository is on the `master` branch, not `main`.

## Related

- [Valyu Search Skills - Web Search and Research APIs](/hermes/skills/catalog/valyuai-skills-setup)
- [Google Tag Manager Automation - Setup Guide](/hermes/skills/catalog/aimonk2025-google-tag-manager-automation-setup)
- [Automattic Agent Skills - WordPress Development Setup](/hermes/skills/catalog/automattic-agent-skills-setup)
- [Convex Skills - Backend and Agent Skills Setup](/hermes/skills/catalog/convex-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install a single skill (for example israeli-bituach-leumi) instead of the whole repo when you only need one service.
- Read each skill's references/domain-checklist.md before relying on its output.
- Pair with the MCP servers the skills name (israel-drugs, remy-land-authority, routes-israel, israel-statistics) for direct tool access.
- Treat benefit and eligibility output as guidance, not a decision; the skills disclaim legal and medical advice.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
