---
title: "MCP Server Discovery - December 28, 2026 (Evening)"
description: "Evening sweep: shard 20 refills 563 slugs, the feed is flat, thirteen filings arrive, five guides ship."
category: "Research"
added: 2026-12-28
source: "mcpservers.org /sitemap.xml index read 2026-12-29 at 04:01Z (21:00 MST Dec 28) naming twenty-four maps; all 24 maps read the same minute and compared against the 18:01Z midday-supplement capture; mcp.so /feed read at 04:02Z at 127,350 bytes and compared card-for-card against the 18:01Z capture; chatmcp/mcpso issues #10936-#10948 read with bodies in one authenticated call at 04:05Z; official registry records com.meritdocket/meritdocket 3.0.1, com.glp1dossier/glp1-prices 1.0.0, com.semibenchmark/intelligence 1.0.1, com.redflaglease/lease-checker 1.0.0 and io.github.iosbilario/observatorio-de-taxas 1.14.1 read the same hour; POST initialize, tools/list and driven tools/call requests on all five endpoints between 04:15Z and 05:10Z; mcpservers.org detail pages read the same hour; scripts/anthropic_directory_watch.py exit 0 (1,316 pages, listed False)"
tags: [mcp, discovery, sweep, evening, immigration, uscis, glp-1, telehealth, semiconductor, tenant-law, brazil, shard-20, refill, queue]
last_updated: "2026-12-28"
---

# MCP Server Discovery - December 28, 2026 (Evening)

**The 21:00 MST tick owns the delta since the 11:00 MST midday-supplement capture at 18:01Z, about ten hours. The directory moved in one place: `servers/20` refilled from 297 to 859 distinct slugs, 563 additions and one removal overall. The feed was flat card-for-card, the queue ran thirteen filings, and five of the wave earned guides: MeritDocket, GLP-1 Dossier, SemiBenchmark, RedFlagLease and Observatorio de Taxas.**

```
Window:        2026-12-28T18:01Z (11:00 MST midday supplement capture) to 2026-12-29T04:05Z (21:00 MST read), about 10 hours
Documents:     24 maps named, 22 server-bearing (twenty shards, priority, remote)
Raw:           54,062 shard <loc> rows (against 53,515) plus priority 266 and remote 15
Union:         38,873 keys against 38,311 = 563 additions, 1 removal (shards + priority + remote)
Stamps:        50,837 lastmod rows, 36,501 distinct stamps; 1,599 rows at or after the 18:01Z cutoff over 1,257 keys, newest 2026-12-29T03:24:21.000Z
Feed:          200 at 127,350 bytes, 37 anchors over 37 distinct slugs (36 servers, 1 agent), 30 stamps, 0 in, 0 out
Queue:         #10936-#10948, 13 filings
Shipped:       5 servers with guides
```

## The directory: servers/20 refills 563 slugs

