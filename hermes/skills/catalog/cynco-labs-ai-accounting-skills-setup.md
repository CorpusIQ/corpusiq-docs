---
title: "AI Accounting Skills - Bookkeeping to Beancount Setup"
description: "cynco-labs/ai-accounting-skills: 1.3K combined installs across 48 listings; bookkeeping skills from bank statements to Beancount and Fava."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/cynco-labs-ai-accounting-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "accounting", "bookkeeping", "beancount", "fava"]
---

# AI Accounting Skills - Setup Guide

**Source:** [cynco-labs/ai-accounting-skills](https://www.skills.sh/cynco-labs/ai-accounting-skills) via skills.sh - 1.3K combined installs across 48 indexed listings; first seen Dec 15, 2026 (morning sweep)
**GitHub:** 6 stars, MIT license, `main` branch, last pushed 2026-07-09, skills organized across plugin directories (`accounting-engagement/`, `bookkeeping-accounting/`, `reconciliation-accounting/`, and more) plus a CLI and npm package
**Category:** Accounting and bookkeeping skills / financial tooling
**Quality Tier:** 🟡 Yellow. 20 of 20 sampled skills, 3 scanners each: 58 Pass, 2 Warn, 0 Fail.

`cynco-labs/ai-accounting-skills` is an agent-native accounting system that turns a folder of bank statements into defensible books. The pipeline runs smart intake, bank-statement extraction, transaction classification, double-entry journals, a calculated trial balance, and finally a Beancount ledger with a Fava UI for review.

The top indexed skill, bank-reconciliation, carries 42 installs; journal-entries and adjusted-trial-balance follow at 35 each. The README's core claim is that the trial balance is always calculated from journals by script, never typed by hand, and that bank reconciliation must land at RM 0.00 before anything is called final. Malaysia (MPERS / MFRS / ITA) ships first, with other countries planned as data packs.

## Installation

Install once via the skills CLI, or use the optional Claude Code plugins and the npm command-line tools:

```bash
npx skills add cynco-labs/ai-accounting-skills
```

Claude Code plugin:

```text
/plugin marketplace add https://github.com/cynco-labs/ai-accounting-skills
/plugin install accounting-engagement@claude-for-accounting
```

Command-line tools (no clone needed; require Node 18+ and Python 3):

```bash
npx @cynco/accounting-skills extract ./statements --json ./txns.json
npx @cynco/accounting-skills classify ./txns.json
npx @cynco/accounting-skills post ./clients/acme --opening-from-bank
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bank-reconciliation | 42 | Reconcile the bank GL to the statement and land at RM 0.00. |
| journal-entries | 35 | Post classified lines into balancing double-entry journals, then roll the trial balance. |
| adjusted-trial-balance | 35 | Derive the adjusted TB via roll_tb --adjusted after year-end adjustments. |
| subledger-reconciliations | 33 | Reconcile AR/AP and other subledgers to their control accounts. |
| extract-bank-statement | 33 | Extract bank PDF/CSV into transactions.json with running-balance proof. |
| classify-transactions | 33 | Classify bank lines to the chart of accounts, standards-aware under MPERS/MFRS. |
| chart-of-accounts | 33 | Select an entity chart of accounts with optional industry overlay. |
| year-end-adjustments | 32 | Catalogue and post year-end adjusting journals (depreciation, accruals, prepayments). |
| capitalise-or-expense | 31 | Capitalise-vs-expense analysis for material spend such as PPE, repairs and software. |
| prepare-primary-statements | 30 | Prepare the balance sheet and income statement from the adjusted trial balance. |
| preliminary-trial-balance | 29 | Derive the preliminary TB via roll_tb. |
| cross-tie-check | 29 | Cross-tie financial statement lines to the adjusted TB and notes. |
| smart-intake | 28 | Document-first intake: infer company details and ask at most 3 questions. |
| record-transactions | 28 | Capture multi-stream registers (bank, sales, purchases, payroll) with source provenance. |
| prepare-notes | 28 | Draft notes tied to the primary statements. |
| open-fava | 28 | Open the Fava UI on a valid Beancount ledger. |
| export-beancount | 28 | Export balanced journals to a Beancount ledger as the system of record. |
| auditor-pack | 28 | Assemble the auditor support pack from locked workpapers. |
| ask-accounting | 28 | Route a lost agent to the right slash command. |

The remaining 29 indexed listings range from 25 to 27 installs.

## Why This Matters for Hermes Agents

Accounting is a domain where a generic agent fails loudly: it invents company details, types trial-balance numbers into Excel by hand, and skips reconciliation. This suite is designed specifically to stop those failure modes by making the files on disk the books and forcing every figure through a script.

The differentiator for Hermes agents is the hard gates. Bank reconciliation must reach RM 0.00, the trial balance is calculated from journals rather than typed, and a QC section must pass before anything is marked final. That is a working model for verification-first agent behavior in any domain.

The Beancount plus Fava pairing also matters: exporting the locked ledger to a plain-text double-entry format gives a human an auditable, machine-readable artifact instead of a spreadsheet the agent might have faked.

## Usage

| You say | What happens |
|---|---|
| "Do the accounting for this folder" | smart-intake reads the files, infers company details, and starts extracting banks. |
| "Reconcile the bank account" | bank-reconciliation matches the GL to the statement and must land at RM 0.00. |
| "Classify these transactions" | classify-transactions codes bank lines to the chart of accounts, standards-aware when needed. |
| "Post the books" | journal-entries builds balancing double-entry journals, then roll_tb produces the trial balance. |
| "Show me the ledger" | open-fava launches Fava on the Beancount ledger for interactive review. |
| "Put together the auditor pack" | auditor-pack assembles the support pack from locked workpapers. |

## Verification

Probe the skills before installing. The bank-reconciliation skill and the README both return 200 on the `main` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/cynco-labs/ai-accounting-skills/main/accounting-engagement/skills/bank-reconciliation/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/cynco-labs/ai-accounting-skills/main/README.md | head -20
```

Skills live under plugin directories such as `accounting-engagement/skills/<name>/SKILL.md` and `reconciliation-accounting/skills/<name>/SKILL.md`; several skills have copies under more than one plugin. Confirm the skill you want exists in the current tree before wiring it in.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bank-reconciliation | Pass | Pass | Pass |
| journal-entries | Pass | Pass | Warn |
| adjusted-trial-balance | Pass | Pass | Pass |
| subledger-reconciliations | Pass | Pass | Pass |
| extract-bank-statement | Pass | Pass | Pass |
| classify-transactions | Pass | Pass | Pass |
| chart-of-accounts | Pass | Pass | Pass |
| year-end-adjustments | Pass | Pass | Pass |
| capitalise-or-expense | Pass | Pass | Pass |
| prepare-primary-statements | Pass | Pass | Pass |
| preliminary-trial-balance | Pass | Pass | Pass |
| cross-tie-check | Pass | Pass | Pass |
| smart-intake | Pass | Pass | Pass |
| record-transactions | Pass | Pass | Warn |
| prepare-notes | Pass | Pass | Pass |
| open-fava | Pass | Pass | Pass |
| export-beancount | Pass | Pass | Pass |
| auditor-pack | Pass | Pass | Pass |
| ask-accounting | Pass | Pass | Pass |
| validate-beancount | Pass | Pass | Pass |

The sample covers 20 of 48 indexed listings. Only two Warns appear across the 60 sampled verdicts: journal-entries and record-transactions each carry a Snyk Warn, and nothing fails.

## Limitations

- Snapshot data, verified 2026-12-15: 1,334 combined installs across 48 indexed listings; 6 GitHub stars; MIT; last pushed 2026-07-09. Counts drift over time.
- The repository has not been pushed since 2026-07-09, so the suite is stable but not under active development.
- The suite is built for Malaysia first (MPERS / MFRS / ITA); other country packs are planned but not yet shipped.
- The README positions every output as a draft for a professional accountant to review; it is not signed financial statements, an audit opinion, or tax advice.
- The command-line tools need Node 18+ and Python 3 with `pip install -r requirements.txt`.
- Several skills appear under more than one plugin directory, so the 48 listing count is not a unique-file count.

## Related

- [FinanceSkills - Accounting and Audit Skill Suite Setup](/hermes/skills/catalog/financeskills-setup)
- [Open Accountant Skills - Bookkeeping and Tax Setup](/hermes/skills/catalog/openaccountant-skills-setup)
- [Solo Founder Skills - Bootstrapped SaaS Setup](/hermes/skills/catalog/whawkinsiv-solo-founder-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Say "do the accounting" or point at a folder; smart-intake infers details and asks at most 3 questions instead of opening with a long form.
- Prefer CSV statements; the Maybank Islamic PDF adapter exists for when you need it.
- Let the scripts run the numbers - never let the agent type trial-balance totals or journal lines into chat.
- Resume any job from `engagement_state.json`; progress is saved after every step.
- Export to Beancount only after the QC lock, so the ledger stays the auditable system of record.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
