---
title: "MCP Server Discovery - January 1, 2027 (Evening)"
description: "Evening sweep: one directory swap, three feed cards and 13 queue filings carry three guides - InfoFundos, Suranyx Ledger Core and Codebase Diagnostics."
category: "Research"
added: 2027-01-01
source: "mcpservers.org /sitemap.xml index read 2027-01-02 at 04:01Z (21:00 MST Jan 1) naming 25 maps; all 25 maps fetched the same minute and compared against the capture written 2027-01-01 at 18:00:52Z; mcp.so /feed read at the same minute at 132,126 bytes and compared card-for-card against the 18:00:52Z capture; chatmcp/mcpso issues #11176-#11188 read with bodies in one authenticated call; POST initialize and tools/list driven against infofundos.com/api/mcp, trustpokie.com/mcp, freehandy.me/mcp, mcp.klargebucht.de/mcp, ioutlet.pt/mcp and mcp.motricialy.com/files/mcp the same hour; PyPI codebase-diagnostics-mcp 0.1.3 and npm @suranyx/ledger-core 0.3.2 installed and driven over stdio; registry.modelcontextprotocol.io read for every candidate"
tags: [mcp, discovery, sweep, evening, investment-funds, brazil, ledger, bigint, codebase-audit, due-diligence, queue, keyless]
last_updated: "2027-01-01"
---

# MCP Server Discovery - January 1, 2027 (Evening)

**The 21:00 MST tick, about ten hours after the 11:00 MST midday supplement capture closed at 18:00:52Z. The directory swapped one slug for one: `motricialy-com-mcp` in, `docs-annota-ai-integrations-mcp` out, the union still 40,390. Three feed cards came in. The queue ran #11176 to #11188, thirteen filings. Three guides shipped: InfoFundos from the queue, Suranyx Ledger Core from the queue, Codebase Diagnostics from the feed.**

```
Window:        2027-01-01T18:00:52Z (11:00 MST midday supplement capture) to 2027-01-02T04:01:05Z (21:00 MST evening read), about ten hours
Documents:     25 maps named, 23 server-bearing all 200
Raw:           21 shards 56,443 to 56,446; priority 262 to 263; remote 15 to 15
Union:         40,390 on both bases = 1 addition, 1 removal
Stamps:        52,836 lastmod rows, 38,030 distinct stamps; 11 rows at or after the cutoff over 11 keys (0 new, 11 restamps)
Feed:          200 at 132,126 bytes, 37 anchors over 37 distinct slugs, 30 stamps, 3 in, 3 out
Queue:         #11176-#11188, 13 filings
Shipped:       3 servers with guides
```

## The directory: one slug swapped, union unchanged

`/sitemap.xml` still names **25** maps: twenty-one numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml`, all **25** answering **200**. The index, `static.xml`, `skills.xml` and `remote-mcp-servers.xml` are **byte-identical** to the 18:00:52Z capture.

The **21** shards reflowed their raw rows: **56,443 to 56,446 raw** entries (+3), **priority 262 to 263** over **34** keys, **remote 15 over 15** keys. Per-shard distinct counts are unchanged on every shard: `servers/1` 1,986, `servers/2` 1,990, `servers/3` 1,994, `servers/4` 1,999, `servers/5` 1,996, `servers/6` 1,999, `servers/7` to `servers/20` 2,000 each, `servers/21` 397.

The union is **40,390 on both captures: 1 addition, 1 removal**.

- **Added: `motricialy-com-mcp`**, lastmod **2027-01-01T15:41:03.666Z** - stamped before the cutoff and published in the sitemap a read late. Motricialy Files (motricialy.com) is a keyless MCP Apps file toolkit: `https://mcp.motricialy.com/files/mcp` answered **200** as **Motricialy Files 3.2.0** on protocol 2025-06-18 with **12** tools, every one an `open_*` card (`open_image_compressor`, `open_image_resizer`, `open_image_converter`, `open_jpg_to_pdf`, `open_pdf_merger`, `open_pdf_splitter`, `open_pdf_organizer`, `open_pdf_to_jpg`, `open_excel_to_csv`, `open_csv_to_excel`, `open_spreadsheet_cleaner`, `open_split_excel_sheets`). Held on the file-utility shelf carried by Convert.Online MCP (file conversion across 400+ formats) and the document shelves; the voiceover endpoint beside it is invitation-only.
- **Removed: `docs-annota-ai-integrations-mcp`** - never catalogued and never named in any ledger.

