---
title: "NETTS MCP: TRON Energy, USDT Transfer Costs and Address"
description: "Keyless TRON analytics: live Energy prices, USDT transfer costs in TRX, staking parameters and address blacklist checks."
category: "Development"
stars: "n/a (hosted; keyless public tools on a 185-tool index)"
added: 2026-12-14
source: "mcpservers.org /servers/netts-mcp read 2026-12-14 at 03:01 MST; POST initialize, tools/list and four tools/call requests on https://doc.netts.io/mcp read 2026-12-14 between 10:00Z and 10:05Z; every figure quoted from a returned payload"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, crypto, tron, trx, usdt, energy, compliance, blockchain, keyless]
last_updated: "2026-12-14"
---

# NETTS MCP

**On TRON, the cost of a transfer is not a fixed fee: it is the Energy price you pay at the moment you send, against nodes that charge a fraction of what the network burns and recoup the difference in TRX.** NETTS publishes that cost surface, plus the pure on-chain analytics behind it, as a keyless read server: live Energy and bandwidth prices, USDT transfer fee estimates in TRX, the network staking parameters that decide how much TRX a transfer costs, and address-level compliance and USDT blacklist checks. It is the fee and risk layer under a TRON wallet or treasury workflow.

## The handshake, measured

`initialize` answered **200** as **netts-docs 6.6.0** on protocol version **2025-06-18**, with no session header issued and none required. `tools/list` answered **200** with **185** tools. The public read surface begins with a documentation and pricing set (`search_docs`, `get_doc`, `list_docs`, `search_api`, `get_endpoint`, `get_openapi_schema`, `get_prices`, `get_energy_price_history`, `get_network_parameters`) plus address, transaction and compliance tools (`get_tron_address`, `get_tron_transaction`, `check_address_compliance`, `check_usdt_blacklist`), followed by a large `tron_data_*` index family covering blocks, balances, delegations, market data and address-poisoning analytics.

## What it returned, driven

**The live price.** `get_prices` returned `trx_usd 0.2777` at `generated_at 2026-12-14T10:02:26Z`. Energy for the **10:00-12:00 UTC** window priced at **24 sun** per unit (`energy_1h`), so a **65,000**-energy USDT transfer costs **1.56 TRX** and a **131,000**-energy transfer **3.144 TRX**, against a `lowest_rate_sun_today` of **19** and a `saving_vs_burn_percent` of **76**. The five-minute price read **23 sun** (saving **77%**). Host mode was **4 TRX** for the first cycle, **2** if the previous transfer consumed up to 65,000 energy, **8** TRX/day minimum per address. AML checks priced at **Elliptic** USDT **$0.98** / TRX **$3.53** and **BitOK** USDT **$0.50** / TRX **$1.80**.

**The parameters behind the price.** `get_network_parameters` (`as_of 2026-12-14T09:58:58Z`) returned **9.685** Energy and **1.6225** bandwidth per staked TRX per day, with **18,585,391,045** TRX staked for energy against a total energy limit of **180,000,000,000**. It priced a USDT transfer at **64,285** energy to an address already holding USDT (**6.4285** TRX burned) versus **130,285** energy to one that does not (**13.0285** TRX burned), and computed the stake needed for one transfer a day at **6,638** TRX (with USDT) or **13,453** TRX (without).

**The history.** `get_energy_price_history` over **30** days returned `current 24`, `average 24.2`, `low 19`, `high 33` sun, against a network burn price of **100 sun** per energy unit, with the NETTS USDT transfer at **1.56 TRX** current / **1.57** average versus **6.5** TRX burned with no energy.

**A compliance check.** `check_usdt_blacklist` on the USDT TRC-20 contract address `TR7NHqjeKQxGTCi8q8ZY4pL8otSzgjLj6t` returned `blacklisted false` against a `list_size 8634` and `total_frozen_usdt "3989705034.206566"`, sourced from the contract's `AddedBlackList/RemovedBlackList` events, `checked_at_utc 2026-12-14T10:02:28.131Z`.

## Limits, measured

- **TRON only.** Every analytical tool addresses the TRON chain; there is no multi-chain or EVM coverage in this surface.
- **A very large tool set (185).** The index/analytics family is broad enough that a caller should drive by intent rather than enumerate; the pricing and compliance tools above are the highest-value public entry points.
- **Prices are a vendor service, not the network burn.** NETTS energy is a fraction of the network burn price (`24` vs `100` sun), which is the point, but a reader should treat `get_prices` as the vendor's rate and `get_network_parameters` as the chain's underlying cost, not as the same number.
- **Read-only.** Nothing here signs or sends a transaction; it informs a transfer, it does not execute one.

## Where this earns its place

For anyone operating a TRON wallet or treasury, the questions are "what will this transfer cost me right now" and "is this counterparty address safe to touch," and both are answered from one keyless server with the underlying network parameters exposed so the number can be checked rather than trusted. It sits at **★★★☆☆** on the development shelf: narrow to TRON, but exact within it. The compliance checks (`check_address_compliance`, `check_usdt_blacklist`, the address-poisoning analytics) are the part a payments desk uses before moving funds, and the energy economics are the part a treasury uses to decide when to send.

## Frequently asked

### Do I need an API key?

The documentation, pricing, network-parameter and compliance tools answered **200** keyless in this pass. The broader `tron_data_*` index family is keyless on the same server; metering, where it exists, is per tool rather than at `initialize`.

### What does a USDT transfer cost on TRON?

At the moment of the probe: **1.56 TRX** for a **65,000**-energy transfer to an address that already holds USDT, **3.144 TRX** for **131,000** energy, at a TRX price of **$0.2777** (so roughly **$0.43** and **$0.87**). The estimate moves with the hourly Energy window (`lowest_rate_sun_today 19`).

### Can it tell me if an address is frozen?

Yes. `check_usdt_blacklist` reads the USDT TRC-20 `AddedBlackList/RemovedBlackList` events and returned `blacklisted: false` for the probe address against a list of **8,634** frozen addresses.

### Is it read-only?

Yes. The tools read NETTS's index and archive nodes and return estimates and analytics; none of them send a transaction.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
