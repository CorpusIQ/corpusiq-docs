---
title: "Headcount - Agent Company Skills Suite Setup"
description: "cbrock84/headcount: 2.8K combined installs across 96 listings; an agent company of independently installable business, product and finance skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cbrock84-headcount-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "business operations", "multi-agent", "governance"]
---

# Headcount - Setup Guide

**Source:** [cbrock84/headcount](https://www.skills.sh/cbrock84/headcount) via skills.sh - 2.8K combined installs across 96 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 2,644 stars, MIT license, `main` branch, last pushed 2026-12-20, skills at `plugins/<department>/skills/<name>/SKILL.md` plus a generated `claude-directory/headcount/skills/<name>/` mirror (1,378 files).
**Category:** Business operations / agent organization
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 56 Pass, 3 Warn, 1 Fail.

Headcount is an agent organization structured as a company: a chief executive over 16 departments and 173 skills, each skill independently installable and citing the standards and regulators that settle the question. Every department is its own plugin, so a project loads only the functions it needs. It runs in Claude Code, ChatGPT, Codex, Copilot, Cursor and Gemini CLI.

The department split mirrors a real org chart: executive, technology, security, IT operations, product, marketing, demand generation, revenue, finance, operations, PMO, customer experience, data and analytics, corporate strategy, people, and legal and risk. Security and legal-risk are reviewer-class departments whose blocking findings are not overrulable by the function under review. Each skill carries a references/sources.md listing the authorities that settle its question.

## Installation

Install a department as a Claude Code plugin marketplace:

```text
/plugin marketplace add cbrock84/headcount
/plugin install security@headcount
```

For GitHub Copilot CLI:

```bash
copilot plugin marketplace add cbrock84/headcount
copilot plugin install security@headcount
```

Skills are addressed as `department:skill` (for example `security:threat-modeling`, `finance:unit-economics`), so names never collide. Gemini CLI installs one skill at a time by path, and ChatGPT and Codex each ship departments as their own plugin. Drop a single department into `.agents/skills/` for project-local use.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| threat-modeling | 37 | Identify what could go wrong in a system before it is built: assets, entry points, trust boundaries and controls. |
| cost-accounting | 36 | Establish what something actually costs: fixed and variable behavior, costing methods, breakeven and price/volume/mix. |
| unit-economics | 35 | Establish whether the business makes money per customer: contribution margin, payback and lifetime value. |
| privacy-and-data-protection | 34 | Assess how personal data is collected, used and retained against GDPR and US state privacy law. |
| interface-craft | 34 | Raise interface quality: layout, hierarchy, type, spacing, density and the details that read as considered. |
| positioning-and-messaging | 33 | Establish what a product is understood to be, for whom, and instead of what, then turn that into messaging. |
| customer-research | 33 | Plan, run and synthesize interviews, surveys and win-loss analysis into findings that change decisions. |
| completion-verification | 33 | Verify work is actually complete before it is claimed to be, backed by command output. |
| saas-idea-validator | 32 | Pressure-test a software or startup idea against problem, market, competition and monetization, returning a verdict. |
| internal-controls-and-audit | 32 | Design and test controls over financial reporting: segregation of duties, approval limits and audit prep. |
| business-growth-consultant | 32 | Find the single constraint limiting growth and the highest-leverage moves against it. |
| product-discovery | 31 | Find out whether a problem is real and a solution would work, before building it. |
| pricing-and-packaging | 31 | Set price, structure packages and tiers, and design upgrade paths, paywalls and offers. |
| compensation-and-leveling | 31 | Build the leveling framework and pay structure: bands, benchmarking, pay equity and review cycles. |
| visual-content | 30 | Design visual assets that carry content: carousels, infographics, quote graphics and social imagery. |
| vendor-management | 30 | Select, contract and manage suppliers: requirements, evaluation, onboarding, performance and exit. |
| ux-product-auditor | 30 | Audit an interface for usability, conversion and product problems, tied to business outcomes and severity. |
| service-level-management | 30 | Define and manage service levels: honest targets, measurement and breach handling. |
| regulatory-compliance | 30 | Identify which regulations apply and build the program that keeps you inside them. |
| project-delivery | 30 | Plan and deliver a single project: scope, estimation, scheduling, critical path and slip recovery. |
| process-design | 30 | Design, document and fix operational processes by mapping where work actually stalls. |
| financial-reporting-and-close | 30 | Run the period-end close: calendar, reconciliations, accruals, variance analysis and reporting. |
| employee-relations | 30 | Handle grievances, complaints, investigations, conflict and separations properly. |
| data-modeling | 30 | Design the warehouse and semantic layer: dimensional modeling, grain and the metric layer. |
| customer-success-management | 30 | Run the post-sale relationship: account segmentation, health scores and renewals. |
| ceo-advisor | 30 | Pressure-test a decision, plan or idea before it is committed to, surfacing the case against it. |
| business-intelligence | 30 | Build reporting and self-serve analytics people actually use: metric trees and dashboard design. |
| ai-workflow-architect | 30 | Design AI systems, automations and agent workflows, choosing which manual work is worth automating. |

The remaining 68 indexed listings range from 27 to 29 installs.

## Why This Matters for Hermes Agents

Headcount is a worked example of how to organize many skills without drowning the context window. A skill costs only its name and description until a request matches it; the instructions, references, templates and calculators load only then. The README states the up-front cost is 70,238 characters with all 16 departments installed versus 2,631 to 7,630 for one department.

The discipline of citing authorities is the differentiator. A skill states what a competent practitioner knows, and each skill that answers a question an outside regulator settles carries a references/sources.md the agent reads while answering. 184 sources across 150 skills, each entry marked with what you may actually do with it.

The reviewer-class pattern matters too: security and legal-risk departments review other departments' work, and their blocking findings cannot be overruled by the department under review. That is a concrete answer to the "who audits the auditor" problem in multi-agent setups.

## Usage

| You say | What happens |
|---|---|
| "Why is this landing page not converting?" | The demand-generation landing-page-cro-expert skill loads and diagnoses the page. |
| "Review this design before we build it" | The security threat-modeling skill reviews the change for realistic threats. |
| "Can we afford this hire?" | finance:unit-economics works out contribution margin, payback and affordability. |
| "Our growth has stalled" | executive:business-growth-consultant finds the single constraint and the highest-leverage move. |
| "Is this idea worth pursuing?" | executive:saas-idea-validator pressure-tests the idea and returns a verdict. |
| "Is this work actually done?" | technology:completion-verification runs the checks and reads the output before accepting done. |
| "Do we handle personal data correctly?" | legal-risk:privacy-and-data-protection assesses collection, consent and retention. |

## Verification

Confirm skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/cbrock84/headcount/main/plugins/security/skills/threat-modeling/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/cbrock84/headcount/main/plugins/finance/skills/unit-economics/SKILL.md | head -12
```

After installing a department, verify the plugin registers (`/plugin install <department>@headcount`), then invoke one skill as `department:skill` to confirm it loads.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| threat-modeling | Pass | Pass | Pass |
| cost-accounting | Pass | Pass | Pass |
| unit-economics | Pass | Pass | Pass |
| privacy-and-data-protection | Pass | Pass | Pass |
| interface-craft | Pass | Pass | Pass |
| positioning-and-messaging | Pass | Pass | Warn |
| customer-research | Pass | Pass | Pass |
| completion-verification | Pass | Pass | Fail |
| saas-idea-validator | Pass | Pass | Pass |
| internal-controls-and-audit | Pass | Pass | Pass |
| business-growth-consultant | Pass | Pass | Pass |
| product-discovery | Pass | Pass | Pass |
| pricing-and-packaging | Pass | Pass | Pass |
| compensation-and-leveling | Pass | Pass | Warn |
| visual-content | Pass | Pass | Pass |
| vendor-management | Pass | Pass | Pass |
| ux-product-auditor | Pass | Pass | Warn |
| service-level-management | Pass | Pass | Pass |
| regulatory-compliance | Pass | Pass | Pass |
| project-delivery | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings. Three skills carry a Snyk Warn (positioning-and-messaging, compensation-and-leveling, ux-product-auditor) and one carries a Snyk Fail (completion-verification); the rest pass all three scanners. The remaining 76 listings have no sampled verdicts yet, so re-check the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-19: 2,785 combined installs across 96 indexed listings; 2,644 GitHub stars; MIT license; last pushed 2026-12-20. Counts drift over time.
- The install index outruns the sampled security verdicts: 20 of 96 listings carry skills.sh verdicts, and the other 76 have none yet.
- The install index and the current tree disagree on roster size: the README lists 173 skills, while skills.sh indexes 96 listings.
- The repo ships a generated `claude-directory/` mirror alongside the canonical `plugins/<department>/` tree; the plugin tree is the source of truth.
- Some skills ship small Python scripts (for example unit-economics and treasury calculators); review them before running them against financial data.

## Related

- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)
- [Claude Cybersecurity Skills - Security Operations Setup](/hermes/skills/catalog/claude-cybersecurity-skills-setup)
- [OneWave Claude Skills - Business and Agent Skills Setup](/hermes/skills/catalog/onewave-claude-skills-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the departments a project needs; the up-front context cost scales with departments loaded, not total skill count.
- Address skills as `department:skill` so names never collide across departments.
- Give the executive:company-onboarding skill one interview about your company; every other skill then answers for that company rather than a generic one.
- Treat security and legal-risk as reviewer-class: their blocking findings are meant to stop work, not add an opinion.
- Read a skill's references/sources.md before acting on answers that cite an outside authority, so you know what may be quoted versus read-and-cite.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
