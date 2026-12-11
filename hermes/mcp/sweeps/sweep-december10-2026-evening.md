---
title: "MCP Server Discovery - December 10, 2026 (Evening)"
description: "A directory flat by key for ten hours and a queue that carried four guides: employer costs, Brazilian invoicing, a Russian registry and FDA device reports."
category: "Research"
added: 2026-12-10
source: "mcpservers.org /sitemap.xml and its seventeen server-bearing maps read 2026-12-11 at 04:15Z and diffed against the 28,777-line canonical on disk written at 18:00Z on 2026-12-10; mcp.so /feed read 2026-12-11 at 04:05Z at 157,642 bytes and parsed against the 18:00Z card set; chatmcp/mcpso issues #9453-#9503 read 2026-12-11 at 04:10Z in one authenticated call; POST initialize, tools/list and twenty-seven tools/call requests on https://mcp.biziq.ru/?lang=en, https://notas.dev/mcp and https://besteor.co/api/mcp, plus the OAuth discovery documents on https://mdrledger.com, read between 04:05Z and 06:00Z"
tags: [mcp, discovery, sweep, evening, employer-of-record, e-invoicing, brazil, russia, medical-devices, compliance, keyless, directory-flat]
last_updated: "2026-12-10"
---

# MCP Server Discovery - December 10, 2026 (Evening)

**The directory added nothing for the fifth pass running, the feed carried one card, and the queue carried all four guides: the cost of employing a person in 139 countries, the Brazilian service-invoice lookup, the Russian company register and the FDA device adverse-event record.**

```text
Window:     2026-12-10T18:00Z to 2026-12-11T04:15Z, about ten hours
Canonical:  17 server-bearing maps, all 200
Raw:        43,343 <loc> across the seventeen against 43,351, -8
Union:      28,776 keys on both sides, 0 additions and 0 removals
Stamps:     1,004 lastmod rows at or after the cutoff, 523 distinct keys, all already held
Feed:       200 at 157,642 bytes, 37 anchors over 37 distinct slugs, 30 stamps, 1 above the cutoff
Queue:      #9453-#9503, 51 filings
Shipped:    4 servers with guides
```

This pass fired on the **21:00 MST** tick as the evening sweep. The **11:00 MST** midday supplement closed its capture at **18:00Z** and shipped Basko and CaibaoCT, so this pass owns the ten hours after that capture rather than a shorter slice.

## The directory: zero keys in ten hours

All **17** documents named by `/sitemap.xml` answered **200**: fifteen numbered shards, `priority-servers.xml` (250 raw, 34 keys) and `remote-mcp-servers.xml` (15 raw, 1 key). `skills.xml` was fetched and excluded, because it carries 13,124 skill slugs that are not server pages - the union below is built on the seventeen.

| Map | Raw | Distinct (locale-stripped) |
|---|---|---|
| servers/1 | 4,166 | 1,987 |
| servers/2 | 2,482 | 1,990 |
| servers/3 | 2,893 | 1,994 |
| servers/4 | 3,183 | 1,999 |
| servers/5 | 3,305 | 1,996 |
| servers/6 | 2,890 | 1,999 |
| servers/7 | 5,848 | 2,000 |
| servers/8 | 2,675 | 2,000 |
| servers/9 | 2,601 | 2,000 |
| servers/10 | 2,542 | 2,000 |
| servers/11 | 2,516 | 2,000 |
| servers/12 | 2,378 | 2,000 |
| servers/13 | 2,396 | 2,000 |
| servers/14 | 2,426 | 2,000 |
| servers/15 | 777 | 777 |

The raw total is **43,343** against **43,351** at the 18:00Z capture, a fall of **8** rows that changes no membership. The locale-stripped key set is **28,776 on both sides: 0 additions and 0 removals.** The apparent movement on the first read was entirely `%23` fragment forms - four entries stored as `.../servers/owner/repo%23section` in the baseline and served as the bare page tonight - so the diff was normalised on both sides before it was read, and the three slug-like additions it produced (`ahmedkhaleel2004/gitdiagram`, `ai-shopping-feeds/ai-shopping-feeds-mcp`, `podop29/shotpipe-mcp`) are the same products under their page address.

**1,004** `lastmod` rows sit at or after the cutoff and collapse to **523** distinct keys, every one already held; the newest stamp is **2026-12-11T03:11:24Z** on `github-com-heyo-computer-hws-tree-main-mcp`, a repository-tree documentation route. A restamp wave of 523 keys with zero arrivals is the fifth flat pass in a row, and the per-map distinct counts are again the stable measure rather than the raw total.

