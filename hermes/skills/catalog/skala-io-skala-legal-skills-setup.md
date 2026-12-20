---
title: "Skala Legal Skills - Startup Legal Skill Suite Setup"
description: "skala-io/skala-legal-skills: 1.2K combined installs across 12 listings; lawyer-built startup legal skills for diligence, SAFEs, and agreements."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/skala-io-skala-legal-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "legal", "startup", "due diligence"]
---

# Skala Legal Skills - Setup Guide

**Source:** [skala-io/skala-legal-skills](https://www.skills.sh/skala-io/skala-legal-skills) via skills.sh - 1.2K combined installs across 12 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 54 stars, Apache-2.0 license, `main` branch, last pushed 2026-02-10, skills at `skills/<name>/SKILL.md` with `references/` playbooks, checklists and templates (70 files).
**Category:** Legal / startup agreements
**Quality Tier:** 🟠 Orange. 12 of 12 sampled skills, 3 scanners each: 30 Pass, 5 Warn, 1 Fail.

Skala Legal Skills is a curated set of legal skills built by lawyers at Skala for Claude and other AI agents, aimed at startup founders, investors and attorneys working with early-stage companies. Each skill pairs a SKILL.md with reference playbooks and checklists.

Coverage spans due diligence, SAFE and SAFT review, term sheets, contractor and influencer agreements, board resolutions, client alerts, open-source licensing, jurisdiction choice and Regulation S offerings. Most skills use a three-way trigger model: `check contract` for a checklist review, `advise` or `review` for a full consultation, and `generate` or `template` for a Skala template.

## Installation

The README's install table lists this CLI command (it points at `skala-io/legal-skills`, which also resolves; the indexed source is `skala-io/skala-legal-skills`):

```bash
npx skills add skala-io/legal-skills
```

Manual install:

```bash
git clone https://github.com/skala-io/legal-skills.git
```

then copy the skill folders from `skills/` into `.claude/skills/` or `~/.claude/skills/` for global access.

Claude Code plugin:

```bash
/plugin marketplace add skala-io/ai-plugins
/plugin install legal-skills@skala-io-plugins
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| startup-due-diligence | 345 | Legal due diligence for seed and Series A startups: document review, cap table analysis, red flags and report generation. |
| contractor-agreement-review | 122 | Review contractor and consulting agreements for misclassification, IP, liability and termination. |
| term-sheet-review | 121 | Analyze VC term sheets clause by clause with negotiation guidance. |
| jurisdiction-advisor | 117 | Advise founders on jurisdiction and entity choice (Delaware, Wyoming, BVI, Singapore and more). |
| open-source-license | 106 | Select licenses, check compatibility, review OSS compliance and generate LICENSE/NOTICE files. |
| safe-review | 89 | Review and draft YC SAFE agreements with canonical template comparison. |
| board-resolutions-review | 75 | Review board and stockholder resolutions for authority, quorum and execution. |
| saft-review | 68 | Review and draft SAFTs and token warrants with securities-law guidance. |
| client-alert-drafting | 67 | Draft client alerts and publications on legal developments, output as .docx or .md. |
| influencer-agreement-review | 64 | Review influencer and creator agreements for content rights, exclusivity and FTC compliance. |
| reg-s-offering | 62 | Guidance on Regulation S offshore offerings and safe harbor requirements. |
| nda-review | 4 | Indexed listing with no SKILL.md in the current tree and no README description. |

No indexed listings fall below the threshold; all 12 appear above.

## Why This Matters for Hermes Agents

Legal review is high-stakes, and the failure mode for a generic agent is confident wrongness. These skills change that by encoding lawyer-built checklists and playbooks, so the agent works from a defined scope (a stated jurisdiction, explicit triggers) instead of improvising. The three-way trigger model gives a predictable escalation path: a quick checklist first, a full consultation when asked, and a template only on explicit request.

The .docx templates (cap table memos, diligence reports, SAFE documents) are a concrete deliverable layer that generic skills lack. For a builder handing legal review to an agent, the value is the guardrails: explicit jurisdiction scoping and a visible red-flag checklist that a human can audit.

## Usage

| You say | What happens |
|---|---|
| "Run due diligence on this startup" | startup-due-diligence runs document review, cap table analysis and red flags, then a report. |
| "Review this SAFE" | safe-review compares it against canonical YC templates and analyzes the stack. |
| "Check this contractor agreement" | contractor-agreement-review runs the misclassification, IP and liability checklist. |
| "Pick an open-source license" | open-source-license walks selection and compatibility, then generates LICENSE/NOTICE files. |
| "Where should we incorporate?" | jurisdiction-advisor weighs Delaware vs other states and entity types for the industry. |
| "Draft a client alert on the new law" | client-alert-drafting writes the alert and outputs .docx or .md. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/skala-io/skala-legal-skills/main/skills/startup-due-diligence/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/skala-io/skala-legal-skills/main/skills/safe-review/SKILL.md | head -12
```

The README's install commands reference `skala-io/legal-skills` while the indexed source is `skala-io/skala-legal-skills`; both resolve, but confirm the target before scripting the install.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| startup-due-diligence | Pass | Pass | Pass |
| contractor-agreement-review | Pass | Pass | Warn |
| term-sheet-review | Pass | Pass | Warn |
| jurisdiction-advisor | Pass | Pass | Pass |
| open-source-license | Pass | Pass | Warn |
| safe-review | Pass | Pass | Warn |
| board-resolutions-review | Pass | Pass | Pass |
| saft-review | Pass | Pass | Fail |
| client-alert-drafting | Pass | Pass | Warn |
| influencer-agreement-review | Pass | Pass | Pass |
| reg-s-offering | Pass | Pass | Pass |
| nda-review | Pass | Pass | Pass |

Across the 12 sampled skills the scanners returned 30 Pass, 5 Warn and 1 Fail verdict. The single Fail is a Snyk finding on saft-review; the five Warns are Snyk on contractor-agreement-review, term-sheet-review, open-source-license, safe-review and client-alert-drafting. The Gen Agent Trust Hub and Socket are Pass on all 12.

## Limitations

- Snapshot data, verified 2026-12-20: 1,240 combined installs across 12 indexed listings; 54 GitHub stars; Apache-2.0 license; last pushed 2026-02-10. Counts drift over time.
- The README's install commands point at `skala-io/legal-skills` while the indexed source is `skala-io/skala-legal-skills`; the two names differ and should be reconciled before installing.
- The `nda-review` listing carries installs and a security verdict but has no SKILL.md in the current tree and no README description.
- Several skills scope to a single US jurisdiction (Delaware for board resolutions, New York for contractor and influencer reviews); read the scope before relying on them elsewhere.
- saft-review carries a Snyk Fail; review it on skills.sh before use.
- These skills provide guidance and structure, not legal advice; they do not replace a lawyer.

## Related

- [Lawve AI Legal Skills - Curated Agent Skills for Legal Work](/hermes/skills/catalog/lawve-ai-awesome-legal-skills-setup)
- [LLM Council - Five Advisor Decision Skill Setup](/hermes/skills/catalog/aiwithremy-claude-skills-llm-council-setup)
- [Arize Phoenix Skills - LLM Observability for Agents](/hermes/skills/catalog/arize-phoenix-skills-setup)
- [GenOffice Skills - Open-Source AI Office Suite Setup](/hermes/skills/catalog/genspark-genoffice-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the trigger words ("check contract", "advise", "generate") to control review depth.
- Keep the shipped .docx templates; they are built for cap table memos and diligence reports.
- For a quick pass, ask for a checklist review first, then escalate to a full consultation only if needed.
- Treat jurisdiction-scoped skills as Delaware or New York specific unless the skill says otherwise.
- Reconcile the repo name (`skala-io/legal-skills` vs `skala-io/skala-legal-skills`) before scripting the install.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
