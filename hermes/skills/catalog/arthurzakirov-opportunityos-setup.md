---
title: "OpportunityOS - Job and Apartment Workflow Setup"
description: "arthurzakirov/opportunityos: 1.6K combined installs; job, apartment, and registration workflows that stop before human-only steps."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/arthurzakirov-opportunityos-setup/"
robots: "index,follow"
last_updated: "2026-12-11"
tags: ["hermes skill", "agent skill", "skill setup", "job applications", "apartment search", "browser automation"]
---

# OpportunityOS - Setup Guide

**Source:** [arthurzakirov/opportunityos](https://www.skills.sh/arthurzakirov/opportunityos) via skills.sh - 1.6K combined installs across 10 indexed listings; surfaced in the December 11, 2026 morning sweep

**GitHub:** [arthurzakirov/opportunityos](https://github.com/arthurzakirov/opportunityos), 0 stars, MIT, branch main, last pushed 2026-09-26, not archived. Skills live under skills/<name>/SKILL.md, with plugin marketplace manifests for Claude Code, Codex, and .agents, plus a scripts/ helper directory.

**Category:** Opportunity workflows for applications, registrations, browser handoffs, and supporting documents, split cleanly between agent-safe preparation and human-only steps.

**Quality Tier:** 🟡 Beta. 8 of 10 listings sampled: no Fail cells; Gen Agent Trust Hub Warn on private-context-bootstrap, Snyk Warn on five skills; MIT licensed, 0 stars, last pushed 2026-09-26.

OpportunityOS packages the operational layer behind finding and pursuing opportunities: searching portals, shortlisting matches, tracking candidates, preparing browser handoffs, filling low-risk fields, and repairing required documents. The core skill is browser-search-and-handoff, a human-in-the-loop workflow that searches a website for entities matching user-defined criteria, collects them in a tracker, finds each follow-up action page or application form, prefills low-risk fields, and stops before human-only steps such as CAPTCHA, OTP, payment, identity verification, or final submission.

Around that sits a set of specialized workflows for one person's real use cases: job applications through a schema-driven operator, a Munich apartment search, ImmoScout24 landlord outreach, Gmail progress tracking, and a Notion opportunity database that ties them together. The design principle is the value: the agent is trusted to prepare and stage, never to make the binding decisions, which keeps high-volume application work safe enough to hand to a coding agent.

## Installation

List the skills in the repo, then install all of them for Codex:

```bash
npx skills add https://github.com/ArthurZakirov/OpportunityOS --list
npx skills add https://github.com/ArthurZakirov/OpportunityOS --skill '*' -a codex -g -y
```

Install one specific skill:

```bash
npx skills add https://github.com/ArthurZakirov/OpportunityOS --skill browser-search-and-handoff -a codex -g -y
```

The repo also ships Claude Code and Codex plugin marketplace manifests, so it can be installed as a plugin instead.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| browser-search-and-handoff | 166 | Human-in-the-loop browser sourcing and shortlisting that prefills low-risk fields and stops before human-only steps. |
| normalize-id-scan-pdf | 163 | Repairing low-quality ID scan PDFs: rotate content, scale up, rename, and self-check for cut-off content. |
| job-application-operator | 160 | Running schema-driven, human-configurable job application workflows with safe autofill and optional autonomous submission. |
| gmail-opportunity-progress | 159 | Monitoring Gmail for application updates and updating a tracker or Notion database. |
| private-context-bootstrap | 157 | Bootstrapping private, remote-backed user context onto a fresh machine without committing personal data. |
| notion-opportunity-database | 157 | Setting up a Notion opportunity database as the system of record for search, scoring, and handoff. |
| munich-apartment-search | 156 | Searching, ranking, and applying for Munich apartments while balancing commute, rent, and flexibility. |
| find-vc-backed-ai-jobs-munich | 156 | Discovering, evaluating, and storing VC-backed AI startup jobs in Munich and nearby markets. |
| immoscout24-landlord-outreach | 153 | Composing and sending concise ImmoScout24 landlord contact messages for rental listings. |
| opportunity-tool-selection | 151 | Deciding which tool mode to use for a workflow: web search, browser, MCP/API, local files, or chat. |

All 10 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

The boundary this collection draws is the transferable idea: let the agent prepare everything and stop it the moment a decision becomes human-only. Applications, registrations, and inquiries all collapse into the same search-then-apply pattern, so one workflow structure covers apartments, jobs, vendors, and programs instead of a bespoke skill per portal. The schema-driven job-application-operator is a good model for safe autofill, a field inventory with an answer policy decides what the agent may fill, and everything else is left for the user. For a Hermes builder automating any high-volume submission workflow, the takeaway is to design the handoff explicitly, track every candidate in one system of record, and keep identity, payment, and final submission out of the agent's hands.

## Usage

| You say | What happens |
|---|---|
| Find Munich apartments matching my criteria | browser-search-and-handoff searches portals, fills a tracker, and stops before submission. |
| Apply to these job listings | job-application-operator runs the schema-driven workflow with safe autofill and logging. |
| Fix this bad ID scan PDF | normalize-id-scan-pdf rotates, scales, renames, and self-checks the document. |
| Track my application responses | gmail-opportunity-progress classifies Gmail updates and updates the tracker or Notion. |
| Set up my opportunity database | notion-opportunity-database creates the Notion database used as the system of record. |
| Contact these landlords on ImmoScout24 | immoscout24-landlord-outreach composes and sends concise contact messages. |
| Find VC-backed AI jobs in Munich | find-vc-backed-ai-jobs-munich discovers, deduplicates, and stores the roles. |

## Verification

```bash
npx skills add https://github.com/ArthurZakirov/OpportunityOS --list
curl -sL https://raw.githubusercontent.com/arthurzakirov/opportunityos/main/skills/browser-search-and-handoff/SKILL.md | head -12
```

The raw SKILL.md path returns 200 (probed 2026-12-11). The --list command prints the ten skills in the repo before you commit to installing them.

## Security

skills.sh verdicts for the 8 sampled skills (verified December 11, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| browser-search-and-handoff | Pass | Pass | Warn |
| normalize-id-scan-pdf | Pass | Pass | Pass |
| job-application-operator | Pass | Pass | Warn |
| gmail-opportunity-progress | Pass | Pass | Warn |
| private-context-bootstrap | Warn | Pass | Pass |
| notion-opportunity-database | Pass | Pass | Warn |
| munich-apartment-search | Pass | Pass | Pass |
| find-vc-backed-ai-jobs-munich | Pass | Pass | Warn |

All 8 sampled listings carry real verdicts (8 of 10 sampled). No Fail cells appear; the Warns are private-context-bootstrap on Gen Agent Trust Hub and five skills on Snyk.

## Limitations

- Snapshot data, verified December 11, 2026: 1,578 combined installs across 10 indexed listings; 0 GitHub stars; MIT; last pushed 2026-09-26. Counts drift over time.
- Only 8 of 10 listings were sampled for security verdicts; the other 2 are unverified.
- Several skills target one person's Munich setup (apartments, ImmoScout24, VC-backed AI jobs) and need that context to be useful.
- The workflows stop at human-only steps such as CAPTCHA, OTP, payment, identity verification, and final submission, so they stage rather than complete an application.
- private-context-bootstrap carries a Gen Agent Trust Hub Warn; it touches remote-backed personal data, so review its report before running it.

## Related

- [Dev Browser - Browser Automation for Coding Agents Setup](/hermes/skills/catalog/sawyerhood-dev-browser-setup/)
- [Mini Browser - Agent-First Browser CLI Setup](/hermes/skills/catalog/mini-browser-setup/)
- [AutoCLI Skill - Social and Web CLI Automation](/hermes/skills/catalog/autocli-skill-setup/)
- [Agent Skills Workflow - Scoped Change Delivery Setup](/hermes/skills/catalog/b-mendoza-agent-skills-setup/)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run --list first to see the ten skills before installing everything with --skill '*'.
- Keep the agent out of CAPTCHA, OTP, payment, identity verification, and final submission; the skills are built to stop exactly there.
- Run private-context-bootstrap before the job and apartment workflows so personal data stays out of the public repository.
- Prefer the Notion database as the system of record so every workflow writes to one place instead of separate trackers.
- Repair ID scans with normalize-id-scan-pdf before any application that requires a presentable document.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
