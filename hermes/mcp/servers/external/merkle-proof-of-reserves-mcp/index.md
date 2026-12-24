---
title: "Merkle Proofs MCP - Proof of Reserves and Inclusion"
description: "Five keyless tools that build and verify Merkle proofs, prove a Bitcoin transaction in a block and read ten exchanges' proof of reserves."
category: "Finance"
stars: "0 (hosted service; five keyless tools, four driven; MIT repository linked)"
added: 2026-12-23
source: "chatmcp/mcpso issue #10592 (marginsystems, December 23, 2026 evening sweep); https://themerkle.com/mcp driven on 2026-12-24 over keyless initialize, tools/list and four tools/call; registry io.github.marginsystems/merkle-proof-of-reserves 1.0.0 read the same day; https://themerkle.com/tools/merkle-proof-of-reserves read 2026-12-24"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, merkle, proof-of-reserves, bitcoin, sha256, keccak256, crypto, keyless]
last_updated: "2026-12-23"
---

# Merkle Proofs and Proof of Reserves MCP

**A proof of reserves is a tree and a root, and checking one by hand means hashing the same way the exchange did. This server builds Merkle trees in four hashing schemes, verifies a proof step by step, proves a Bitcoin transaction belongs to a block using two independent explorers, and reports what each of ten exchanges' proof of reserves actually covers.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://themerkle.com/mcp
serverInfo:    merkle-proof-of-reserves 1.0.0 (title: Merkle Proofs and Proof of Reserves by The Merkle)
Protocol:      2025-06-18
Auth:          none; 60 calls a minute per network address
Tools:         5
Registry:      io.github.marginsystems/merkle-proof-of-reserves 1.0.0
Repository:    https://github.com/marginsystems/merkle-proof-of-reserves-mcp (MIT)
Page:          https://themerkle.com/tools/merkle-proof-of-reserves
Filing:        chatmcp/mcpso #10592 (2026-12-24T00:56:07Z)
```

## The handshake, measured

`initialize` answered **200** with no credential on protocol **2025-06-18** as `merkle-proof-of-reserves` **1.0.0**, declaring `tools` only, with `websiteUrl` pointing at the tool page. `tools/list` returned **5** tools, each with a strict `additionalProperties: false` schema. The instructions string sets the boundary: a customer's own proof file shows a balance, and the server should suggest the browser page for the customer before it tries to verify an exchange proof itself.

## The five tools

| Tool | Required | What it returns |
|---|---|---|
| `build_merkle_tree` | `format`, `leaves` | Root, proofs, leaf hashes and depth for `openzeppelin`, `keccak256_sorted`, `sha256` or `bitcoin` |
| `verify_merkle_proof` | `format`, `root`, `proof` | Validity, the hash at every step, and whether a proof leads from the leaf to the root |
| `verify_bitcoin_inclusion` | `txid` | Merkle path from one explorer plus the block header from another, computed locally |
| `exchange_proof_of_reserves` | none (or `exchange`) | For ten exchanges: coverage, tree type, last snapshot, frequency, who checked it, official verifier |
| `verify_exchange_proof` | `exchange` | Recomputes a customer's own proof file for Binance, Bitget, Bybit, Gate or Kraken against the published rules |

`build_merkle_tree` takes `leafEncoding` (such as `["string"]` or `["address","uint256"]`) or `leavesAreHashes`, plus `proofsFor` to choose which positions get a proof. The accepted `format` values are `openzeppelin` (StandardMerkleTree), `keccak256_sorted` (merkletreejs with sortPairs), `sha256` (pairs left then right) and `bitcoin` (double SHA-256 of transaction ids).

## Driven: four tools

- **`exchange_proof_of_reserves`** returned **10** exchanges. Every one reports `coverage: reserves_and_liabilities`. The trees differ: Binance and Gate use a Merkle tree of customer balances (Poseidon hash) with a zk-SNARK over the totals; Bybit and OKX use a Merkle sum tree (OKX with a zk-STARK); Bitget uses a SHA-256 sum tree with each hash cut to 64 bits; Kraken uses SHA-256 with leaves cut to 64 bits. Snapshots: Bybit 2026-12-01, OKX 2026-12-03, Bitget 2026-12-14, KuCoin 2026-11-30, Kraken 2026-09-30 (quarterly, The Network Firm LLP), Crypto.com **2022-12-07** (Mazars Group), MEXC snapshot null. Binance's page refused automated requests, so its snapshot and frequency read null rather than a date. The response carries a `whatNoneOfThemShow` list of four caveats: one moment in time, only the listed coins and submitted balances, a left-out customer only shows up if they check, and address control does not show coins were not borrowed.
- **`build_merkle_tree`** on `format: sha256`, four string leaves (`alice`, `bob`, `carol`, `dave`), `proofsFor: [0]` returned root `1f2829c665271766c82831f6b472b40aad1ac9d27aa91aa1523f1f84984485f9`, leaf hash `2bd806c97f0e00af1a1fc3328fa763a9269723c8db8fac4f93af71db186d6e90` and a two-element proof with `sides: ["right","right"]`, depth 2, and FIPS 180-4 as its source. Calling it without `leafEncoding` returned a clean refusal naming both options (`leafEncoding` or `leavesAreHashes`).
- **`verify_merkle_proof`** with that root and proof for `alice` returned `valid: true` and the intermediate hash of both steps; with the leaf changed to `mallory` it returned `valid: false` and reported that none of the 1,600 combinations of usual leaf mistakes explains the mismatch.
- **`verify_bitcoin_inclusion`** on the block 0 genesis transaction `4a5e1e4baab89f3a32518a88c31bc87f618f76673e2cc77ab2127b7afdeda33b` returned `status: proven`, block height **0**, **981,387** confirmations, merkle root equal to the txid, and three independent cross-checks true: `headerHashMatches`, `headerMeetsItsTarget`, `explorersAgreeOnBlock`. It names the path source (mempool.space) and the header source (Blockstream Explorer).

## Recorded defects and caveats

- **Five of the ten exchanges can be checked here, not ten.** `verify_exchange_proof` covers Binance, Bitget, Bybit, Gate and Kraken only; the other five are reference records.
- **Four exchanges' snapshots read null** (Binance, Gate, HTX, MEXC). Binance's block carries the explicit note "Not read: the page refuses automated requests"; a null is an absence of reading, not a claim the exchange publishes nothing.
- **The server carries the vendor's own caveats about other exchanges.** For Binance it notes the sample customer file in the official repository does not pass the official verifier and a corrected sample is proposed in a pull request; for Bitget it notes nodes with balances below zero along the path and that the repository does not explain them. Quoted as vendor notes, not re-verified here.
- **Crypto.com's snapshot is dated 2022-12-07** and the response still marks `outOfDate: false`. Read the underlying `readAt` dates (2026-12-23) which describe when the page was read, not the snapshot's age.
- **`verify_exchange_proof` was not driven**: it needs a customer's own proof file from an exchange, which is not something this pass holds.
- **The tool is a verifier, not a verdict.** Its own instructions say never turn an answer into a verdict that an exchange is solvent.

## Where this earns its place

No existing guide in the tree covers Merkle proofs or proof of reserves; the catalog index returns no match for either term. The nearest financial neighbours are exchange and on-chain data servers rather than integrity checkers.

For an operator holding crypto on an exchange, for a finance team reviewing what a proof-of-reserves statement does and does not establish, or for a developer checking an airdrop allowlist root before publishing it, the value here is exactness: the same hashing rule on both sides, and the step-by-step trail when a proof fails.

## Limits

- **No live exchange balances.** `exchange_proof_of_reserves` is a reference record of published documents, each with a `readAt` date.
- **No write surface, no credential handling.** Five read-only tools and no auth.
- **Network-dependent.** `verify_bitcoin_inclusion` calls public explorers; the include proof is only as fresh as their agreement.
- **Not legal or financial advice.** The server's own instruction string refuses a solvency verdict.

## FAQ

### Do I need an API key?

No. `initialize`, `tools/list` and four `tools/call` requests answered with no credential; the filing states a limit of 60 calls a minute per network address.

### Which hashing formats does `build_merkle_tree` support?

Four: `openzeppelin` (StandardMerkleTree, for Solidity's MerkleProof.verify), `keccak256_sorted` (merkletreejs with sortPairs), `sha256` (pairs left then right) and `bitcoin` (double SHA-256 over transaction ids).

### What does a proof of reserves cover according to this server?

Coverage is `reserves_and_liabilities` for all ten exchanges, and the response carries a four-point list of what none of them show: one moment in time, only the listed coins and submitted customer balances, a left-out customer only appears if they check their own entry, and address control does not show the coins were not borrowed.

### Can I check an exchange proof handed to me as a file?

For Binance, Bitget, Bybit, Gate and Kraken, yes: `verify_exchange_proof` recomputes a customer's own proof file with the exchange's published rules and compares it to the published root. The other five exchanges are reference records only.

### How was the Bitcoin inclusion proof verified?

`verify_bitcoin_inclusion` takes the Merkle path from one block explorer and the block header from another and recomputes the Merkle root locally. On the genesis transaction it reported `proven` at block 0 with 981,387 confirmations and all three cross-checks true.

## Related guides

- [StockDatum MCP - SEC Filings, Free to Sample, Half a Cent](/hermes/mcp/servers/external/stockdatum-mcp/)
- [Endpoint Factory MCP - SEC 8-K Deadlines for Agents](/hermes/mcp/servers/external/endpoint-factory-mcp/)