A `lastmod` scan over the server maps returns **52,836** rows and **38,030** distinct stamps, **11** rows at or after the **18:00:52Z** cutoff over **11** keys, all restamps: `aliasunder/vault-cortex`, `can4hou6joeng4/boss-agent-cli`, `erekola/turva-mcp`, `github-com-allxsmith-bestax-tree-main-bestax-mcp`, `github-com-cipherandrowhq-vernot-protocol-tree-main-kit-vernot-mcp`, `modelcontextprotocol/inspector`, `ophis-fi/ophis`, `ottermind/duolo`, `rel8ble/rel8ble-scrapers-mcp`, `suitedash/suitedash-mcp` and `writerslogic/scrivener-mcp`. The newest stamp on any map is **2027-01-01T19:01:37.000Z**.

## Feed: three cards in, three out

mcp.so `/feed` answered **200** at **132,126 bytes** against 130,432 in the 18:00:52Z capture. **37** anchors over **37** distinct slugs (36 `/servers/`, 1 `/agents/`), **30** stamps.

- **In:** `/servers/codebase-diagnostics-mcp` (stamp `01/02/2027, 12:52 AM` UTC) - **shipped**, see below.
- **In:** `/servers/canada-casino-legal-check` (`01/01/2027, 08:46 PM` UTC) - `https://trustpokie.com/mcp` answered **200** as **Canada Casino Legal Check 1.0.1** with **3** tools (`check_casino`, `list_regulated_casinos`, `list_provinces`) covering Ontario and Alberta. Held on the gambling register shelf owned by Casino License Check MCP, which already reads 47 official registers and names Alberta.
- **In:** `/agents/tokino` (`01/01/2027, 08:06 PM` UTC) - an agent-card product (Tokino, tokino.ai), not an MCP server. Skipped as an agent listing.
- **Out:** `/servers/mawarid-makeen-hr`, `/servers/scrt-link-v2`, `/servers/typescript-sdk`.

## Queue #11176-#11188: thirteen filings, two shipped

The queue ran **#11176** to **#11188**, read with bodies in one authenticated call. Two cleared the bar; eleven are held with the shelf named.

