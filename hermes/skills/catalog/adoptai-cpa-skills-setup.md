---
title: "CPA Skills - Accounting and Tax Agent Toolkit Setup"
description: "adoptai/cpa-skills: 0.7K combined installs across 42 listings; free AI skills for CPAs that prove their own work and run fully locally."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/adoptai-cpa-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "accounting", "tax", "audit"]
---

# CPA Skills - Setup Guide

**Source:** [adoptai/cpa-skills](https://www.skills.sh/adoptai/cpa-skills) via skills.sh - 0.7K combined installs across 42 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 18 stars, MIT license, `dev` branch, last pushed 2026-10-28, skills at `skills/<name>/SKILL.md` with per-skill Python scripts (192 files).
**Category:** Accounting / tax / audit automation
**Quality Tier:** 🟡 Yellow. 20 of 42 sampled skills, 3 scanners each: 44 Pass, 16 Warn, 0 Fail.

CPA Skills is a suite of accounting and tax skills for AI agents, built by Adopt AI for accountants, tax professionals, controllers, and auditors who want an agent to handle the mechanical layer of the work: extraction, matching, footing, tie-outs, and anomaly detection, without ever sending client data anywhere.

The defining design rule is that every skill proves its own work and refuses to deliver a workpaper that does not tie. An unproven workpaper is worse than no workpaper, because it gets relied on and signed. Each skill has a stated output gate: the bank reconciliation is not delivered until the unexplained difference is exactly 0.00, the tax return review is not delivered until every tested item carries a form and line reference plus a source document, and so on through the catalog.

Everything runs locally: no network calls, no uploads, no cloud OCR, no telemetry, and no API keys. The skills also deliberately omit statutory figures, which change annually, and stop where professional judgment starts.

## Installation

The recommended path is the CLI:

```bash
npx skills add adoptai/cpa-skills
```

Install specific skills with:

```bash
npx skills add adoptai/cpa-skills --skill bank-rec-to-gl audit-sampling
```

List available skills with `npx skills add adoptai/cpa-skills --list`. The CLI detects your agents and asks where to install; pass `-a claude-code` explicitly if you run it from inside an agent session. A Claude Code plugin route (`/plugin marketplace add adoptai/cpa-skills`), one-click `.skill` files from `dist/`, copy-and-paste markdown files, a git clone, a git submodule, and a fork-and-customize path are all documented.

Dependencies are Python 3.9+ plus:

```bash
pip install openpyxl pdfplumber
```

Optional local OCR for scanned statements needs `ocrmypdf` and tesseract.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bank-statement-to-excel | 42 | Convert PDF bank, credit card, and merchant statements into a proven Excel workbook. |
| trial-balance-integrity | 32 | Test a trial balance and chart of accounts before building anything on them. |
| bank-rec-to-gl | 32 | Reconcile a bank statement to the GL cash account into a four-column workpaper. |
| journal-entry-anomaly-scan | 30 | Full-population JE scan for duplicates, round-dollar, weekend, and after-hours entries. |
| tax-return-review | 28 | Review a prepared return against a checklist with evidence for every item tested. |
| bank-rec-review | 28 | Independently recompute a bank reconciliation someone else prepared. |
| audit-workpaper | 27 | Build a workpaper whose conclusion is validated against its evidence. |
| ar-aging-tie-out | 27 | Tie the AR aging to the GL and recompute every bucket from invoice dates. |
| return-yoy-variance | 26 | Compare this year to last year and require causal explanations for variances. |
| receipts-to-expense | 26 | Turn receipt images into an expense spreadsheet proved by internal sums. |
| audit-sampling | 26 | Select an audit sample with a recorded seed for exact re-performance. |
| cash-flow-tieout | 25 | Build an indirect-method cash flow statement proved to the balance sheet. |
| three-way-match | 24 | Match purchase orders, invoices, and receiving with tolerance and duplicate detection. |
| month-end-close-checklist | 24 | Build a close checklist derived from your own trial balance. |
| depreciation-tie-out | 24 | Tie the fixed asset register to the depreciation schedule and return. |
| filing-diff | 23 | Compare two versions of a return field by field and propagate changes. |
| cutoff-and-unrecorded-liabilities | 23 | Test cutoff and search for liabilities that were never recorded. |

The remaining 25 indexed listings range from 5 to 22 installs.

## Why This Matters for Hermes Agents

Accounting work has a mechanical layer that is exactly the kind of thing agents are good at and exactly the kind of thing practitioners skip under time pressure: matching transactions, footing schedules, and checking whether numbers tie. This suite packages that layer as proven, file-producing workflows.

The proof discipline is the differentiator worth adopting. Each skill refuses to ship until a concrete condition holds, so a workpaper the agent produces is something a preparer can actually rely on, not a plausible-looking draft. The "no exceptions noted" refusal in audit-workpaper is a direct response to the most frequently cited documentation deficiency in inspection.

The local-only posture also solves a real adoption blocker. For firms with a written information security program, these skills sit inside it rather than around it: nothing leaves the machine, so there is no third-party vendor to add to a data map and no third party processing client data.

For a builder, the pipeline is a good template for domain skills generally: each skill names its input schema and output gate, so skills can chain (bank-statement-to-excel feeds bank-rec-to-gl feeds balance-sheet-recon-pack) without a hidden handoff contract.

## Usage

| You say | What happens |
|---|---|
| "Convert these bank statement PDFs to Excel" | Runs bank-statement-to-excel and proves the extract ties to the statement's opening and closing balances. |
| "Reconcile January for the operating account" | Runs bank-rec-to-gl and delivers a four-column reconciliation with the unexplained difference at 0.00. |
| "Review this 1065 against my checklist before I sign it" | Runs tax-return-review with form and line references plus source documents for every item. |
| "Scan the GL for unusual journal entries" | Runs journal-entry-anomaly-scan and returns a risk-ranked exception listing. |
| "Summarize these K-1s and tell me if any are missing" | Runs k1-extract-summarize and foots aggregate K-1s to the entity return. |
| "Select 40 receivables for confirmation" | Runs audit-sampling with a recorded seed so the selection can be re-performed. |
| "Does our AR aging tie, and which receivables are really old?" | Runs ar-aging-tie-out, recomputing every bucket from invoice dates. |

## Verification

Confirm a skill file exists on the `dev` branch before installing (note the branch is not `main`):

```bash
curl -fsSL https://raw.githubusercontent.com/adoptai/cpa-skills/dev/skills/bank-statement-to-excel/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/adoptai/cpa-skills/dev/skills/trial-balance-integrity/SKILL.md | head -12
```

After installing, confirm Python 3.9+ and the two dependencies, then run `./validate-skills.sh` from a checkout to confirm spec compliance and that no client-shaped data is committed.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bank-statement-to-excel | Pass | Pass | Warn |
| trial-balance-integrity | Pass | Pass | Warn |
| bank-rec-to-gl | Pass | Pass | Pass |
| journal-entry-anomaly-scan | Pass | Pass | Warn |
| tax-return-review | Pass | Pass | Pass |
| bank-rec-review | Pass | Pass | Warn |
| audit-workpaper | Pass | Pass | Warn |
| ar-aging-tie-out | Pass | Pass | Warn |
| return-yoy-variance | Pass | Pass | Warn |
| receipts-to-expense | Pass | Pass | Warn |
| audit-sampling | Pass | Pass | Warn |
| cash-flow-tieout | Pass | Pass | Pass |
| three-way-match | Pass | Pass | Pass |
| month-end-close-checklist | Pass | Pass | Warn |
| depreciation-tie-out | Pass | Pass | Warn |
| filing-diff | Pass | Pass | Warn |
| cutoff-and-unrecorded-liabilities | Pass | Pass | Warn |
| k1-extract-summarize | Pass | Pass | Warn |
| revenue-trace-to-source | Pass | Pass | Warn |
| sales-tax-reconciliation | Pass | Pass | Warn |

The sample covers 20 of 42 indexed listings. Every skill passes the Gen Agent Trust Hub and Socket; 16 carry a Snyk Warn, none a Fail. The scripts make no network calls and spawn only `ocrmypdf` in the optional OCR path, but review any script before running it in a firm environment.

## Limitations

- Snapshot data, verified 2026-12-22: 695 combined installs across 42 indexed listings; 18 GitHub stars; MIT license; last pushed 2026-10-28. Counts drift over time.
- Only 17 of 42 indexed listings carry 23 or more installs; the other 25 sit at 5 to 22 installs and are summarized in the tail line above.
- The repo's default branch is `dev`, not `main`; future editors should not "fix" the branch in raw URLs.
- Statutory figures are deliberately absent; confirm every threshold, rate, limit, and deadline against current authority.
- These are tools, not a substitute for professional judgment; output must be reviewed by a qualified professional before it is relied on or filed.
- The skills stop where judgment starts: they report that an entry was posted at 2 a.m. by its own approver without characterizing intent.

## Related

- [Open Accountant Skills - Bookkeeping and Tax Setup](/hermes/skills/catalog/openaccountant-skills-setup)
- [Bagisto Agent Skills - Official Ecommerce Platform Setup](/hermes/skills/catalog/bagisto-agent-skills-setup)
- [Israeli Tax and Finance Skills - 50-Skill Setup](/hermes/skills/catalog/skills-il-tax-and-finance-setup)
- [Checklist Design Skills - UI Review Checklists Setup](/hermes/skills/catalog/checklist-design-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run trial-balance-integrity first on a new client, cleanup, or conversion; every other skill assumes the trial balance is sound.
- Fork and set your firm's materiality thresholds and review checklist; thresholds and checklist items are plain parameters and prose.
- Use `./validate-skills.sh` after any edit to the skills to confirm spec compliance and that no spreadsheet, PDF, or TIN-shaped string is committed.
- Sample-check output against source the first time you use a skill with a new document format or ERP export.
- Keep working files in a local directory you control and shred under your retention policy; output filenames use client name and period only.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
