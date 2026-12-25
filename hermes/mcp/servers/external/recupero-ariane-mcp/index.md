---
title: "Recupero Ariane MCP - Crypto Forensics and Sanctions"
description: "Keyless MCP for crypto forensics: OFAC/EU/UKSL/UN sanctions screening, phishing-domain checks, THORChain memo decoding and STIX export."
category: "Security"
stars: "n/a (hosted remote Streamable HTTP; keyless discovery and five demo calls an hour, API key for the rest)"
added: 2026-12-25
source: "chatmcp/mcpso issue #10705 (2026-12-25T13:30:14Z); POST initialize, tools/list and four demo tools/call requests on https://recupero.io/mcp read 2026-12-25 between 17:03Z and 17:40Z; the vendor server.json manifest and discovery document at recupero.io answered 200; official registry search returned 0 records for io.recupero/ariane"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, crypto, forensics, sanctions, ofac, phishing, blockchain, stix, keyless]
last_updated: "2026-12-25"
---

# Recupero Ariane MCP

**A sanctioned wallet address is one string beside a transaction the bank did not read. Ariane is a stateless, read-only forensic triage server for public crypto artifacts: it screens an address against four sanctions lists, checks a domain for homoglyphs offline, decodes a THORChain memo, and returns one typed answer with the date of the list it came from.**

```text
Server type:   Remote (Streamable HTTP, hosted, stateless and read-only)
Endpoint:      https://recupero.io/mcp
serverInfo:    recupero-ariane-public-mcp 1.1.0, protocol 2025-06-18
Auth:          None for initialize, tools/list and 1-credit demo tools (5 an hour); Bearer rk_ariane_ key for the rest (free tier 60 credits a month)
Tools:         15
Registry:      io.recupero/ariane 1.1.0 in the vendor's own server.json manifest; 0 records in the official registry search
Repository:    https://github.com/DONJELESEIN/recupero-ariane-skills (MIT Agent Skills kit)
Website:       https://recupero.io/terminal.html
Listed via:    chatmcp/mcpso issue #10705 (2026-12-25T13:30:14Z)
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-06-18** as **recupero-ariane-public-mcp** **1.1.0**. Its `instructions` string describes the server as stateless, read-only and deterministic: OFAC/EU/UKSL/UN sanctions screening, offline phishing domain and ENS homoglyph analysis, public address attribution, CEX and stablecoin freeze eligibility, drainer and proxy contract inspection, THORChain/Maya memo decoding, Allbridge/Hyperlane/Wormhole/CCTP v2 bridge decoding, and STIX 2.1 / CASE / MISP export. A keyless `POST tools/list` answered **200** with **15** tools. The vendor's discovery document at `https://recupero.io/.well-known/mcp.json` declares unauthenticated discovery, a **5 calls an hour** free demo quota and a self-serve key endpoint; its server.json manifest names **io.recupero/ariane** **1.1.0** and a tool count of **15**, while a search of the official MCP registry for `recupero`, `recupero.io` and `ariane` returned **0** records for it.

## The fifteen tools

| Tool | Credits (manifest) | What it does |
|---|---|---|
| `ariane_triage_artifact` | 1 | Auto-detects any public EVM/BTC/SOL/TRX/TON/SUI/APT address, transaction hash, explorer URL, phishing domain, ENS name or THOR/Maya memo and returns one triage answer |
| `ariane_screen_sanctions` | 1 | Screens an address (or a caller-supplied graph) against dated OFAC, EU, UKSL and UN-1718 lists, sanctioned-issuer contracts and seized venues |
| `ariane_analyze_phishing_ens` | 1 | Offline Punycode, UTS #39 confusable/mixed-script homoglyph and typosquat analysis plus a verified phishing blocklist |
| `ariane_parse_thor_maya_memo` | 1 | Parses THORChain and Maya swap, streaming-swap, trade-account and LP memos |
| `ariane_address_intelligence` | 2 | Address attribution layers and freeze eligibility from verified public registries |
| `ariane_detect_cex_deposits` | 2 | Probable CEX sweep-deposit addresses from gas-funding and sweep convergence |
| `ariane_stablecoin_freeze_matrix` | 2 | Contract-level stablecoin freezability per chain and issuer |
| `ariane_analyze_drainer` | 3 | Drainer and approval forensics across EVM, TRON, Solana and TON (EIP-7702 sweepers, Permit2, approvals) |
| `ariane_audit_post_quantum` | 3 | Post-quantum exposure audit (P2PK/P2TR Bitcoin, EVM secp256k1 spends, Monero, Zcash) |
| `ariane_score_monero_rings` | 4 | Monero RingCT OSPEAD and EAE statistical scoring |
| `ariane_batch_triage` | 5 | Triage up to 25 public artifacts in one call |
| `ariane_trace_bridge_crossing` | 2 | Allbridge, Hyperlane, Wormhole and CCTP v2 bridge crossing decoder |
| `ariane_inspect_contract_and_trace` | 3 | EVM contract, proxy, selector and approval inspector |
| `ariane_export_stix_uco` | 2 | Converts a triage result to STIX 2.1, CASE/UCO 1.5.0 or MISP |
| `ariane_escalate_to_human_investigator` | 0 | Escalates a complex case to a certified human forensic investigator |