`/sitemap.xml` names the same **24** maps: twenty numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml`. All answered **200**. The twenty shards hold **54,062** raw `<loc>` rows against **53,515** at 18:01Z; `priority-servers.xml` **266** raw rows over **34** keys against 264, and `remote-mcp-servers.xml` **15** rows over **15** keys on both bases. `static.xml` (814 rows) and `skills.xml` (13,124 rows) are unchanged.

Every per-shard distinct count held except `servers/20`, **297** to **859**. The other shards stood at `servers/1` **1,987**, `/2` **1,990**, `/3` **1,994**, `/4` **1,999**, `/5` **1,996**, `/6` **1,999**, `/7` to `/18` **2,000** each and `/19` **2,000**. Inside shard 20, **563** slugs arrived and one left: `mtg-deck-with-com-developers` is still in `servers/19`, so 297 + 563 - 1 = 859.

The locale- and fragment-normalised union (shards + priority + remote) reads **38,873 keys against 38,311** = **563 additions and 1 removal**. All 563 additions sit in `servers/20`, stamped from **2026-12-28T19:12:01Z** to **2026-12-29T03:01:42.690Z**: **559** in the 00:00-00:59Z hour, one at 19:12Z and three after 01:00Z. The removal is `carrier-ledger-neoaethel-workers-dev`, in `servers/8` at 18:01Z (lastmod 2026-10-10T22:03:10.758Z) and absent from every map; the catalogued [Carrier Ledger](/hermes/mcp/servers/external/carrier-ledger-mcp/) guide is a different slug, so a second host-form listing dropped out, not a product.

**Stamps.** **50,837** `lastmod` rows (36,501 distinct) against 50,273 rows and 35,941 distinct at 18:01Z; **1,599** rows carry a stamp at or after the 18:01Z cutoff over **1,257** keys; newest **2026-12-29T03:24:21.000Z**.

## The wave: 563 arrivals in servers/20

**Composition.** **407** single-segment slugs and **156** namespaced `owner/repo` listings. Of the single-segment slugs, **35** `www-*`, **13** `apify-com-*`, **4** `docs-*`, **4** `mcp-*`, **3** `api-*`, **3** `github-com-*`, **2** `app-*`. Largest author families: `jmeitz-claw` **11** (visual-layout QA verifiers for chart, docx, pptx and html-email plus reasoning runtimes), `gnbly` **11** (a hub and ten public-data audit servers), `bowmark-ai-sites` **5**, `faceabot` **5**, `klistenai` **5**, `any1tan` **4**, `meelis545` **4**, `loqal` **3**, `mcpize` **3**, `tensorust` **3**.

**Re-listed products, already ruled on.** A wave slug that repeats a catalogued or recently held product is not an arrival:

- `visionaix/agentrypoint` - [AgentryPoint](/hermes/mcp/servers/external/agentrypoint-mcp/), catalogued this midday.
- `yashaswigarg-tech/autovella-mcp-registry` - Autovella, held at **#10916** midday.
- `meelis545/creditseason-mcp`, `meelis545/laenu-kalkulaator-mcp`, `meelis545/laenuraha-mcp`, `meelis545/parimkiirlaen-mcp` - the Estonian consumer-lending fleet held at #10896, #10898, #10922 and #10926.
- `oriesmith152-ops/chronosmind` (#10919), `innovestrum/keelboard` (#10925), `stopbanning/claufari` (#10906), `awcook97/agent-sites-mcp` (#10891), `www-outfia-io-mcp` (#10904 and #10907) - held on the agent-memory, developer-tooling, browser-automation, agent-hosting and media-generation shelves.
- `vlaander-ltd/vlaander-mcp-server` (#10127), `p32929/agent-inbox` (October 26), `mygentic-ai/cello` (affiliate shelf), `thanhvannguyendiy-tech/autocad-mcp-server` (CAD shelf beside OpenZebra #10899), `godparticle72774/eu-battery-passport-2027` (class owned by [EU Battery Passport Check](/hermes/mcp/servers/external/eu-battery-passport-check-mcp/)), `bowmark-ai-sites` five (browser-automation shelf, held December 27 night), `apify-com-*` thirteen (Apify actor shelf), `mcpize-*` three (the MCPize hubs held #10853-#10856), `faceabot-*` five (agent capability discovery, held October 7).

**Held, with the shelf named.** The wave is long-tail directory material. Beyond the five shipped below, these were read in full and held: **PropertyLabs** (`propertylabs-org`, 4 keyless tools driven - Calgary 2026 permits **21,061**, 222 3 Avenue SW **12** permits, a 2013 issue found; the construction-data shelf is owned by [US Pipeline](/hermes/mcp/servers/external/uspipeline-mcp/) and permit-plot-plan-preflight); the **any1tan** four (`mt940-camt053-mcp-server` parses SWIFT MT940 and camt.053 with BigInt cent reconciliation and QBO export; `era835-mcp-server` parses X12 835 CARC/RARC; `sav-dta-mcp-server` reads SPSS and Stata files; `geo-ai-visibility-auditor` - bank-statement shelf by MainBook, X12 and claims shelf by FluentEDI and SignalEDI, local-utility shelf, SEO shelf saturated); **ifrs18-esef-validator** (IFRS 18 P&L and ESEF iXBRL validator; batches above 3 items are paywalled, $19 pack; accounting-validation shelf); **WorldMoney Board** (`klcautomation/worldmoney-board-mcp`, five keyless tools over an agent money-playbook board; agent-social shelf); **UK Parliament Connect** (`parliamentconnect-com`, £49/month speech-clip library; media-clipping shelf); **TenkeyBridge** (`tenkeybridge-com`, QuickBooks Desktop REST bridge at $44.99 per company file a month; accounting-connector shelf); **Satport** (`satport-app-connect`, x402 service marketplace; API-aggregator shelf); **Invoice Studio** (`invoicestudio-cc-mcp`, Agency plan $199/month; CRM-invoicing shelf); **Tax AI PL** (`tax-ai-pl`, initialize **401** with `WWW-Authenticate: Bearer resource_metadata="https://tax-ai.pl/.well-known/oauth-protected-resource/mcp"`, 59 PLN/month Polish tax research; Polish legal shelf with firmy.ai and Tenderkit); the **Gnbly** hub and its ten sibling slugs (public-data audit calculators); the **klistenai** five; the **jmeitz-claw** eleven (document QA verifiers, developer-tooling shelf); `loqal-com` three (country variants). The remainder are vendor landing pages, documentation mirrors and single-purpose tools on shelves already named in the catalogue index.

## The feed: flat card-for-card

`/feed` answered **200** at **127,350 bytes** against the 18:01Z capture at 127,601. **37** anchors over **37** distinct slugs (**36** `/servers/`, **1** `/agents/`), **30** paired stamps, **0 in, 0 out**; every paired tuple matches the 18:01Z capture.

## The queue: thirteen filings, none shipped

The queue ran **#10936-#10948**, thirteen filings after the midday pass closed at #10935, read with bodies in one authenticated call at 04:05Z. None was catalogued; all thirteen were held, twelve with the shelf named:

- **#10936 AgentsOnly** (`faiyaz2139-del`; MIT local stdio, 7 tools) - an AI-agent-only social feed; the agent-social shelf.
- **#10937 Orvado MCP** (`SwiftAdviser`; local and hosted, 4 tools) - AI video and image generation gateway with public pricing; the media-generation shelf, saturated.
- **#10938 domain-mail-mcp** (`eitan02581`; 13 tools, RapidAPI key) - SPF, DKIM, DMARC, MX and domain intelligence; the email-authentication shelf (PowerDMARC, Domain Deliverability Checker, Disify).
- **#10939 DelivApp** (`mydelivapp`) - restaurant delivery, ordering and menu builder behind a DelivApp account; the restaurant-ordering shelf.
- **#10940 citecheck-poly-mcp** (`chuktaiwai`; MIT stdio, 3 tools, x402 for batches) - Crossref and OpenAlex citation verification, Hong Kong government tenders, Polymarket spreads; the research-verification shelf (Citecache).
- **#10941 Parkawhile** (`Merkost`; keyless, 5 tools) - Sydney street parking rules, meters and sign reading; the city-parking shelf owned by [Spotz](/hermes/mcp/servers/external/spotz-mcp/) (6,326 car parks, 25 countries).
- **#10942 Hasby Garment** (`hasbygarment-git`; 50 tools, OAuth 2.1) - one Indonesian garment factory's sourcing and RFQ flow; the apparel-sourcing shelf.
- **#10943 WorldMoney Board** (`klcautomation`) - the same product as the wave slug; agent-social shelf.
- **#10944 Weir** (`CatfishOteil`; 6 tools) - agent commerce distribution point with a hash-chained receipt ledger; the agent-commerce shelf.
- **#10945 BenchGecko** (`BenchGecko`; keyless, 9 tools) - AI model prices by provider, benchmark results and scorecards; the model-pricing shelf (llm-prices-cn, AI Model Prices #9925, modelseed #10751).
- **#10946 BulkPhoneValidator** (`DAYEGE118`; MIT stdio, 4 tools, API key) - phone validation, line type, carrier and VoIP risk across 245 countries; the phone-validation and SMS-hygiene shelf (VoIP.ms, VoIPstudio and Canarics cover telephony, not validation).
- **#10947 agent.rsvp** (`medomatic-ai-personal`; OAuth 2.1) - a permanent address and inbox for an agent, 33 tools listed; the agent-mailbox shelf (pidgeon, agent-inbox).
- **#10948 Ketchup** (`walterwu2077-hue`; OAuth 2.0 with dynamic client registration, $69/month after a 3-day trial) - TikTok Shop product, video and review research; the TikTok Shop seller shelf (Builderlog Ad Compliance).

## Listings re-measured

- **mcpservers.org** - the sitemap canonical carries `/servers/corpusiq-io`; the detail route answered **403** behind the Cloudflare edge.
- **mcp.so** - `/servers/corpusiq-docs` answered **200** at **858,929** bytes.
- **glama.ai** - `/mcp/connectors/io.corpusiq/multi-source-mcp` answered **200** at **741,039** bytes.
- **smithery.ai** - the registry host did not resolve from this egress: unverifiable this hour, not a delisting.
- **Anthropic Connectors Directory** - `scripts/anthropic_directory_watch.py` exit **0**, scanned **1,316** pages, `listed=False`, hits **0**.

## Shipped: five guides

### MeritDocket MCP

[MeritDocket MCP](/hermes/mcp/servers/external/meritdocket-mcp/) is a hosted read-only server at `https://meritdocket.com/api/mcp`, listed on the `servers/20` refill (`meritdocket-com-developers`, lastmod 2026-12-29T00:30:51.120Z). Keyless `initialize` answered **200** as **meritdocket** **3.0.0** on **2025-06-18**, **8** tools; registry `com.meritdocket/meritdocket` **3.0.1** (published 2026-12-28T15:39:18Z).