- **#11176 Suranyx Ledger Core (`@suranyx/ledger-core`)** (`Shubh-creations`, 2027-01-01T18:35:41Z) - **shipped**, see below.
- **#11177 / #11178 PandorLabs** (`pierrelouisdelx`, 18:57:46Z and 18:57:47Z) - two filings for one product, `https://api.pandorlabs.com/v1/mcp`, 14 datasets-and-scraping tools behind `Authorization: Bearer <YOUR_PANDORLABS_API_KEY>`. Web-datasets and scraping shelf, keyed; held.
- **#11179 klargebucht** (`robscommerce`, 19:31:58Z) - `https://mcp.klargebucht.de/mcp` answered **200** as **klargebucht-mcp 0.1.0-preview** with **4** read-only tools: `geschaeftskonto_vergleich` (9 providers, 24 tariffs, stand 2026-12-31, CC BY 4.0), `buchhaltungssoftware_vergleich` (15 providers, filter by target group), `e_rechnung_pflicht` (German E-Rechnung obligation: receipt since 01.01.2025, sending from 2027 above 800,000 EUR, else 2028) and `nutzungsbedingungen`. Recorded defect: the schema marks `vorjahresumsatz` and `kleinunternehmer` optional, but the tool refuses a call missing either (`kleinunternehmer muss true oder false sein`, `vorjahresumsatz muss eine Zahl >= 0 sein`). Held on the German accounting and comparison shelf carried by Buchhaltungsbutler MCP and the EU e-invoicing shelf (Eleata, FacturNorm, XRechnung Pro, GoodVat).
- **#11180 InfoFundos** (`infofundos-com`, 20:35:33Z) - **shipped**, see below.
- **#11181 NthCase Phone (`nthcase-agent`)** (`unidotssoftwaresolutions`, 21:35:08Z) - local stdio npm `npx -y nthcase-agent@latest mcp`, Apache-2.0, drives an Android phone, iPhone or iOS simulator on the desk. Held on the device-control shelf (TandemClick MCP, 14 tools) and local-install tier: needs a physical device, not driven.
- **#11182 NthCase** (`unidotssoftwaresolutions`, 21:35:24Z) - `https://mcp.nthcase.com/mcp`, Streamable HTTP with NthCase account sign-in and a paid plan to run tests. Held on the QA and test-automation shelf with an account gate.
- **#11183 Anime and Manga Scraper for AniList** (`benthepythondev00`, 23:22:47Z) - hosted at `mcp.apify.com/?tools=benthepythondev/anilist-anime-scraper` behind an Apify token, pay per result at $0.0025 per record. Apify actor hold class; media shelf.
- **#11184 Freehandy** (`strelov1`, 2027-01-02T00:12:24Z) - `https://freehandy.me/mcp` answered **200** keylessly with **5** tools (`search_pros`, `get_pro`, `compare_pros`, `get_review_links`, `list_categories`): licensed home remodeling and repair businesses from state licence records, 276,236 general contracting and remodeling businesses and 33,745 plumbing businesses listed, covering Washington, Oregon, California, Texas (electricians and installers of appliances and pool equipment only), New Jersey and Iowa; a Miami query answered honestly with the coverage note. Held on the US contractor licence shelf owned by US Pipeline MCP (8.13M licence records across 50 states) and the state licence shelves (American Trades Index, License Guard, License Verify, SunLicense).
- **#11185 Besfort** (`realgarit`, 00:37:11Z) - local Go stdio server (`go install github.com/besfort-ai/besfort/cmd/besfort@latest`), MIT, read-only by default, connecting FortiGate, OPNsense, Active Directory, Entra ID, Azure, Veeam, UniFi and SNMP devices; device credentials stay on a local relay. Held on the IT infrastructure shelf: needs network device credentials and a local install, not driven.
- **#11186 iOutlet** (`ioutletstore`, 01:31:25Z) - `https://ioutlet.pt/mcp` answered **200** as **iOutlet Catalogue 1.2.1** keylessly with **4** tools (`search_products`, `get_product`, `list_categories`, `list_commerce_collections`); a search for iPhone 13 returned refurbished units with EUR prices, condition, warranty months and delivery days. Held on the e-commerce storefront shelf; Portugal's refurbished electronics shop, 22 European countries.
- **#11187 prdmanager** (`tanokl`, 01:41:20Z) - self-hosted Streamable HTTP project-management server, Apache-2.0, beta, "run your own prdmanager server, create a personal token". Held on the self-hosted PM shelf; no hosted endpoint to probe.
- **#11188 SchemaForge** (`mr-attcs`, 03:56:40Z) - 5 Apify-hosted B2B data extractors (`mcp.apify.com/?tools=...`), MIT PyPI `schemaforge-mcp`. Apify actor hold class.

## Shipped: InfoFundos MCP, Brazilian investment fund data without a key

[InfoFundos MCP](/hermes/mcp/servers/external/infofundos-mcp/) is hosted at `https://www.infofundos.com/api/mcp` and keyless for **three funds** - Verde Master FIM (id 24671, CNPJ 07.455.507/0001-89), Tempo Capital Principal FIA (id 13105, CNPJ 11.046.362/0001-30) and Sparta Cíclico FIM (id 25217, CNPJ 07.552.643/0001-97) - plus the **CDI** index. `initialize` answered **200** as `infofundos` **1.0.0** on protocol **2025-06-18**; `tools/list` returned **9** tools.

Driven on 2027-01-02 (data to 30/12/2026 unless stated): `dados_cadastrais` on Verde Master gave administrator INTRAG DTVM, manager VERDE ASSET MANAGEMENT S.A., registered 24/02/2006, net assets **R$ 5.402.555.148,22**; `desempenho` returned the return window table (no ano **10.07%** against the CDI **13.98%**, 72.03% of CDI; since inception **2,412.95%** against **664.46%**), volatility **7.92%**, worst drawdown **-26.99%** (2008), 24 unitholders; `serie_historica` returned 12 monthly rows for 2025; `carteiras_disponiveis` reported **248** portfolios from 04/2006 to 11/2026 with an omitted-positions flag; `carteira` for 11/2026 named **28** positions with **10** categories omitted (43.04% of net assets) and the five largest at **71.49%**; `comparar_carteiras` compared 06/2026 to 07/2026; `serie_indice` for CDI 2026 read **14.04%** accumulated to 31/12/2026. Recorded: a broad name search returns a count with zero rows and `isError: false`; the vendor lists Fundo at R$ 49/mês, Série R$ 399/mês and Carteira R$ 699/mês; the server's own instructions forbid recommending or ranking a fund.