## What a call returns

Four demo calls were driven keyless on 2026-12-25, every one **HTTP 200**, and a fifth hit the credit boundary.

- **`ariane_screen_sanctions` on an OFAC-listed Ethereum address** returned `listedByAnyAuthority: true` with `OFAC SDN - Lazarus Group` (list date **2026-11-19**) and an international match `Lazarus Group (Ronin Bridge Exploit)` under **OFAC**, **UN-1718**, **UKSL** and **EU** (list date **2026-10-29**), sourced to the Safe Foundation sanctions address lists release **data-2026-10-29** (MIT). The payload also notes the UK retired the OFSI list on 2026-01-28 and keeps `UK-OFSI` only as a legacy alias.
- **`ariane_triage_artifact` on the same address** returned `artifactType: address`, `priority: critical`, headline "Sanctions designation matched (OFAC / UN-1718 / UKSL / EU)", `entity.name: OFAC SDN - Lazarus Group`, and 13 compatible EVM chains.
- **`ariane_analyze_phishing_ens` on a lookalike domain** returned an offline verdict: `riskLevel: low`, no confusables or mixed scripts, not in the blocklist, with the blocklist coverage stated as **294,425** unique phishing domains from three feeds (phishdestroy/destroylist, polkadot-js/phishing, spmedia) and `offlineOnly: true`, plus a caveat to corroborate with WHOIS, certificate transparency and victim approvals.
- **`ariane_parse_thor_maya_memo` on a swap memo** parsed `kind: swap`, `protocol: thorchain`, asset `ETH.ETH`, native, destination chain ethereum, 8 decimals, destination address and limit `12345`, streaming false.
- **`ariane_stablecoin_freeze_matrix`** (a 2-credit tool) answered **401** with `API_KEY_REQUIRED`, `requiredCredits: 2` and the pointer to a free 60-credit-a-month key.

## Where the answers come from

Every result carries a schema name and a list date (`ariane-public-sanctions/v1`, `listDate: 2026-11-29`), and the sanctions payload names its upstream source and release tag. The phishing check states its blocklist feeds and their licences. Refusals say the server never claims an unlisted address is clean, and the tools state `privateDbConsulted: false` - no private client case data is reachable.

## Why this earns its place

- **First multi-chain forensic triage entry here.** The sanctioned-address shelf carries screening and KYB servers for companies; this one answers for an address, a transaction, a memo, a domain or a contract and returns one typed verdict with the list date behind it.
- **Dated multi-jurisdiction matching.** One call returned OFAC, UN-1718, UKSL and EU matches with their list dates and the release tag of the address data.
- **Free keyless demo tier.** Discovery, `tools/list` and 1-credit tools answer without a key up to five calls an hour; the 2-credit tools require a key and say so.
- **Read-only and stateless by declaration.** `privateDbConsulted: false` and the instructions' stateless framing make it a safe read surface for an agent.

## Recorded defects and caveats

- **Two-credit tools refuse keyless.** `ariane_stablecoin_freeze_matrix` answered HTTP 401 `API_KEY_REQUIRED`, `requiredCredits: 2`, and pointed at a free key with 60 credits a month. The 1-credit tools work without one.
- **Not in the official MCP registry.** The registry search returned **0** records for `io.recupero/ariane`; the vendor publishes its own server.json manifest and discovery document on recupero.io.
- **Free demo quota is small.** Five 1-credit calls an hour without a key; a fuller session needs the free self-serve key.
- **One tool opens a human engagement.** `ariane_escalate_to_human_investigator` escalates a case to a certified investigator and was not driven.

## FAQ

### Do I need an API key or an account?

Not for `initialize`, `tools/list` and the 1-credit tools - up to five demo calls an hour without a key. The 2-credit tools need a free `rk_ariane_` key (60 credits a month).

### What does the sanctions tool check?

An address against dated OFAC, EU, UKSL and UN-1718 lists, sanctioned-issuer contracts and seized venues, and it states it never claims an unlisted address is clean.

### Is the phishing analysis online?

No. It is offline: Punycode, UTS #39 homoglyph and typosquat analysis plus a bundled blocklist, with `offlineOnly: true`.

### Does it touch private case data?

No. The responses carry `privateDbConsulted: false` and the server describes itself as stateless and read-only.

## Related guides

- [Sanctions Screening MCP](/hermes/mcp/servers/external/sanctions-screening-mcp/)
- [GOFACT MCP](/hermes/mcp/servers/external/gofact-mcp/)
- [Merkle Proofs and Proof of Reserves MCP](/hermes/mcp/servers/external/merkle-proof-of-reserves-mcp/)
- [RelayShield Scam Checks MCP](/hermes/mcp/servers/external/relayshield-scam-checks-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