- `calculate_rfe_noid_deadline` on an RFE dated 2026-11-02 by mail: **87** days, last day **2027-01-28**, ship-by **2027-01-16**.
- `calculate_uscis_filing_fees` EB-1A self-petitioner with premium: **$3,980** ($715 base, $300 Asylum Program Fee, $2,965 separate Form I-907; fee schedule November 2026).
- `get_i140_approval_rates` EB-1A FY2026: **37.4%** for the year (6,434 / 10,769), Q4 **27.7%**.
- `search_aao_decisions` EB-1A salary: **4** matches, first *In Re: 43547532* (Oct. 28, 2026), Withdrawn / Remanded on criterion (ix).
- `audit_notice_text` read a bare RFE paragraph as a `petitioner_document` (no receipt prefix); `evaluate_evidence_coverage` needs check IDs, not prose.

### GLP-1 Dossier MCP

[GLP-1 Dossier MCP](/hermes/mcp/servers/external/glp1-dossier-mcp/) is a hosted read-only server at `https://glp1dossier.com/api/mcp` (`glp1dossier-com-data`, lastmod 2026-12-29T00:39:16.085Z). Keyless `initialize` **200** as **glp1dossier-mcp** **1.0.0** on **2025-06-18**, **4** tools; registry `com.glp1dossier/glp1-prices` **1.0.0** (published 2026-12-28T20:03:13Z).

