---
title: "OpenAgreements Skills - U.S. Legal Content Suite Setup"
description: "open-agreements/open-agreements: 1.0K combined installs across 20 listings; source-cited U.S. legal skills for agreements, compliance and diligence."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/open-agreements-open-agreements-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "legal", "contracts", "compliance"]
---

# OpenAgreements - Setup Guide

**Source:** [open-agreements/open-agreements](https://www.skills.sh/open-agreements/open-agreements) via skills.sh - 1.0K combined installs across 20 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 73 stars, Apache-2.0 license, `main` branch, last pushed 2027-01-01, skills under `skills/agreements/`, `skills/compliance/`, `skills/client-workflows/` and `skills/legal-explainers/` (SKILL.md plus rules and references), 3,070 files.
**Category:** Legal content and agreements (practice guides, law surveys, review checklists, agreement templates, compliance audits, due diligence)
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 52 Pass, 7 Warn, 1 Fail.

OpenAgreements publishes source-cited U.S. legal content: 906 practice guides, law surveys, review checklists and standard agreement templates from Common Paper, Bonterms, NVCA and Y Combinator. The agent skills wrap this content so an agent can draft and fill agreements into signable DOCX, run ISO 27001 and SOC 2 audits, and prepare buy-side or sell-side diligence. Everything here is legal information, not legal advice, and any agreement prepared from a template is a draft a person should review.

The 20 indexed listings range from 7 to 124 installs. Agreement skills produce signable DOCX from standard forms, while explainer skills read bundled source-cited snapshots of state law. Content is multi-licensed, with Apache-2.0 for code, CC BY 4.0 for authored guides, and source-specific licenses for templates, so check each template before redistribution.

## Installation

The repository README documents the OpenAgreements CLI and MCP server but carries no `npx skills add` command. The skills.sh listing command installs the suite:

```bash
npx skills add open-agreements/open-agreements
```

Individual skills live under `skills/agreements/`, `skills/compliance/`, `skills/client-workflows/` and `skills/legal-explainers/`, so you can also copy a single folder into the agent's skills directory.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| services-agreement | 124 | Draft and fill services agreement templates (consulting contract, contractor agreement, SOW) into signable DOCX. |
| open-agreements | 98 | Navigate the full library: source-cited practice guides, review checklists, law surveys and fill-ready templates. |
| venture-financing | 77 | Draft and fill NVCA model documents (stock purchase agreement, certificate of incorporation, voting agreement) for venture financing. |
| data-privacy-agreement | 77 | Draft and fill data privacy templates (DPA, GDPR, HIPAA BAA, AI addendum) into signable DOCX. |
| cloud-service-agreement | 64 | Draft and fill SaaS agreement templates (cloud contract, MSA, order form, software license) with SLA and AI variants. |
| nda | 61 | Draft and fill NDA templates (mutual NDA, one-way NDA, confidentiality agreement) from Common Paper and Bonterms forms. |
| employment-contract | 61 | Draft and fill employment templates (offer letter, employment agreement, IP assignment, confidentiality acknowledgement). |
| safe | 59 | Draft and fill Y Combinator SAFE templates (valuation cap, discount, MFN, pro rata side letter) for startup fundraising. |
| edit-docx-agreement | 59 | Make surgical, formatting-preserving edits to a generated or existing DOCX with tracked-changes output. |
| iso-27001-evidence-collection | 56 | Collect, organize and validate audit evidence for ISO 27001 and SOC 2, producing timestamped auditor-ready packages. |
| delaware-franchise-tax | 56 | File the Delaware annual franchise tax and report: tax calculation, eCorp portal filing and payment. |
| iso-27001-internal-audit | 52 | Run an ISO 27001 internal audit: controls by domain, gap identification, evidence and corrective-action findings. |
| soc2-readiness | 34 | Assess SOC 2 Type II readiness: map Trust Services Criteria to controls, find gaps and build a remediation plan. |
| client-email | 34 | Draft client-facing emails for legal work: cover notes, redline summaries, deal status updates and follow-ups. |
| non-compete-contract-explainer | 21 | Explain U.S. state-by-state (and select international) non-compete and restrictive-covenant law from source-cited snapshots. |
| data-privacy-law-explainer | 20 | Explain U.S. state-by-state consumer data-privacy law (CCPA/CPRA and other comprehensive state acts). |

The remaining 4 indexed listings range from 7 to 16 installs.

## Why This Matters for Hermes Agents

For a Hermes agent doing legal or compliance work, the risk is not a bad sentence but a wrong clause or a missed filing deadline. These skills attach the agent to primary-source-backed content instead of model memory: agreements come from Common Paper, Bonterms, NVCA and Y Combinator standard forms, and the explainer skills read bundled source-cited snapshots of state law. The compliance skills turn audits into evidence-first workflows (collect, then assess, then report), which is the shape an auditor can actually accept. The project is explicit that it provides legal information, not advice, and that a person should review any drafted agreement, which is the right posture for an agent to inherit.

## Usage

| You say | What happens |
|---|---|
| "Draft a mutual NDA for this deal" | Loads nda and fills a Common Paper or Bonterms NDA template into a signable DOCX. |
| "Explain non-compete rules in California" | Loads non-compete-contract-explainer and reads the source-cited snapshot for the state. |
| "Prepare SOC 2 readiness for us" | Loads soc2-readiness, maps Trust Services Criteria to controls and lists gaps and remediation. |
| "Collect evidence for our ISO 27001 audit" | Loads iso-27001-evidence-collection and produces a timestamped auditor-ready package. |
| "Edit clause 4 of this agreement" | Loads edit-docx-agreement and makes a tracked, formatting-preserving change to the DOCX. |
| "File our Delaware franchise tax" | Loads delaware-franchise-tax and walks the tax calculation and eCorp filing. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/open-agreements/open-agreements/main/skills/agreements/nda/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/open-agreements/open-agreements/main/skills/agreements/services-agreement/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| services-agreement | Pass | Pass | Warn |
| open-agreements | Pass | Pass | Warn |
| venture-financing | Pass | Pass | Warn |
| data-privacy-agreement | Pass | Pass | Pass |
| cloud-service-agreement | Pass | Pass | Pass |
| nda | Pass | Pass | Pass |
| employment-contract | Pass | Pass | Pass |
| safe | Pass | Pass | Pass |
| edit-docx-agreement | Pass | Pass | Pass |
| iso-27001-evidence-collection | Pass | Pass | Warn |
| delaware-franchise-tax | Pass | Pass | Pass |
| iso-27001-internal-audit | Pass | Pass | Fail |
| soc2-readiness | Warn | Pass | Pass |
| client-email | Pass | Pass | Pass |
| non-compete-contract-explainer | Pass | Pass | Pass |
| data-privacy-law-explainer | Pass | Pass | Pass |
| recipe-quality-audit | Pass | Pass | Pass |
| transactional-legal-due-diligence | Pass | Pass | Warn |
| sell-side-transaction-readiness | Pass | Pass | Warn |
| legal-due-diligence-report | Pass | Pass | Pass |

The sample covers all 20 indexed listings, with 52 Pass, 7 Warn and 1 Fail across the three scanners. The single Fail lands in iso-27001-internal-audit (Snyk); soc2-readiness carries the lone Gen Agent Trust Hub Warn, and the remaining Warn cells sit in the Snyk column of the agreement and diligence skills.

## Limitations

- Snapshot data, verified 2027-01-01: 996 combined installs across 20 indexed listings; 73 GitHub stars; Apache-2.0; last pushed 2027-01-01. Counts drift over time.
- Content is legal information, not legal advice; any agreement prepared from a template is a draft a person should review.
- Licensing is layered: code is Apache-2.0, authored guides are CC BY 4.0, and templates keep their source-specific licenses, so check each template before redistribution.
- The fill tooling (CLI and MCP server) is documented to move out of this repository eventually; the hosted MCP migration guide describes current request formats.

## Related

- [Blueclause Skills - Contract Lifecycle Management Setup](/hermes/skills/catalog/blueclause-skills-setup)
- [Contract Review Skill - Legal Analysis Setup](/hermes/skills/catalog/evolsb-claude-legal-skill-setup)
- [Skala Legal Skills - Startup Legal Skill Suite Setup](/hermes/skills/catalog/skala-io-skala-legal-skills-setup)
- [Claude for Legal Skills - Anthropic Legal Workflow Suite](/hermes/skills/catalog/claude-for-legal-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pair the explainer skills with the drafting skills: read the state law first, then fill the template.
- Route a generated DOCX through edit-docx-agreement for bespoke changes instead of regenerating it.
- Check a template's metadata.yaml license before redistributing or modifying it.
- Treat every drafted agreement as a draft for human review, matching the project's own disclaimer.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
