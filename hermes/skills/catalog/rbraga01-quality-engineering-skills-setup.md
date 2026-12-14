---
title: "Quality Engineering Skills - ISO and FMEA Setup"
description: "Setup guide for rbraga01/quality-engineering-skills: 2.2K combined installs across 31 indexed listings; ISO 9001, FMEA, SPC and 8D problem solving."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rbraga01-quality-engineering-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-13"
tags: ["hermes skill", "agent skill", "skill setup", "quality engineering", "iso 9001", "fmea"]
---

# Quality Engineering Skills - Setup Guide

**Source:** [rbraga01/quality-engineering-skills](https://www.skills.sh/rbraga01/quality-engineering-skills) via skills.sh - 2.2K combined installs across 31 indexed listings; first seen December 2026 (Dec 13, 2026 evening sweep)

**GitHub:** 69 stars, MIT, `master` branch, last pushed 2026-12-11. Twenty-three skills and eight agents live under `skills/<domain>/<name>/SKILL.md` plus `skills/agents/<name>/SKILL.md`.

**Category:** Quality engineering (ISO 9001, FMEA, SPC, 8D)

**Quality Tier:** 🟡 Yellow. 20 of 31 sampled skills, 3 scanners each: 58 Pass, 2 Warn, 0 Fail.

rbraga01/quality-engineering-skills packages decades of practitioner quality-engineering expertise into 23 skills and 8 agents covering ISO 9001 and IATF 16949 auditing, AIAG-VDA FMEA, PPAP, APQP, SPC, MSA and structured problem solving such as 8D, 5-Why and PDCA. Every skill maps to the standard clause it implements, and the agents validate methodology rather than format.

The suite targets the gap where AI agents know the words but not the practice: distinguishing 8D from PDCA, applying the AIAG-VDA Action Priority table, and writing non-conformance text an auditor would accept. It works with Claude Code, Codex CLI, Cursor and Gemini CLI.

## Installation

Install the suite in one command with the Skills CLI:

```bash
npx skills add RBraga01/Quality-Engineering-Skills
```

Or clone the repository:

```bash
git clone https://github.com/RBraga01/Quality-Engineering-Skills.git
```

Or download a ZIP archive from https://github.com/RBraga01/Quality-Engineering-Skills/archive/refs/heads/master.zip.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| iso-9001-internal-audit | 98 | Conduct clause-by-clause ISO 9001 internal audits and write findings. |
| spc-control-charts | 80 | Select control charts and interpret out-of-control signals, Cp/Cpk/Pp/Ppk. |
| dfmea-design | 80 | Build design risk analysis and DFMEA worksheets per AIAG-VDA 2019. |
| pfmea-process | 77 | Build PFMEA worksheets and process risk analysis per the AIAG-VDA 7-step approach. |
| 5why-root-cause | 77 | Build a validated 5-Why chain from symptom to systemic root cause. |
| fishbone-analysis | 76 | Brainstorm causes with an Ishikawa 6M fishbone diagram. |
| 8d-problem-solving | 74 | Run an 8D investigation from D0 to D8 with gate validation. |
| 8d-report-writing | 73 | Format and submit an 8D report for OEM customers. |
| pdca-improvement | 72 | Run Plan-Do-Check-Act improvement cycles for proactive initiatives. |
| ncr-writing | 72 | Write non-conformance reports with objective evidence and severity grading. |
| control-plan | 71 | Build, review or audit Control Plans linked to PFMEA failure modes. |
| dvp-test-plan | 70 | Build a Design Verification Plan linking DFMEA failure modes to tests. |
| vda-6-3-audit | 69 | Run a VDA 6.3 process audit of elements P1-P7. |
| apqp | 69 | Plan and track a product launch through all 5 APQP phases. |
| msa-gauge-rr | 68 | Plan, execute and interpret MSA and Gauge R&R studies. |
| is-is-not-scoping | 68 | Scope a problem with Is/Is-Not contrast for 8D D2. |
| fmea-reviewer | 68 | Gap-audit an existing PFMEA or DFMEA against AIAG-VDA 2019. |
| car-corrective-action | 68 | Write corrective action reports and CAPA responses to findings. |
| action-priority-ap | 68 | Assign AP table ratings in PFMEA/DFMEA as the RPN replacement. |

The remaining 12 indexed listings range from 62 to 67 installs.

## Why This Matters for Hermes Agents

These skills give a Hermes agent the methodology behind the acronyms, not just the acronyms. An agent that can distinguish 8D (reactive defect response) from PDCA (proactive improvement), and that knows when a 5-Why chain needs evidence validation, will produce output an auditor or OEM accepts rather than generic text.

Each skill maps to the standard clause it implements, so the agent cites ISO 9001 clause 10.2 or IATF 16949 clause 8.3 correctly. For automotive suppliers the 8D and PPAP skills encode the customer-specific formats for Ford, BMW, VW and Stellantis, and the FMEA skills apply the AIAG-VDA Action Priority table that replaced the legacy RPN. The agents (8d-coach, fmea-reviewer, ppap-checker and others) wrap the same knowledge as interactive workflows with validation gates.

## Usage

| You say | What happens |
|---|---|
| "Audit us against ISO 9001 clause by clause" | iso-9001-internal-audit asks the clause questions and classifies findings as Major, Minor or OFI. |
| "Build a DFMEA for this new design" | dfmea-design structures design intent, interface failures and a boundary diagram per AIAG-VDA 2019. |
| "Set up SPC for this characteristic" | spc-control-charts selects the right chart and interprets out-of-control signals. |
| "Open an 8D for this customer complaint" | 8d-problem-solving walks D0 through D8 with gate validation. |
| "Run a VDA 6.3 process audit" | vda-6-3-audit evaluates P1-P7 and calculates the degree of fulfillment. |
| "Write the NCR for this defect" | ncr-writing grades severity and writes objective-evidence disposition text. |
| "Review our PFMEA before PPAP" | fmea-reviewer returns a gap report against the AIAG-VDA 2019 handbook. |

## Verification

Confirm the skills landed in your agent's skills directory, then probe one shipped SKILL.md on the `master` branch before reviewing (returns 200):

```bash
ls skills/
curl -fsSL -o /dev/null -w "%{http_code}\n" https://raw.githubusercontent.com/rbraga01/quality-engineering-skills/master/skills/agents/8d-coach/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified December 13, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| iso-9001-internal-audit | Pass | Pass | Pass |
| spc-control-charts | Pass | Pass | Warn |
| dfmea-design | Pass | Pass | Pass |
| pfmea-process | Pass | Pass | Pass |
| 5why-root-cause | Pass | Pass | Pass |
| fishbone-analysis | Pass | Pass | Pass |
| 8d-problem-solving | Pass | Pass | Pass |
| 8d-report-writing | Pass | Pass | Pass |
| pdca-improvement | Pass | Pass | Pass |
| ncr-writing | Pass | Pass | Pass |
| control-plan | Pass | Pass | Pass |
| dvp-test-plan | Pass | Pass | Pass |
| vda-6-3-audit | Pass | Pass | Pass |
| apqp | Pass | Pass | Pass |
| msa-gauge-rr | Pass | Pass | Warn |
| is-is-not-scoping | Pass | Pass | Pass |
| fmea-reviewer | Pass | Pass | Pass |
| car-corrective-action | Pass | Pass | Pass |
| action-priority-ap | Pass | Pass | Pass |
| ppap | Pass | Pass | Pass |

The sample covers 20 of the 31 indexed listings.

## Limitations

- Snapshot data, verified Dec 13, 2026: 2,171 combined installs across 31 indexed listings; 69 GitHub stars; MIT; last pushed 2026-12-11. Counts drift over time.
- The security sample covers 20 of the 31 indexed listings; two skills carry a Snyk Warn (spc-control-charts and msa-gauge-rr).
- The repo uses the `master` branch (not `main`); keep that in any raw-file URL.
- These skills describe methodology and cite the standard clauses; they do not reproduce the standards themselves, and using them does not make anything compliant or substitute for accredited audit or certification.
- Standards cited (ISO, IATF, AIAG, VDA and OEM names) are trademarks of their owners; the project is not affiliated with or endorsed by them.

## Related

- [Awesome QA Skills - Bilingual QA Testing Suite Setup](/hermes/skills/catalog/awesome-qa-skills-setup)
- [BMad Test Architecture - Enterprise QA Skills Setup](/hermes/skills/catalog/bmad-test-architecture-enterprise-setup)
- [Checklist Design Skills - UI Review Checklists Setup](/hermes/skills/catalog/checklist-design-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Map the skill to the standard clause before use; each SKILL.md carries metadata linking it to ISO 9001 or IATF 16949, so the agent cites the right requirement.
- Use 8D for reactive defect response and PDCA for proactive improvement; mixing them produces the wrong deliverable.
- The agents (8d-coach, ppap-checker, control-plan-builder) are interactive workflows with validation gates; prefer them for guided audits and completeness checks.
- Keep a licensed copy of the authoritative standard handy; the skills tell the agent to consult it rather than guess where a value is only defined by the source document.
- Start with 8d-problem-solving and pfmea-process, which carry the most installs and cover the highest-value workflows.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
