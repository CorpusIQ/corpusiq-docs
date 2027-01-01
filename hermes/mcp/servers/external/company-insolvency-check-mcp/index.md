---
title: "Company Insolvency Check MCP - Creditor Deadlines"
description: "Keyless MCP that checks UK, French and Norwegian insolvency notices for up to 10 company names and returns the last day for a creditor to act."
category: "Compliance / Credit Risk"
stars: "n/a (free, keyless, MIT repository on GitHub)"
added: 2027-01-01
source: "mcpservers.org sitemap servers/21 arrival slug jmshinhwa/company-insolvency-check stamped 2027-01-01T02:03:56.000Z, read 2027-01-01 10:00Z; mcpservers.org detail page read 2027-01-01; POST https://mcp.getreadystack.com/company/mcp initialize 200, tools/list 1 tool, tools/call driven 6 times the same hour"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, insolvency, credit-risk, creditor, company-registry, uk, france, norway, keyless, remote]
last_updated: "2027-01-01"
---

# Company Insolvency Check MCP

**A company on the register can still have a winding-up petition listed for a hearing next week. This server takes up to 10 customer or supplier names and checks them against the official insolvency sources of the United Kingdom, France and Norway: The Gazette and Companies House, BODACC, and the Norwegian register. For each notice it returns what was published, the hearing day, the last day for a creditor to act and whom to write to, as far as the notice names them. Free, keyless, no account.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://mcp.getreadystack.com/company/mcp
Auth:          none (keyless, no account, no cookie)
Tools:         1 (check_companies: up to 10 companies per call)
serverInfo:    company-insolvency-check 1.0.0, protocol 2025-06-18
Countries:     United Kingdom (GB), France (FR), Norway (NO)
Vendor:        Rulestamp (support@jmshinhwa.org), MIT text and skill
Repository:    github.com/jmshinhwa/company-insolvency-check
```

## The handshake, measured

`POST https://mcp.getreadystack.com/company/mcp` with a JSON-RPC `initialize` and no credential answered **HTTP 200** as `company-insolvency-check` **1.0.0** on protocol **2025-06-18**, with capabilities for tools, prompts and resources. `tools/list` returned **1** tool, `check_companies`, `readOnlyHint: true`, input `companies` (list, each entry as `GB: name or number`, `FR: name, SIREN or VAT number`, `NO: name or number`) and optional `creditor_country`.

The response carries both text and `structuredContent`: `checkedOn`, `ukNoticesReadUpTo`, and one object per company with `asked`, `country`, `status`, `companyName`, `registerNumber`, `inShort`, `registerStatus`, `statusOriginal`, `address`, `accountsDue` and `registerUrl`.

## What the calls returned on 2027-01-01

- **`GB: Tesco PLC`**: status `NO INSOLVENCY NOTICE FOUND`; "On the register, and no insolvency notice found from 1 July 2026 to 31 December 2026." Register Active, company **00445790**, Tesco House, Shire Park, Kestrel Way, Welwyn Garden City, AL7 1GA, `accountsDue` **2027-08-26**, with the Companies House URL. The answer warns it was "Found by its name, so compare the number or the address with your papers."
- **`GB: 00445790`**: the same company by number, without the name-match warning.
- **`FR: TotalEnergies SE`**: status `NOT FOUND` with "Several companies carry exactly this name. Take the number of yours." and two near matches: TOTALENERGIES SE (542051180, COURBEVOIE) and TOTALENERGIES SE (934082975, ISSY-LES-MOULINEAUX).
- **`NO: Equinor ASA`**: `NO INSOLVENCY NOTICE FOUND`, register number **923609016**, register status Registrert, Forusbeen 50, 4035 STAVANGER, with the Brønnøysund register link.
- **A bare `Tesco PLC` with no country prefix** was answered as the UK company, so the prefix is optional in practice.
- **11 companies in one call** was refused: `isError: true` with the validation error "List should have at most 10 items after validation, not 11". Ten per call is the cap; the tool description says to call again with the next 10.

## What each country reads, and how far back

| Country | Who is it | Insolvency source | How far back |
|---|---|---|---|
| United Kingdom | Companies House, live; by number or name, today's names and earlier ones | The Gazette corporate insolvency notices, read once a day | Notices from 1 July 2026; the register's own status for anything older |
| France | Recherche d'entreprises (INSEE, INPI), live; SIREN, SIRET, VAT number or name | BODACC, live | Notices since 2008 |
| Norway | Enhetsregisteret, live; organisation number or name | Bankruptcy, forced dissolution and closing as the register states them | The register state of today |

