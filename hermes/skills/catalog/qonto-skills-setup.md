---
title: "Qonto Skills - AI Finance Skills Marketplace Setup"
description: "qonto/skills: 2.6K combined installs across 53 listings; AI finance skills for Qonto accounts covering tax, cash, invoices, subscriptions and more."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/qonto-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "finance", "accounting", "tax", "qonto"]
---

# Qonto Skills - Setup Guide

**Source:** [qonto/skills](https://www.skills.sh/qonto/skills) via skills.sh - 2.6K combined installs across 53 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 12 stars, MIT license, `main` branch, last pushed 2026-12-18, skills at `community/<name>/skills/<name>/SKILL.md` with per-plugin docs, references and scripts (678 files).
**Category:** Business finance / accounting for Qonto accounts
**Quality Tier:** 🟡 Yellow. 20 of 53 sampled skills, 3 scanners each: 42 Pass, 18 Warn, 0 Fail.

Qonto Skills is a marketplace of Agent Skills for Qonto, the European business banking platform, packaged as plugins for Claude, Codex, GitHub Copilot and other agents. The skills read and act on a Qonto account through the Qonto MCP server.

The 53 indexed listings span French tax and accounting workflows (VAT returns, tax pre-audits, cash forecasts, invoice chasing, receipt hunting), plus community contributions from partners such as Argentier, MPP and Alphacor. Most skills are read-only; the MCP server cannot move money and at most creates a transfer request a member signs in the Qonto app with 2FA.

## Installation

Connect the Qonto MCP server first, then add the skills. For Claude Code:

```bash
claude mcp add --transport http qonto https://mcp.qonto.com/mcp
```

Then add the marketplace and the plugins you want:

```text
/plugin marketplace add qonto/skills
/plugin install veto@qonto
/reload-plugins
```

For Cursor, Gemini CLI and other agents, install with the skills CLI (Node.js 22.20+):

```bash
npx skills add qonto/skills
```

`--skill veto` picks one skill and `-g` installs for every project. Every call runs as you through OAuth, so there are no API keys to share.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| qonto-counterparty-watch | 114 | Legal-health radar that ranks clients and suppliers by exposure and flags French registry alerts. |
| qonto-tax-pilot | 112 | Dated French tax schedule and 90-day cash pilot with a transfer request to a tax sub-account. |
| veto | 112 | Guarded accounts receivable: audit clients, prepare compliant invoices and quotes, and chase payment. |
| qonto-vat-return | 111 | French VAT return (CA3) prepared box by box from real account data. |
| qonto-tax-radar | 111 | French tax pre-audit that screens transactions against the axes DGFIP auditors use. |
| qonto-crew-onboard | 107 | One-sentence financial onboarding and offboarding of an employee on Qonto. |
| qonto-supplier-detective | 96 | Forensic audit of supplier invoices and payments to find duplicates and IBAN changes. |
| qonto-grant-scout | 92 | Public-funding scout that matches the company profile to French aid referentials. |
| qonto-asset-registry | 92 | Fixed-asset register and insurance inventory built from Qonto transactions. |
| qonto-prescription-guard | 90 | Legal expiry radar for unpaid client invoices with an act-before schedule. |
| qonto-sector-benchmark | 89 | Sector health check-up that compares real ratios to INSEE sector statistics. |
| argentier-cash-forecast | 85 | 13-week cash forecast built client by client from a Qonto account. |
| qonto-fisca-copilot | 84 | Proactive tax co-pilot that surfaces missed deductions and tax breaks per country. |
| qonto-carbon-ledger | 84 | Spend-based carbon footprint estimator from Qonto debits with sourced factors. |
| argentier | 81 | Finds money a business can stop spending: duplicates, ghost subscriptions, price hikes. |
| qonto-receipt-hunter | 80 | Finds transactions missing receipts and hunts the originals down in Gmail and Drive. |

The remaining 37 indexed listings range from 2 to 79 installs.

## Why This Matters for Hermes Agents

Accounting and tax work is rule-heavy, document-heavy and boring, which makes it a good fit for agents but dangerous when an agent hallucinates a figure. Qonto's skills pair every number with a real Qonto transaction and keep most operations read-only, which is the right shape for finance automation.

The MCP-first design is worth copying: there are no API keys, every call runs as the user through OAuth, and the server cannot move money. That boundary - the agent proposes, a human approves in the app with 2FA - is what makes these skills safe to let near a bank account.

The marketplace is also a worked example of packaging agent skills as plugins with format checks, CODEOWNERS and a public PR review process, so it doubles as a contribution-model reference.

## Usage

| You say | What happens |
|---|---|
| "Prepare my CA3 VAT return for June" | Runs qonto-vat-return to build the declaration box by box from account data. |
| "Run my French tax pre-audit" | Runs qonto-tax-radar to screen transactions and return a risk report per audit axis. |
| "Who owes me money and are they in trouble?" | Runs qonto-counterparty-watch to rank counterparties and flag registry alerts. |
| "Hunt my missing receipts" | Runs qonto-receipt-hunter to rank missing-receipt transactions and fetch originals. |
| "Did I pay anything twice?" | Runs qonto-supplier-detective to find duplicate invoices and changed payment IBANs. |
| "Onboard Sam as an account exec" | Runs qonto-crew-onboard to invite the member and prepare a policy-compliant capped card. |

## Verification

Confirm a sample skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/qonto/skills/main/community/qonto-vat-return/skills/qonto-vat-return/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/qonto/skills/main/community/veto/skills/veto/SKILL.md | head -12
```

After connecting the MCP server, confirm the sign-in works and that a plugin appears under `/plugin marketplace add qonto/skills` before enabling any read-write flow.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| qonto-counterparty-watch | Pass | Pass | Pass |
| qonto-tax-pilot | Warn | Pass | Warn |
| veto | Pass | Pass | Warn |
| qonto-vat-return | Pass | Pass | Warn |
| qonto-tax-radar | Pass | Pass | Warn |
| qonto-crew-onboard | Pass | Pass | Warn |
| qonto-supplier-detective | Pass | Pass | Warn |
| qonto-grant-scout | Pass | Pass | Warn |
| qonto-asset-registry | Pass | Pass | Warn |
| qonto-prescription-guard | Pass | Pass | Warn |
| qonto-sector-benchmark | Pass | Pass | Warn |
| argentier-cash-forecast | Pass | Pass | Warn |
| qonto-fisca-copilot | Pass | Pass | Warn |
| qonto-carbon-ledger | Pass | Pass | Pass |
| argentier | Pass | Pass | Warn |
| qonto-receipt-hunter | Pass | Pass | Warn |
| qonto-invoice-chaser | Pass | Pass | Warn |
| board-pack | Pass | Pass | Pass |
| qonto-rgpd-register | Pass | Pass | Warn |
| qonto-subscription-audit | Pass | Pass | Warn |

The sample covers 20 of 53 indexed listings. Socket passes on all 20 skills, the Gen Agent Trust Hub carries one Warn (qonto-tax-pilot), and 17 skills carry a Snyk Warn, with no Fails. The MCP server cannot move money and runs as you through OAuth, but re-check each skill's security page before enabling read-write flows.

## Limitations

- Snapshot data, verified 2026-12-20: 2,628 combined installs across 53 indexed listings; 12 GitHub stars; MIT license; last pushed 2026-12-18. Counts drift over time.
- The skills target Qonto accounts specifically; they are not general accounting tools and many are France-specific (CA3, DGFIP axes, French legal codes).
- 37 of the 53 indexed listings fall below 80 installs; the tail includes several single-purpose community skills with few installs.
- Most skills are read-only, but a few (onboarding, transfer requests) act on the account; always confirm the action scope before running them.
- The README publishes skills under the MIT license and reviews every plugin before merge, but the sampled verdicts skew to Warn on Snyk.

## Related

- [Open Accountant Skills - Bookkeeping and Tax Setup](/hermes/skills/catalog/openaccountant-skills-setup)
- [Frappe Skills - ERP Development and Review](/hermes/skills/catalog/frappe-skills-setup)
- [Israeli Tax and Finance Skills - 50-Skill Setup](/hermes/skills/catalog/skills-il-tax-and-finance-setup)
- [WeChat Pay Skills - Chinese Payments Setup](/hermes/skills/catalog/wechatpay-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read the Qonto MCP capabilities page before wiring the server; "cannot move money" is the key boundary.
- Use `--skill veto` (or the skill name you want) to install one skill instead of the whole 53-skill marketplace.
- Prefer read-only skills first (counterparty-watch, tax-radar, sector-benchmark) and add write-capable ones only after you trust the MCP boundary.
- Pull updates with `/plugin marketplace update qonto` for the plugin path or `npx skills update` for the CLI path.
- Keep the OAuth model in mind: an agent never goes beyond your own Qonto role, so the account owner's permissions are the ceiling.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