## The feed: one card in ten hours

`mcp.so /feed` answered **200** at **157,642 bytes** with **37** server anchors over **37** distinct slugs and **30** paired stamps. Exactly one card sits above the cutoff: `segmara-sec-edgar-live-ipo-mcp-c0fcf9` at **23:17Z**, an EDGAR-derived live-IPO screen, held because the SEC filing shelf is already carried by [Edgrapi](/hermes/mcp/servers/external/edgrapi-mcp/), Clarifo and Earningsprism, and because the slug has not been resolved to a named product yet.

## The queue carried everything

The chatmcp/mcpso queue held **51** filings, **#9453** through **#9503**, read with bodies in one authenticated call. Four of them were worth a guide, all filed inside the window.

- [BestEOR MCP - Employer Costs in 139 Countries](/hermes/mcp/servers/external/besteor-eor-data-mcp/) - **the true cost of employing one person in a country, decomposed into salary, statutory employer contributions, the leave the law requires and the intermediary fee, with a source link behind each figure.** **7** tools over **93** employer-of-record providers and **139** countries, keyless. Measured: `list_eor_providers` with published prices matched **56** of 93 and returned Native Teams at **$99** a month over **95+** owned-entity countries and RecruitGo at **$99** or **15%** of payroll, fee table last verified **2026-11-24**; `get_country_employment_costs` on Portugal returned **23.75%** Social Security with no ceiling, 13th and 14th month salaries, minimum wage **€920** paid 14 times, **22** working days of leave, sick pay **55-75%** from day four and maternity at **120** days, each sourced to PwC, DGERT or Diário da República; `estimate_eor_cost` on **$60,000** for **2** people returned **$74,250** per employee a year and **$148,500** for the team, with the note that no EOR fee is included and that it is not a payroll quote; `compare_entity_vs_eor` on Portugal priced EOR at **$14,328** against a local company at **$49,500** over three years, recommending EOR with a break-even headcount of **7** and quoting the **€360** registration fee and the sub-hour incorporation time. Client requirement recorded: a plain HTTP client answers **429** `{"error":{"code":"challenge"}}` and a browser fetch answers **200**, so the endpoint needs a browser-capable runtime.
- [notas.dev MCP - Brazil NFS-e Invoicing for Agents](/hermes/mcp/servers/external/notas-dev-nfse-mcp/) - **the Brazilian service invoice before a single note is written: the LC 116 service item, its NBS and IBS/CBS mapping, and which of 5,571 municipalities issues through the national emitter or its own system.** **23** tools, **4** of them keyless (`buscar_servicos`, `consultar_municipio`, `informacoes`, `consultar_documentacao`), the other 19 behind an A1 certificate or OAuth. Measured: `informacoes` states **R$ 0.10** per authorised note with no monthly fee and no charge for rejections or previews; `buscar_servicos` on *desenvolvimento de sistemas* returned LC 116 item **01.01** and item **17.06** returned NBS **114061100**, **114061200**, **114061900** and **114070000** with the Anexo VIII v1.01.00 source and the warning that the mapping is a correlation, not a permission list; `consultar_municipio` returned São Paulo **3550308** and Belo Horizonte **3106200** on the national emitter, and Campinas **3509502** on its own **ISSCampinas** system with the ME and EPP rule from **Resolução CGSN nº 191/2026** effective **01/11/2026**, all from the Receita Federal panel stamped **2026-12-10T14:08:07Z**. `emitir_nota` does not emit: it returns a preview and a confirmation token, and the server's own instructions say so.
- [BizIQ MCP - Russian Company Registry for Agents](/hermes/mcp/servers/external/biziq-mcp/) - **a Russian counterparty checked before the payment: the EGRUL register card, officers, founders, enforcement proceedings, licences and patents, and a deterministic risk grade with its signals listed.** **35** tools, keyless, protocol **2024-11-05**, claiming canonical `biziq.ru` citation URLs with no tracking parameters. Measured: `biz_search` on Газпром returned **15** companies and the first hit at OGRN **1027700070518**, INN **7736050003**; `biz_find_company` returned ПАО "ГАЗПРОМ", KPP **781401001**, active, registered **2002-08-02**, OKVED **46.71**; `biz_counterparty_risk` returned level **yellow**, score **1**, one **FSSP** enforcement signal for **RUB 599 thousand**, with account blocks **clear** at **2026-12-11T05:46:01+03:00**; `biz_recent_mna` returned a **2026-01-12** transfer where Яндекс acquired DIKIDI, target revenue **RUB 680,894,000**, confidence **90**; `biz_finances` returned an honest empty (`years: []`) beside a **749**-company OKVED **46.71** benchmark for fiscal year 2025. Three per-tool argument refusals recorded, and the tool descriptions state their own unsupported paths.
- [MDR Ledger MCP - FDA Device Adverse Events](/hermes/mcp/servers/external/mdr-ledger-mcp/) - **post-market surveillance of medical devices: adverse-event reports by product code, problem code and period, grouped for triage and reachable as records.** **6** read-only tools over FDA MAUDE, documented tier. Measured: `initialize` answered **401** with a complete `WWW-Authenticate: Bearer resource_metadata="https://mdrledger.com/.well-known/oauth-protected-resource/mcp", scope="mdr-ledger:read"`; the protected-resource document answers **200** at both the bare and the `/mcp` spelling with one read scope; the authorization-server metadata answers **200** with dynamic registration, **authorization_code** and **refresh_token** grants and **S256** only. Nothing was driven, because the free tier needs an email sign-in, and the entry says so.

