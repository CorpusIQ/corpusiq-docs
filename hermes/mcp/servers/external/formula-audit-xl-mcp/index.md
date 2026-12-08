---
title: "Formula Audit XL MCP - Excel Formula Risk Audit"
description: "Audit an Excel workbook for circular references, external links, hardcoded values, inconsistent formulas and broken names, from formulas or a .xlsx."
category: "Finance"
stars: "n/a (hosted vendor endpoint, no account and no key)"
added: 2026-12-08
source: "chatmcp/mcpso issue #9201 (December 8, 2026 midday sweep); POST initialize, tools/list and three tools/call requests on https://formulaaudit.com/mcp read 2026-12-08 at 17:12Z plus a hand-built 1,667-byte .xlsx audited through audit_workbook; registry record com.formulaudit/formula-audit-xl; vendor page https://formulaaudit.com"
relevance: "★★★"
tags: [mcp, discovery, sweep, midday, excel, spreadsheet, financial-modeling, audit, formulas, finance, keyless, remote-mcp]
last_updated: "2026-12-08"
---

# Formula Audit XL

**The check nobody runs before a model goes to the board: is every formula in this workbook shaped the way its neighbours are shaped.** Three keyless tools read an Excel file as stored and report circular references, links to other workbooks, hardcoded numbers, overtyped cells in a run of formulas, broken defined names and unused names, each with the exact cell.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://formulaaudit.com/mcp
Auth:          none (public, read-only)
Tools:         3 (audit_workbook, audit_formulas, list_checks)
Protocol:      2025-06-18, capabilities: tools
Registry:      com.formulaudit/formula-audit-xl
Limits:        .xlsx or .xlsm up to 5 MB; 50,000 cells on the inline path
```

## The handshake, measured

`initialize` with no credential answered **200** as `formula-audit-xl` version **1.0.0**, title **Formula Audit XL**, with `websiteUrl` on the vendor domain and `tools` as the only capability. The `instructions` string states the six checks and the two input shapes, and `list_checks` returns the same six with the reason each one matters.

| Tool | Arguments | What it returns |
|---|---|---|
| `audit_workbook` | `file_base64` (required, standard or URL-safe, `data:` prefix accepted), `file_name` | the full report for a .xlsx or .xlsm |
| `audit_formulas` | `cells` (required, up to 50,000), `defined_names`, `file_name` | the same checks over cells supplied as data |
| `list_checks` | none | the six checks, what each flags and why |

Each entry in `cells` needs `sheet` plus `address` in A1 form, then either `formula` or `value`. That schema is worth reading once: the first two attempts were refused with "Every cell needs a sheet name of 1 to 31 characters" and then "Every cell needs an A1 address string", which is the tool naming the field it wanted rather than failing silently.

## Two audits, and the finding each one carried

**A 13-cell model, audited inline: 9 findings in 5 checks.** `audit_formulas` on a small P&L with three revenue rows returned:

| Check | Count | What it flagged |
|---|---|---|
| Circular references | 1 | `P&L!G5 -> P&L!G6`, two cells that depend on each other in a loop |
| External links | 1 | `[Budget.xlsx]`, used at `P&L!F5` |
| Hardcoded values | 4 | `0.2` typed inside `=B5*0.2`, `=B6*0.2` and `=B7*0.2`, plus a typed `900` at `D6` in a column of formulas |
| Inconsistent formulas | 0 | none: the overtyped cell was reported as a hardcoded value instead |
| Broken named ranges | 1 | `BrokenTotal = #REF!`, the range it pointed at was deleted |
| Unused named ranges | 2 | `TaxRate` and `OldRange`, which no formula and no other name uses |

The `D6` finding is the one a person rarely finds by eye: "Typed value in a column of formulas. Next to D5: =B5-C5". A number pasted over a formula stops calculating, and the report says which neighbour it should have matched.

**A real .xlsx, audited from bytes: 7 findings in 4 checks.** `audit_workbook` on a hand-built **1,667-byte** workbook (one sheet, 11 non-empty cells, 6 formulas) returned the same report shape: external link at `P&L!F5`, rendered as `[1]` because the file carries an indexed link rather than a stored filename, four hardcoded values, `BrokenTotal = #REF!` and one unused name. Same engine, same locations, different input path.

## Why this matters for operators

A spreadsheet reaches a decision because someone trusts the cells that feed it. The failure modes here are the ones that survive review: a formula with a rate typed into it, a column where one cell was pasted over, a link to a file the reader does not have.

- **Findings arrive as cell addresses.** "P&L!C5 contains 0.2" is actionable; "the model has hardcoded assumptions" is not.
- **The six checks are declared before they run.** `list_checks` returns what each one flags and why it matters, so the audit's scope is visible instead of implied.
- **Both input paths exist for a reason.** A file goes in when the workbook exists; cells go in when an agent is about to write one.
- **It states what it does not do.** The report's own note says it reads formulas as stored, does not calculate the workbook, run macros or refresh queries.

## Limits recorded

- **It reads, it does not compute.** A formula's result is never evaluated, so a wrong formula that is internally consistent passes. The vendor's in-Excel add-in is the product for that side.
- **Inline audit is capped at 50,000 cells and files at 5 MB**, which covers a small model and not a full consolidation.
- **A defined name counts as unused** when no formula references it, which flags genuine leftovers and intentional placeholders alike.
- **`.xlsx` and `.xlsm` only.** No `.xls`, no Google Sheets, no CSV.
- **Read only, no account, nothing stored beyond the request.** Three tools is the whole surface.

## FAQ

### Does Formula Audit XL MCP need an account or a key?

No. `initialize`, `tools/list`, `list_checks` and both audit paths answered without a credential on 2026-12-08, and the file path took a base64 workbook directly.

### Does it find wrong numbers, or only wrong shapes?

Wrong shapes. Every check is structural: loops, links, typed constants, cells that break a run, names that are broken or unused. A formula that is shaped correctly and computes the wrong thing is out of scope and the report says so.

### How do I pass cells instead of a file?

`cells` is an array of objects with `sheet`, `address` (A1 form) and either `formula` or `value`, plus an optional `defined_names` array of `{name, refers_to}`. The tool names the missing field if one is left out.

### Is the output usable in a review?

Yes. Every finding carries a location string in `Sheet!Cell` form with a one-line explanation, and the summary counts per check come first, so a reviewer sees the six-line verdict before the detail.

## See Also

- [DataMask MCP - Postgres PII Masking Plan for Agents](/hermes/mcp/servers/external/datamask-mcp/) - the same review-before-you-copy instinct applied to a database schema
- [tenderkit - Polish Procurement Awards With Prices](/hermes/mcp/servers/external/tenderkit/) - the procurement figures a model like this usually feeds