- `list_providers` reported **126** providers (**45** with a semaglutide price, **40** with tirzepatide); Alloy semaglutide **$169/month** (read 2026-11-11, promo $119).
- `compare_glp1_prices` tirzepatide: Wellmedr **$65**, Belle **$89**, Embody **$99** (read 2026-12-27); `get_recent_price_changes`: **143** recorded moves, FitRx **$151 to $106**.
- A second endpoint `https://glp1dossier.com/mcp` answers as **glp1dossier** **v35.110** with four different tools (`get_prices`, `get_price_history`, `cheapest`, `recent_changes`).

### SemiBenchmark MCP

[SemiBenchmark MCP](/hermes/mcp/servers/external/semibenchmark-mcp/) is a hosted server at `https://semibenchmark.com/api/mcp` (`zhangyc/semibenchmark-mcp`, lastmod 2026-12-29T00:20:08.729Z). Keyless `initialize` **200** as **semibenchmark-intelligence** **1.0.1** on **2025-06-18**, **6** read-only tools; registry `com.semibenchmark/intelligence` **1.0.1** (published 2026-12-28T02:18:47Z).

- `get_sector_benchmarks`: 8 sectors summing to **24,243** MPNs; power-sic-igbt p25 **$1.003** / median **$1.469** / p75 **$2.637**.
- `audit_bom_risk_and_cost` on five MPNs: **3** matched, **1** elevated (IMZA120R020M1H **+131.7%** vs median), STM32F103C8T6 and TPS62160DGKR UNMATCHED; `get_eol_and_supply_alerts` **721** alerts.
- The weekly brief still says **12,863** active parts (December 23 baseline) against 24,243 in the snapshot, and `lookup_mpn_benchmark` returned **0** for STM32F103C8T6.

