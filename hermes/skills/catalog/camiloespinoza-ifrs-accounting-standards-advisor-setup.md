---
title: "IFRS Accounting Standards Advisor - Setup Guide"
description: "camiloespinoza/ifrs-accounting-standards-advisor: 0.3K combined installs across 1 listing; expert IFRS guidance for recognition and disclosure."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/camiloespinoza-ifrs-accounting-standards-advisor-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "ifrs", "accounting", "financial reporting"]
---

# IFRS Accounting Standards Advisor - Setup Guide

**Source:** [camiloespinoza/ifrs-accounting-standards-advisor](https://www.skills.sh/camiloespinoza/ifrs-accounting-standards-advisor) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 0 stars, no LICENSE file, `main` branch, last pushed 2026-02-25, a single `SKILL.md` at the repository root with five files under `references/`, 7 files.
**Category:** Accounting standards advisory (IFRS/IAS analysis, recognition and measurement, presentation and disclosure, policy drafting)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

camiloespinoza/ifrs-accounting-standards-advisor is a single-skill guide for IFRS Accounting Standards analysis, covering IAS/IFRS plus the relevant IFRIC/SIC interpretations. The skill walks through scope-first transaction assessment, recognition and measurement, presentation and disclosure analysis, accounting policy drafting, technical memo drafting, and audit-ready issue triage.

The repository is a single SKILL.md at the root with five reference files: disclosure patterns, a fact-pattern question bank, an IFRS topic map, a judgment framework, and output templates. The GitHub README fetch returned a 503 at snapshot time, so the install command below follows the skills.sh listing rather than the README.

## Installation

Install the single skill with the skills CLI:

```bash
npx skills add camiloespinoza/ifrs-accounting-standards-advisor
```

The repository README carries no install command (the GitHub README fetch returned a 503 at snapshot time), so the command above is the skills.sh listing command. The skill is a single `SKILL.md` at the repository root, with its references under `references/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ifrs-accounting-standards-advisor | 257 | Expert guidance for IFRS analysis (IAS/IFRS plus IFRIC/SIC): scope-first transaction assessment, recognition and measurement, presentation and disclosure, accounting policy and technical memo drafting, and audit-ready issue triage. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Accounting guidance lives in dense standards text that rewards a structured pass, not a one-shot summary. This skill encodes a scope-first sequence: assess the transaction before jumping to recognition, then work measurement, presentation and disclosure in order, so a Hermes agent produces a defensible analysis instead of a plausible-sounding answer.

The reference files give the agent a topic map, a fact-pattern question bank and a judgment framework to lean on, which turns open-ended questions like "how do I recognize this arrangement" into a checklist-driven path. For teams that need audit-ready output, the memo and disclosure templates keep the agent's answer in the shape reviewers expect.

The skill is young - zero stars and no LICENSE file at snapshot time - so treat it as a specialist prompt you review before relying on, but its all-Pass security verdict and focused scope make it a reasonable starting point for IFRS questions.

## Usage

| You say | What happens |
|---|---|
| "How should we recognize this revenue arrangement?" | Loads the advisor, runs a scope-first assessment, then works recognition, measurement and disclosure in order. |
| "Draft an accounting policy for this" | Loads the advisor and drafts the policy from the output templates. |
| "Write a technical memo on this issue" | Loads the advisor and drafts a technical memo for the transaction. |
| "Is this IFRS 15 or IFRS 16?" | Loads the advisor, checks the IFRS topic map, and triages the standard before analysis. |
| "Triage this issue for audit" | Loads the advisor and produces an audit-ready issue triage. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/camiloespinoza/ifrs-accounting-standards-advisor/main/SKILL.md | head -8
```

After installing, read the SKILL.md frontmatter and the `references/` files for the trigger wording and output templates.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ifrs-accounting-standards-advisor | Pass | Pass | Pass |

The single sampled listing reads Pass across all three scanners.

## Limitations

- Snapshot data, verified 2026-12-27: 257 combined installs across 1 indexed listing; 0 GitHub stars; no LICENSE file; last pushed 2026-02-25. Counts drift over time.
- The repository has no LICENSE file, so the skill's reuse terms are unclear until the author adds one.
- The GitHub README fetch returned a 503 at snapshot time, so install guidance here follows the skills.sh listing rather than the README.
- Zero GitHub stars at snapshot time: the project is young and lightly adopted.

## Related

- [FinanceSkills - Accounting and Audit Skill Suite Setup](/hermes/skills/catalog/financeskills-setup)
- [AI Accounting Skills - Bookkeeping to Beancount Setup](/hermes/skills/catalog/cynco-labs-ai-accounting-skills-setup)
- [CPA Skills - Accounting and Tax Agent Toolkit Setup](/hermes/skills/catalog/adoptai-cpa-skills-setup)
- [Open Accountant Skills - Bookkeeping and Tax Setup](/hermes/skills/catalog/openaccountant-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for the scope-first transaction assessment before recognition and measurement.
- Use the reference files (topic map, fact-pattern question bank, judgment framework) alongside the skill.
- Draft accounting policy and technical memos from the output templates for consistency.
- The repository has no LICENSE file; confirm reuse terms with the author before shipping anything built on it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
