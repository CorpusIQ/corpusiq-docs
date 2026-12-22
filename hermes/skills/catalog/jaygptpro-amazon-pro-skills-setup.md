---
title: "Amazon Pro Skills - Amazon Seller Skill Suite Setup"
description: "jaygptpro/amazon-pro-skills: 8.1K combined installs across 74 listings; production-grade Amazon seller skills for research, listing, ads and profit."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/jaygptpro-amazon-pro-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "amazon seller", "ecommerce", "ppc advertising", "listing optimization"]
---

# Amazon Pro Skills - Setup Guide

**Source:** [jaygptpro/amazon-pro-skills](https://www.skills.sh/jaygptpro/amazon-pro-skills) via skills.sh - 8.1K combined installs across 74 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 15 stars, no LICENSE file (the README states MIT), `main` branch, last pushed 2026-10-25, 67 skills at the repo root in `amz-*/SKILL.md` directories plus CLAUDE.md, README.md and a `docs/` folder (74 files).
**Category:** E-commerce / Amazon seller operations
**Quality Tier:** 🟠 Orange. 20 of 74 sampled skills, 3 scanners each: 43 Pass, 2 Warn, 15 Fail.

Amazon Pro Skills is a collection of production-grade Claude Code skills for serious Amazon sellers, built by Jay Margaliot. The README describes 67 skills; skills.sh indexes 74 listings, of which seven low-install listings have no counterpart directory in the current tree. Every skill is a self-contained framework: a named model, a step-by-step process with decision logic, an output template, a worked example, a self-check and a list of mistakes to avoid. There is no MCP, no API keys and no external tools; you bring your own data and the skill does the thinking.

The suite spans the seller workflow: product research and selection, listing and content, AI search and modern SEO, advertising across Sponsored Products, Brands and Display, pricing and profit, financial recovery and reconciliation, promotion and growth, reviews and analytics, operations and account health, and supplier negotiation. Most skills run with zero tools by pasting a screenshot or a report row.

## Installation

```bash
npx skills add JayGPTPro/amazon-pro-skills -g
```

The skills install globally and become available in every Claude Code session. Verify the install on macOS or Linux with:

```bash
ls ~/.agents/skills/ | grep amz-
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| amz-supplier-negotiation-script | 130 | Structured Alibaba or domestic supplier negotiation scripts across 7 levers: price, MOQ, terms, lead time, packaging, QC and tariff sharing. |
| amz-chargeback-defense | 126 | Defend chargebacks and A-to-z claims within the 3-day window: claim type, evidence packet and response narrative. |
| amz-ai-image-policy-compliance | 125 | Audit AI-generated or enhanced listing images against the 2026 Amazon disclosure policy in a 5-gate flow. |
| amz-listing-images | 124 | Plan a converting image set: shot list, infographics, lifestyle scenes and gallery order. |
| amz-supplier-sample-evaluation | 123 | Run a 25-point QC test on a supplier sample before mass production. |
| amz-review-analyzer | 123 | Mine reviews for complaints, feature requests and customer language to fix listings and products. |
| amz-product-research | 123 | Validate a product opportunity end to end and return a go/no-go on demand, competition and profit. |
| amz-listing-optimization | 123 | Optimize titles, bullets and description against the A9 and COSMO ranking pillars. |
| amz-keyword-research | 123 | Build a keyword set sorted by funnel stage and assign placements (title, bullets, backend, PPC). |
| amz-account-health-triage | 123 | Triage an Account Health Rating snapshot and output a prioritized remediation order. |
| amz-tacos-diagnostic | 122 | Diagnose the ACoS trap by reading ACoS, TACoS, organic rank and conversion together. |
| amz-ppc-campaign | 122 | Build or audit Sponsored Products campaigns, with an advanced dayparting appendix. |
| amz-listing-indexation-audit | 122 | Audit whether an ASIN is indexed for its top 30 keywords and diagnose the gap per keyword. |
| amz-inventory-management | 122 | Plan FBA inventory end to end: reorder timing, safety stock, a 12-week PO schedule and IPI levers. |
| amz-sponsored-brands-video | 121 | Plan a Sponsored Brands Video: 30-second script, hook, on-screen text, end-card CTA and variants. |
| amz-sourcing-diversification | 121 | Plan supplier diversification into Vietnam, India, Mexico or domestic light-assembly. |
| amz-search-term-report-miner | 121 | Parse 50K+ row search term reports into negatives, exact-match harvest and hero terms. |
| amz-reimbursement-audit | 121 | Build FBA reimbursement claims under the 2025 manufacturing-cost policy within 60 days. |
| amz-profit-analyzer | 121 | Analyze true per-ASIN and portfolio profitability, including ads, returns and hidden fees. |
| amz-fba-calculator | 121 | Calculate the full FBA fee stack and net profit, and compare FBA versus FBM. |
| amz-customer-question-mining | 121 | Mine the Customer Questions tab for unanswered buyer intent and feed themes into bullets and A+ content. |
| amz-competitor-analysis | 121 | Compare listings, pricing, images, reviews and ad presence against direct competitors. |
| amz-advertising-strategy | 121 | Set a portfolio-level ad strategy across Sponsored Products, Brands and Display with TACoS targets. |
| amz-a-plus-content | 121 | Plan and write A+ Content including Premium A+ modules such as video and comparison charts. |

The remaining 50 indexed listings range from 5 to 120 installs.

## Why This Matters for Hermes Agents

Amazon selling is a workflow problem as much as a strategy problem: every decision from listing copy to PPC bids to reimbursement claims has a repeatable shape, and sellers pay consultants to run those shapes by hand. Amazon Pro Skills turns the whole playbook into skills an agent can execute on demand, each one a real framework with decision logic, an output template and a self-check rather than a thin prompt wrapper.

The zero-tool design is the key property for agent builders. A skill asks for a pasted report or screenshot and returns a structured deliverable, so there is no MCP server, API key or external dependency to maintain. That makes the suite portable across any SKILL.md-capable harness, not just Claude Code.

For a Hermes agent doing e-commerce work, the suite covers both the analytical side (product research, FBA fee math, profit analysis) and the narrative side (suspension appeals, chargeback responses, negotiation scripts). The skills are individually installable, so an agent can pull just the PPC or listing-optimization skill it needs for a single job.

## Usage

| You say | What happens |
|---|---|
| "Audit my listing and rewrite the bullets, here is the current copy" | amz-listing-optimization rewrites title, bullets and description against the A9 and COSMO pillars. |
| "Build me a PPC campaign structure for a new product at 29.99 with a 12 dollar margin" | amz-ppc-campaign builds a campaign structure with keyword groups, match types and starting bids. |
| "Here is my search term report, find the negative keywords" | amz-search-term-report-miner splits the STR into negatives, exact-match harvest and hero terms. |
| "Is this product profitable after all the fees?" | amz-fba-calculator walks the full FBA fee stack and returns net profit, margin and break-even ACoS. |
| "My Account Health Rating dropped, what do I fix first?" | amz-account-health-triage prioritizes violations by point weight and outputs a remediation order. |
| "Mine these reviews for what customers keep asking" | amz-review-analyzer extracts complaints and feature requests, then turns them into listing fixes. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/JayGPTPro/amazon-pro-skills/main/amz-ppc-campaign/SKILL.md | head -12
```

After installing, confirm the skills landed in the agent skills directory (`ls ~/.agents/skills/ | grep amz-`).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| amz-supplier-negotiation-script | Pass | Pass | Fail |
| amz-chargeback-defense | Pass | Pass | Pass |
| amz-ai-image-policy-compliance | Pass | Pass | Pass |
| amz-listing-images | Pass | Pass | Fail |
| amz-supplier-sample-evaluation | Pass | Pass | Fail |
| amz-review-analyzer | Pass | Pass | Fail |
| amz-product-research | Pass | Pass | Warn |
| amz-listing-optimization | Pass | Pass | Fail |
| amz-keyword-research | Pass | Pass | Fail |
| amz-account-health-triage | Pass | Pass | Pass |
| amz-tacos-diagnostic | Pass | Pass | Fail |
| amz-ppc-campaign | Pass | Pass | Fail |
| amz-listing-indexation-audit | Pass | Pass | Warn |
| amz-inventory-management | Pass | Pass | Fail |
| amz-sponsored-brands-video | Pass | Pass | Fail |
| amz-sourcing-diversification | Pass | Pass | Fail |
| amz-search-term-report-miner | Pass | Pass | Fail |
| amz-reimbursement-audit | Pass | Pass | Fail |
| amz-profit-analyzer | Pass | Pass | Fail |
| amz-fba-calculator | Pass | Pass | Fail |

The sample covers 20 of 74 indexed listings. All 20 pass the Gen Agent Trust Hub and Socket; the risk is concentrated in Snyk, where 15 skills carry a Fail and two a Warn. The skills run with zero tools and no API keys, but the Snyk flags point at the repository tooling, so re-check the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-21: 8,074 combined installs across 74 indexed listings; 15 GitHub stars; no LICENSE file; last pushed 2026-10-25. Counts drift over time.
- The install index outruns the tree: 74 listings are indexed, but the current tree holds 67 skill directories. The seven low-install listings (amz-buyer-abuse-defense through amz-returns-root-cause-loop) have no counterpart directory.
- The README states MIT but the repository ships no LICENSE file, so treat the license as ambiguous until a LICENSE file lands.
- The skills are authored for Claude Code; Hermes and other SKILL.md-capable agents can read the skill layer, but the framing and examples assume a Claude Code session.
- Skills run with zero tools, so they need you to paste reports, screenshots and spreadsheets; they do not call Seller Central APIs themselves.

## Related

- [Open Accountant Skills - Bookkeeping and Tax Setup](/hermes/skills/catalog/openaccountant-skills-setup)
- [Claude Code Game Studios - Game Dev Agent Suite Setup](/hermes/skills/catalog/donchitos-game-studios-setup)
- [Google Ads Skills - Paid Search Playbooks for Agents](/hermes/skills/catalog/google-ads-skills-setup)
- [ImageGen Skills - Design Images for Coding Agents](/hermes/skills/catalog/imagegen-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the skills you use; the full 74-listing roster covers far more than a single job, and each skill is self-contained.
- Pair the research skills before you write: run amz-product-research first, then amz-keyword-research and amz-listing-optimization in that order.
- Paste raw data, not summaries; the skills are built to read report rows and screenshots directly.
- Re-run amz-tacos-diagnostic whenever organic rank drops after bid changes; it catches the ACoS trap early.
- Keep a LICENSE check on the repo before shipping the suite internally; the MIT claim is not yet backed by a file.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