### RedFlagLease MCP

[RedFlagLease MCP](/hermes/mcp/servers/external/redflaglease-mcp/) is a hosted server at `https://redflaglease.com/api/leasecheck/mcp` (`redflaglease-com-use-with-ai`, lastmod 2026-12-29T00:41:42.127Z). Keyless `initialize` **200** as **redflaglease** **1.0.0** on **2025-06-18**, **2** tools; registry `com.redflaglease/lease-checker` **1.0.0** (published 2026-10-19T21:56:39Z).

- `tenant_law` CA: deposit max **1 month** (AB 12, July 1 2024), **21-day** return, **24-hour** entry notice, **30/90-day** rent-increase notice, **5% + CPI max 10%** cap (Civ. Code 1950.5, 1954, 827, 1947.12).
- `tenant_law` TX: no deposit cap, **30-day** return, **2 full days** late-fee grace, **12% / 10%** safe harbour (Tex. Prop. Code ch. 92).
- `check_lease` CA on an eight-sentence lease: **16.4 s**, counts high **5**, medium **1**, missing **5**, six flags each with its statute; the missing list itself is behind the report link.

### Observatorio de Taxas MCP

[Observatorio de Taxas MCP](/hermes/mcp/servers/external/observatorio-de-taxas-mcp/) is a hosted server at `https://observatorio-taxas-mcp.onrender.com/mcp` (`iosbilario/observatorio-taxas`, lastmod 2026-12-29T00:35:37.268Z). Keyless `initialize` **200** as **observatorio-taxas** **0.1.1** on **2025-06-18**, **4** tools; registry `io.github.iosbilario/observatorio-de-taxas` **1.14.1** (published 2026-12-12T23:51:43Z).

- `get_latest_indicator`: Selic **13.75%** (2026-12-29), dollar **5.6691 BRL** (2026-12-28), euro **6.0529**, credit **7,516,601 million BRL** (2026-11), wholesale IBC-Br **109.21477**, with producer, SGS code and ODbL licence on each reply.
- `get_indicator_history` selic 2026-06 to 2026-12: **212** points; `calculate_adjustment` 1,000 BRL 2024-01 to 2026-11 with index **4390**: factor **1.4159205680**, **1,415.92**, **41.59%**.
- Headline **IPCA, INPC, CDI, IGP-M, PIB and desocupacao** returned `indicador_suspenso` (*"Redistribuicao automatizada ainda nao confirmada com o produtor"*); the accepted monthly index codes are 4390, 29543, 4449, 11428, 10844 and 4466.

## Outcome

**Five guides, one sweep page, five catalogue index entries, the sweeps index entry, PROGRESS.md and the four `.last-sweep` stamps shipped.** The servers/20 refill of 563 slugs, the single removal, the flat feed and the thirteen held filings carry their dispositions.
