---
title: "Reggie VP - Commercial Real Estate Lease Skills Setup"
description: "reggiechan74/vp-real-estate: 0.9K combined installs across 59 listings; lease, expropriation and infrastructure skills for real estate agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/reggiechan74-vp-real-estate-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "real estate", "leasing", "expropriation"]
---

# Reggie VP - Setup Guide

**Source:** [reggiechan74/vp-real-estate](https://www.skills.sh/reggiechan74/vp-real-estate) via skills.sh - 0.9K combined installs across 59 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 31 stars, Apache-2.0 license, `main` branch, last pushed 2026-05-15, skills under `plugins/<plugin>/skills/<name>/SKILL.md` across six plugins, 964 files.
**Category:** Commercial real estate / leasing, expropriation and infrastructure analysis
**Quality Tier:** 🟡 Yellow. 20 of 59 sampled skills, 3 scanners each: 56 Pass, 4 Warn, 0 Fail.

Reggie Chan and His Team (reggiechan74/vp-real-estate) packages a 20-year commercial real estate practice as a Claude Code plugin marketplace. Three persona agents, Reggie (the forensic VP), Adam (his analyst) and Dennis (his former boss), route requests to 59 skills across six plugins covering commercial leasing, residential tenancy, expropriation law, appraisal, and infrastructure corridor operations.

The skills are backed by quantitative calculators, including Net Effective Rent, Black-Scholes option valuation, IFRS 16 schedules and a rollover risk model, plus 23 slash commands that automate lease abstraction, credit analysis and reporting. The intent is explicitly to counteract the agreeable default of an AI assistant: the personas are designed to challenge assumptions and force numbers onto every claim.

## Installation

This repository is a Claude Code plugin marketplace. To install:

```text
/plugin marketplace add reggiechan/vp-real-estate
/plugin install leasing-commercial@vp-real-estate
/plugin install common-utilities@vp-real-estate
```

Optional plugins for specialized domains are `tenancies-residential`, `expropriation-law`, `appraisal-valuation` and `infrastructure-corridor-ops`. The repository README carries no `npx skills add` command; install from the skills.sh listing with:

```bash
npx skills add reggiechan74/vp-real-estate
```

Slash commands require Claude Code; a manual clone with Python dependencies limits you to the standalone calculators.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| commercial-lease-expert | 56 | Review commercial lease terms, structure net and triple-net deals, and prepare approval memos. |
| non-disturbance-expert | 37 | Draft or review an SNDA and negotiate tenant protection against lender foreclosure. |
| environmental-due-diligence-expert | 27 | Review Phase I/II ESA reports, estimate remediation, and allocate environmental liability. |
| negotiation-expert | 26 | Craft responses to tenant objections and structure counter-offers for commercial leases. |
| lease-abstraction-specialist | 24 | Abstract a lease into the 25-section template with dates, provisions and rent schedules. |
| title-expert | 21 | Review title searches and quantify encumbrance discounts during acquisition diligence. |
| tenant-credit-analyst | 19 | Assess tenant creditworthiness from financials and recommend security structures. |
| lease-arbitration-expert | 19 | Draft renewal rent arbitration clauses and structure arbitrator selection. |
| land-assembly-expert | 19 | Plan multi-parcel land assembly, scoring acquisition priorities and holdout risk. |
| right-of-way-expert | 18 | Coordinate utility corridors and apply easement valuation methods with location overviews. |
| negotiation-expert-infrastructure | 18 | Negotiate acquisitions for easements, corridors and expropriation settlements. |
| effective-rent-analyzer | 18 | Compute Net Effective Rent, NPV and breakeven across competing lease offers. |
| telecom-licensing-expert | 17 | Negotiate carrier access, riser rights and co-location in commercial buildings. |
| lease-comparison-expert | 17 | Compare amendments to originals and benchmark drafts against a precedent form. |
| briefing-note-expert | 17 | Draft a one-page executive briefing note for an acquisition decision. |
| real-options-valuation-expert | 16 | Value renewal, expansion and termination options with Black-Scholes or binomial models. |
| temporary-license-expert | 16 | Draft short-term occupancy licenses and test whether an arrangement is a license or a lease. |
| settlement-analysis-expert | 16 | Decide settle-versus-hearing on an expropriation file with BATNA and ZOPA scoring. |
| public-consultation-process-design | 16 | Design consultation programs and produce What We Heard reports for infrastructure projects. |
| portfolio-strategy-advisor | 16 | Analyze rollover schedules, expiry cliffs and lease-maturity stagger strategy. |
| objection-handling-expert | 16 | Separate legitimate concerns from tactical objections and craft evidence-based responses. |
| transmission-line-technical-specifications | 16 | Define easement widths, clearances and sag, and document land use restrictions by voltage. |
| default-and-remedies-advisor | 16 | Analyze a tenant default, calculate cure periods and sequence landlord remedies. |
| board-memo-expert | 16 | Prepare board approval memoranda and authorization or ratification resolutions. |
| residential-displacement-mitigation-protocols | 16 | Score household vulnerability and design mitigation packages for displaced residents. |
| cropland-out-of-production-agreements | 16 | Quantify cropland productivity impacts and structure annual compensation for farmers. |

The remaining 33 indexed listings range from 1 to 15 installs.

## Why This Matters for Hermes Agents

The most transferable idea in this repository is not the real estate domain, it is the persona layer. The three agents exist to override an AI assistant's diplomatic drift by giving each request a distinct professional archetype that will challenge assumptions and force quantification. A Hermes builder can copy that pattern for any domain where being agreeable is expensive.

The skill organization is also a clean example of domain decomposition. Six plugins split commercial leasing from expropriation law from infrastructure operations, and each skill is a focused checklist plus recommended language, so the agent loads only the slice relevant to the request instead of a monolithic playbook.

Finally, the skills are wired to real calculators. Recommendations such as a renewal stance or a settle-versus-hearing call come with NPV, option value or risk-adjusted numbers, which is the difference between an agent that writes a plausible memo and one whose memo an asset manager can audit.

## Usage

| You say | What happens |
|---|---|
| "Reggie, what do you think of this renewal offer?" | Loads commercial-lease-expert and effective-rent-analyzer and returns a deal economics read. |
| "Adam, credit-check this tenant" | Loads tenant-credit-analyst and produces ratios, a score and a security recommendation. |
| "Abstract this lease into the template" | Loads lease-abstraction-specialist and extracts dates, provisions and rent schedules. |
| "Value this termination option" | Loads real-options-valuation-expert and prices the option with Black-Scholes. |
| "Plan acquisition for 75 parcels" | Loads land-assembly-expert and scores priorities, phasing and holdout risk. |
| "Prepare a board memo for this acquisition" | Loads board-memo-expert and produces a decision memo with NPV and resolution language. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/reggiechan74/vp-real-estate/main/plugins/leasing-commercial/skills/commercial-lease-expert/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/reggiechan74/vp-real-estate/main/plugins/common-utilities/skills/board-memo-expert/SKILL.md | head -12
```

After installing, read a skill's frontmatter `description` to confirm the trigger wording. Slash commands such as `/leasing-commercial:effective-rent` and `/leasing-commercial:abstract-lease` appear in the repo's `commands/` directories and write timestamped reports to `Reports/`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| commercial-lease-expert | Pass | Pass | Pass |
| non-disturbance-expert | Pass | Pass | Pass |
| environmental-due-diligence-expert | Pass | Pass | Pass |
| negotiation-expert | Pass | Pass | Pass |
| lease-abstraction-specialist | Pass | Pass | Pass |
| title-expert | Pass | Pass | Pass |
| tenant-credit-analyst | Pass | Pass | Pass |
| lease-arbitration-expert | Pass | Pass | Warn |
| land-assembly-expert | Pass | Pass | Pass |
| right-of-way-expert | Pass | Pass | Warn |
| negotiation-expert-infrastructure | Pass | Pass | Pass |
| effective-rent-analyzer | Pass | Pass | Warn |
| telecom-licensing-expert | Pass | Pass | Pass |
| lease-comparison-expert | Pass | Pass | Pass |
| briefing-note-expert | Pass | Pass | Pass |
| real-options-valuation-expert | Pass | Pass | Warn |
| temporary-license-expert | Pass | Pass | Pass |
| settlement-analysis-expert | Pass | Pass | Pass |
| public-consultation-process-design | Pass | Pass | Pass |
| portfolio-strategy-advisor | Pass | Pass | Pass |

The sample covers 20 of 59 indexed listings, with 56 Pass, 4 Warn and 0 Fail. Every sampled skill passes Gen Agent Trust Hub and Socket; the four flags are Snyk Warns (lease-arbitration-expert, right-of-way-expert, effective-rent-analyzer, real-options-valuation-expert). The skills are prompt layers over Python calculators, but re-check the pages before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 914 combined installs across 59 indexed listings; 31 GitHub stars; Apache-2.0; last pushed 2026-05-15. Counts drift over time.
- The toolkit is not legal, accounting, tax or investment advice; outputs must be verified by qualified professionals.
- The persona agents are deliberately exaggerated archetypes, and their bluntness is a feature, not a substitute for professional judgment.
- Thirty-three of the 59 indexed listings sit below the 16-install cutoff and are summarized in the tail line.
- Slash commands and persona routing require Claude Code; a manual clone limits you to the standalone calculators.

## Related

- [Stock Checker - Ticker Analysis for Agents Setup](/hermes/skills/catalog/gracefullight-stock-checker-setup)
- [Claude for Financial Services CN - A-Share Analyst Suite](/hermes/skills/catalog/claude-for-financial-services-cn-setup)
- [MayStudios Claude Skills - UE5, llama.cpp and OpenCode](/hermes/skills/catalog/maystudios-unreal-skills-setup)
- [OneWave Claude Skills - Business and Agent Skills Setup](/hermes/skills/catalog/onewave-claude-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Address the right persona: Reggie for complex or distressed files, Adam for routine work, Dennis for strategic reality checks.
- Install the common-utilities foundation plugin alongside any domain plugin; the personas and shared utilities live there.
- Route quantitative questions through the slash commands, which wire extraction, calculator and report formatting into one step.
- Keep outputs in the timestamped `Reports/` directory so hand-offs to lenders and auditors stay auditable.
- Treat every output as decision support and re-check the numbers before committing to a deal.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