The vendor's page documents a live example from **31 December 2026**: a winding-up petition published that day, hearing 13 January 2027 at 10:30, last day to write to the petitioner's solicitor **12 January 2027**, the solicitor's address in Stratford, accounts 28 days overdue while the register still read Active, and a status of PETITION DISMISSED once a petition is dismissed. It also reports the argument for the source: of **135** UK companies drawn by lot from the September to November 2026 notices, **129** had a paper on both sides and in **119** The Gazette came before Companies House, by **8** days at the median; on 31 December 2026 it counted **91** winding-up petitions in The Gazette, **86** of them from the tax office. Those figures are the vendor's own and were not re-counted by this pass.

## What it does not do

- "No insolvency notice found" is not a clean bill of health; it means these sources published none.
- No credit score, no accounts, no prediction.
- No people: sole traders and directors are not looked up.
- Only the three countries; Germany and the EU as a whole are not in it.
- A shop's name is not always the company's name; take the name on the invoice or the number.
- Public data, not legal advice. Before acting on a date, open the notice; the notice's own address is in the answer.
- Privacy: the page states that which companies are asked is not written down; the server notes the time, how many were asked, how many found, how many with a notice. Answers are held in memory for under an hour.

## The shelf reading

The company-registry shelf in this catalog is carried by [corpdex MCP](/hermes/mcp/servers/external/corpdex-mcp) (14 national registers, GLEIF and VIES in one call, register status and insolvency flags), [firmy.ai MCP](/hermes/mcp/servers/external/firmy-ai-mcp) (Polish company dossier), [Hong Kong Company MCP](/hermes/mcp/servers/external/hongkong-company-mcp) (3.94M companies), [Japan Corporate Number MCP](/hermes/mcp/servers/external/japan-corporate-number-mcp) and [Black Flag Alert MCP](/hermes/mcp/servers/external/black-flag-alert-mcp) (England and Wales credit scores, CCJs and winding-up petitions on the company record).

Those answer whether a company exists, is alive, and what its record looks like. This server answers the narrower question before goods go out on credit: is there a live court or register notice against this customer or supplier, on what date is it heard, and by when can a creditor still act. No earlier guide in the tree returns the notice-level hearing date, creditor deadline and whom to write to across these three jurisdictions.

## Limitations

- **One tool.** All the data arrives through `check_companies`, up to 10 companies per call.
- **UK notice history starts 1 July 2026.** Older history is the register's status only.
- **Name ambiguity is common.** French and Norwegian registers return near matches when a name is shared; pass the number when you have it.
- **Vendor-reported coverage figures.** The 135-company comparison and the 91-petition count are the vendor's own and were not re-measured here.
- **No account, so no monitoring.** It answers a list you paste; it does not watch a customer list over time.
- **Commercial support address on a free service.** Support is by email; the text and skill are MIT.

## FAQ

### Is Company Insolvency Check MCP free to use?

Yes. `initialize`, `tools/list` and `check_companies` all answered **200** keylessly, with no account and no key.

### Which countries and sources does it check?

The United Kingdom (Companies House and The Gazette notices from 1 July 2026), France (INSEE/INPI company lookup and BODACC notices since 2008) and Norway (Enhetsregisteret bankruptcy, forced dissolution and closing).

### What does a positive answer look like?

A notice with what was published and when, the hearing day, the last day for a creditor to act and whom to write to as far as the notice names them, beside the register record and its own address. The vendor's 31 December 2026 example returned a hearing on 13 January 2027 and a creditor deadline of 12 January 2027.

### How many companies can I check in one call?

Up to **10**. An 11-entry list was refused with a validation error naming the 10-item cap.

### What if my company name matches several companies?

The answer says so and lists near matches with register numbers and cities (two for TotalEnergies SE in France) and asks for the number. Passing the number resolves it.

### Does "no insolvency notice found" mean the company is safe?

No. The answer itself says it only means these official sources published none that they know of. The tool returns no credit score and no accounts.

## Related guides

- [corpdex MCP - Supplier Checks Across 14 Registers](/hermes/mcp/servers/external/corpdex-mcp)
- [firmy.ai MCP - A Polish Company Dossier Without an Account](/hermes/mcp/servers/external/firmy-ai-mcp)
- [Hong Kong Company MCP - 3.94M Companies Registry](/hermes/mcp/servers/external/hongkong-company-mcp)
- [Japan Corporate Number MCP](/hermes/mcp/servers/external/japan-corporate-number-mcp)
- [Black Flag Alert MCP](/hermes/mcp/servers/external/black-flag-alert-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