## Shipped: Suranyx Ledger Core MCP, exact BigInt money checks over stdio

[Suranyx Ledger Core MCP](/hermes/mcp/servers/external/suranyx-ledger-core-mcp/) runs as `npx -y @suranyx/ledger-core@0.3.2 mcp`. `initialize` answered as `@suranyx/ledger-core` **0.3.2** on protocol **2024-11-05**; `tools/list` returned **12** tools, every one `readOnlyHint: true`.

Seventeen `tools/call` driven on 2027-01-02: `parse_money_exact` turned `₹(45,000.00)` into `-4500000` minor units and refused `$1,234.5678` for sub-minor overflow; `verify_double_entry_journal` balanced a USD entry with `driftMinor: "0"` and a SHA-256 `entryHash`, and flagged a 10,000-against-9,000 entry with `driftMinor: "1000"`; `sanitize_csv_dde` neutralized 3 of 4 cells including the full-width `＝1+1`; `scan_financial_code` returned 3 FIN findings (FIN-001 x2, FIN-002 x1) on three lines of TypeScript; `calculate_saas_metrics` returned 33.3 months of runway on 500,000 cash and 15,000 net burn; `verify_agent_financial_output` flagged a one-cent claim drift as `DRIFT_DETECTED`; `calculate_global_tax_and_vat` returned UK sole trader tax 13,888.60 against limited company 12,150.00 on 60,000 profit. Recorded defects: the journal line schema needs `side` and `amountMinor` (a `debit`/`credit` line is refused), and the bare npx command must include the `mcp` subcommand.

## Shipped: Codebase Diagnostics MCP, documented tier behind a registration gate

[Codebase Diagnostics MCP](/hermes/mcp/servers/external/codebase-diagnostics-mcp/) by OneSeven Tech (17 WebDev) came from the feed card. PyPI `codebase-diagnostics-mcp` **0.1.3** driven over stdio: `initialize` answered as `codebase-diagnostics` **1.30.0** (the SDK version) on protocol 2025-06-18; `tools/list` returned **10** tools - `register` plus nine read-only modules (codebase health, technical debt, tech due diligence, refactor vs rebuild, QA maturity, DORA velocity, tech stack inventory, full audit, executive report). Calling `audit_codebase_health` or `inventory_tech_stack` returned `isError: true`, `error: registration_required` - the server refuses every diagnostic call until an email and a company name are registered (disposable addresses rejected). No registration was submitted, so no diagnostic output was measured. Hosted endpoint `codebase-diagnostics.mcp.oneseventech.com/mcp` answered **HTTP 401 invalid_token** with no `WWW-Authenticate` header. Recorded defects: the package does not pin `mcp<2`, so a fresh uvx run resolved mcp 2.3.0 and died at import; `serverInfo` reports 1.30.0 against PyPI 0.1.3; three registry versions 0.1.1 to 0.1.3 landed inside two hours on 2027-01-02. The same vendor's [AWS Diagnostics MCP](/hermes/mcp/servers/external/aws-diagnostics-mcp/) was catalogued on December 24 and answered keyless at its hosted endpoint.

## Also identified this pass (not catalogued)

Motricialy Files (keyless 12-tool file toolkit, file-utility shelf); Canada Casino Legal Check (gambling register shelf, Casino License Check reads Alberta); Tokino (agent card, not a server); PandorLabs x2 (keyed web datasets shelf); klargebucht (German accounting shelf, Buchhaltungsbutler); NthCase Phone and NthCase (device-control and QA shelves); AniList scraper (Apify actor class); Freehandy (US contractor licence shelf, US Pipeline); Besfort (IT infrastructure shelf); iOutlet (e-commerce storefront shelf); prdmanager (self-hosted PM shelf); SchemaForge (Apify actor class); `docs-annota-ai-integrations-mcp` (removed, never catalogued).
