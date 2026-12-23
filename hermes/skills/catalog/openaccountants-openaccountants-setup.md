---
title: "OpenAccountants - Law-Cited Tax Skills Setup"
description: "openaccountants/openaccountants: 0.8K combined installs across 95 listings; tax skills for 190+ countries with every figure cited to the law."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/openaccountants-openaccountants-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "tax", "accounting", "compliance"]
---

# OpenAccountants - Setup Guide

**Source:** [openaccountants/openaccountants](https://www.skills.sh/openaccountants/openaccountants) via skills.sh - 0.8K combined installs across 95 indexed listings; first seen Dec 23, 2026 (morning sweep)
**GitHub:** 574 stars, AGPL-3.0 license (skill content under a separate OpenAccountants Guide License), `main` branch, last pushed 2026-12-23, skills under `agent-skills/<name>/SKILL.md`, `plugins/openaccountants/skills/` and per-jurisdiction `skills/` with generated `packages/`, 27,704 files.
**Category:** Tax skills / legal-cited accounting for AI
**Quality Tier:** 🟠 Orange. 20 of 95 sampled skills, 3 scanners each: 47 Pass, 12 Warn, 1 Fail.

openaccountants/openaccountants is a large, law-cited tax skill library: skills for 190+ countries and states, each written from the official law and the tax authority's own pages, with every rate, threshold and deadline linked to its source. Accountants write and approve the skills, and the approval name is shown through the OpenAccountants plugin (MCP) and website rather than in the repository.

The library is distributed as an MCP connector and as per-jurisdiction folders. The install index on skills.sh is a small slice of the catalogue: the top listings cluster around Brazilian, German, Spanish, Italian and Mexican tax workflows, with country-specific skills (br-simples-nacional, mx-cfdi, italy-einvoice) and cross-cutting workflow bases.

## Installation

The README's primary install is an MCP connector URL, not a skills command. Add this address to Claude, ChatGPT, Cursor, Windsurf or any AI that takes a connector:

```
https://www.openaccountants.com/api/mcp
```

Guided setup is at openaccountants.com/connect. For self-hosting, the README points to the Python MCP server under `mcp/`, or you can download a jurisdiction folder from `packages/` and upload the files manually (`index.json` is the machine-readable inventory). The README carries no `npx skills add` command; the skills.sh listing command is:

```bash
npx skills add openaccountants/openaccountants
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| classifying-tax-transactions | 31 | Indexed listing with no matching SKILL.md or description in the repository or current tree. |
| tax-workflow-base | 30 | Indexed listing with no matching SKILL.md or description in the repository or current tree. |
| brazil-einvoice | 23 | Prepare and review Brazilian electronic invoice (NF-e, NFC-e, NFS-e) working papers for 2026. |
| br-simples-nacional | 23 | Establish Simples Nacional/SIMEI eligibility and calculate calendar-2026 DAS for Brazilian small business. |
| brazil-vat | 21 | Review Brazilian federal consumption taxes (PIS/Cofins and the CBS/IBS reform) for 2026. |
| es-vat-return | 17 | Calculate ordinary Spanish IVA for 2026 and reconcile the Modelo 303 return. |
| germany-bookkeeping | 16 | German bookkeeping, chart of accounts (SKR03/SKR04) and financial statements. |
| br-indirect-tax | 15 | Classify and compute Brazilian ICMS, ISS and IPI for a 2026 domestic operation. |
| spain-einvoice | 13 | Spanish e-invoicing: Facturae, Veri*factu, SII and FACe compliance. |
| de-employee-income-tax | 13 | Germany income tax for employees (Anlage N) for 2026. |
| de-capital-gains | 13 | German tax on private investment income and gains (Abgeltungsteuer) for 2026. |
| spain-bookkeeping | 12 | Spanish bookkeeping, Plan General de Contabilidad (PGC) and financial statements. |
| germany-vat-return | 12 | Prepare a German 2026 advance VAT return (Umsatzsteuer-Voranmeldung). |
| germany-tax-optimization | 12 | Legal strategies to minimize income tax for self-employed individuals in Germany. |
| mx-cfdi | 11 | Mexican CFDI electronic invoicing (CFDI 4.0, PAC certification, SAT obligations). |
| italy-einvoice | 11 | Italian e-invoicing: FatturaPA, SDI, Codice Destinatario and archiving. |

The remaining 79 indexed listings range from 5 to 10 installs.

## Why This Matters for Hermes Agents

Tax answers are only as good as the numbers in them, and this library's core mechanic is that every figure sits in a row linked to the official page it came from, so it can be opened and checked by anyone. On every pull request, a figure check looks each number up on its linked source and blocks the merge if it is not there, and every skill's worked examples are recomputed automatically. That is a citation discipline a Hermes agent can adopt directly for its own compliance-adjacent output.

The country coverage is the other point of value: instead of an agent answering a Brazil VAT or German employee tax question from memory, it loads the jurisdiction-specific skill that names the current rates, thresholds, deadlines and forms (PGDAS-D, Modelo 303, Anlage N, CFDI 4.0). The README is explicit that skills are general reference, not advice, and that a qualified professional should review outputs before filing or payment.

## Usage

| You say | What happens |
|---|---|
| "Do I owe Brazilian DAS this year?" | br-simples-nacional computes Simples Nacional eligibility and the 2026 DAS. |
| "Prepare my Spanish VAT return" | es-vat-return calculates IVA and reconciles the Modelo 303 to invoices and registers. |
| "Classify this Brazilian invoice" | brazil-einvoice or br-indirect-tax handles NF-e/NFS-e and ICMS/ISS/IPI. |
| "Explain my German capital gains tax" | de-capital-gains covers Abgeltungsteuer, allowances and loss pots. |
| "What is Veri*factu?" | spain-einvoice explains the Spanish anti-fraud e-invoicing rules. |
| "Set up Italian e-invoicing" | italy-einvoice covers FatturaPA, SDI and Codice Destinatario. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/openaccountants/openaccountants/main/agent-skills/brazil-vat/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/openaccountants/openaccountants/main/agent-skills/br-indirect-tax/SKILL.md | head -12
```

After installing, confirm the jurisdiction folders you need exist under `agent-skills/` (or `packages/` for the manual upload path) and read each SKILL.md frontmatter `description` to confirm the trigger scenario.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| classifying-tax-transactions | Pass | Pass | Pass |
| tax-workflow-base | Pass | Pass | Pass |
| brazil-einvoice | Pass | Pass | Pass |
| br-simples-nacional | Pass | Pass | Warn |
| brazil-vat | Pass | Pass | Warn |
| es-vat-return | Pass | Pass | Fail |
| germany-bookkeeping | Pass | Pass | Warn |
| br-indirect-tax | Pass | Pass | Pass |
| spain-einvoice | Pass | Pass | Warn |
| de-employee-income-tax | Pass | Pass | Warn |
| de-capital-gains | Pass | Pass | Pass |
| spain-bookkeeping | Pass | Pass | Pass |
| germany-vat-return | Pass | Pass | Warn |
| germany-tax-optimization | Pass | Pass | Warn |
| mx-cfdi | Pass | Pass | Warn |
| italy-einvoice | Pass | Pass | Warn |
| es-estimated-tax | Pass | Pass | Warn |
| es-corporate-tax | Pass | Pass | Warn |
| es-autonomous-worker | Pass | Pass | Pass |
| brazil-payroll | Pass | Pass | Warn |

The sample covers 20 of 95 indexed listings. One listing carries a Snyk Fail (es-vat-return) and twelve carry a Warn; everything else passes. These are citation-and-workflow skills, so the flagged risk is low, but re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 775 combined installs across 95 indexed listings; 574 GitHub stars; AGPL-3.0 license; last pushed 2026-12-23. Counts drift over time.
- The top two indexed listings (classifying-tax-transactions, tax-workflow-base) carry install counts but have no matching SKILL.md or description in the repository or current tree; treat them as index-level entries pending review.
- The license is split: code (mcp/, scripts/, tools/, calculators/) is AGPL-3.0-only, while skill content is under a separate OpenAccountants Guide License (see LICENSING.md); the snapshot field above reflects the repository-level AGPL-3.0.
- Skills are general reference, not advice: they may be incomplete, outdated, or wrong for your facts, and the README directs a qualified professional to review outputs before filing, payment or action.
- Accountant approval names are shown only through the plugin and website, not in the repository, so the repo itself does not tell you which exact skill text a named accountant approved.
- The repository is very large (27,704 files across jurisdictions and generated bundles), so a plain `npx skills add` pulls a catalogue rather than a focused set.

## Related

- [AGI Pro Trading Skills - 68 Quant and DeFi Skills](/hermes/skills/catalog/agiprolabs-trading-skills-setup)
- [ARIS Skills - Autonomous ML Research Setup](/hermes/skills/catalog/auto-claude-code-research-in-sleep-setup)
- [ngrok Agent Skills - Tunnels, Traffic and Webhooks](/hermes/skills/catalog/ngrok-skills-setup)
- [Open Accountant Skills - Bookkeeping and Tax Setup](/hermes/skills/catalog/openaccountant-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer the MCP connector URL for the current, accountant-approved version; the repo is the source that the plugin serves.
- Grab only the jurisdiction folders you need from `packages/` rather than cloning the whole 27,704-file tree.
- Treat every answer as a working paper: follow the skill's source links to the official page before relying on a figure.
- Watch the license split if you redistribute: code is AGPL-3.0, skill content is under the OpenAccountants Guide License.
- Re-run the figure check mentally on any number you act on; the repo's own CI blocks figures that are not on their linked source.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