## Held, with the class or gate named

- **cron-mcp**, **lastping** and **unit-mail** (the `unitwakes` trio) on the cron and inbox shelf already carried by [Cron Doctor](/hermes/mcp/servers/external/cron-doctor-mcp/), Cronitor and Watchcron.
- **KYBGate** (`#9492`) on the KYB shelf carried by GOFACT, Sanctions Screening, Japan Corporate Number and Korea Business Verify.
- **JPVerify** (`#9483`) on the same shelf, as a third Japanese register check beside Japan Corporate Number.
- **Krelve Studio** six-server suite (`#9498`) and **Steadyline Data** (`#9495`) on the Apify-actor class.
- **BeatAPI** five-filing fleet (`#9499`-`#9502`) on media generation.
- **ShopGEO** (`#9477`) and **AdSignal** (`#9476`) on the saturated AI-visibility and ad-intelligence shelves.
- **Cutline Drops** (`#9496`) on the clipping and view-verification shelf carried by ClipKit, InstantClips and TransClipper.
- **Mirabase** (`#9497`) on agent memory; **skills-hub** (`#9488`) on the skills-registry shelf carried by Silicon Cafe; **Piperace** (`#9469`) and **RenderPress** (`#9491`) on local developer tooling.
- **Agent Bazaar** (`#9503`), **Homekynd** (`#9489`), **Matter Mail** (`#9493`), **StatementPro** (`#9470`), **MyDrops** (`#9494`), **TripStow** (`#9464`), **Lorea** (`#9458`), **Factiii** (`#9461`), **anypush** (`#9453`), **L3NZO-NEXUS** (`#9454`), **BotKelp** (`#9460`), **CleanNoise** (`#9459`), **Tuskway** (`#9455`), **Revyl** (`#9487`), **Casa × Truth** (`#9486`), **BestPrintOnDemand** (`#9485`), **Boxline IBKR** (`#9484`), **myjunto** (`#9482`), **Zabbix** (`#9481`), **AceRDP** (`#9480`), **Kiko** (`#9479`), **Letruno** (`#9478`), **Phishnoo** (`#9475`), **DriftWest** (`#9462`-`#9463`) and **ABOVO** (`#9472`) on their recorded verticals - app-bound, consumer, media, or behind a credential that would have to be bought to judge them.
- **segmara SEC-EDGAR live IPO** (the one feed card) on the SEC filing shelf.

## Listings re-measured

Nothing new on the directory side: both CorpusIQ slugs remain inside `servers/5.xml` in this capture, and the last direct measurement of the detail routes (403 by edge policy) and of the mcp.so, Glama and registry surfaces was taken by the December 9 evening pass and is not re-asserted here as fresh.

## Counts

Guide tree **1,559** directories before this pass; external catalog Markdown and the full guide set move by these four files. Canonical: **43,343** raw against 43,351, **28,776** keys on both sides, **0** additions and **0** removals, **523** restamped keys. Feed: **37** anchors, **30** stamps, **1** card above the cutoff. Queue: **51** filings, **4** shipped, the remainder held with the shelf named.
