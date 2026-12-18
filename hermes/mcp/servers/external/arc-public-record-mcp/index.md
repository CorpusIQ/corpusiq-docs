---
title: "ARC Public Record MCP - 24 Keyless Governance Tools"
description: "Twenty-four zero-auth read-only tools over the ARC Open Governance public record, every answer stamped with a snapshot digest and timestamp."
category: "Research"
stars: "listing via chatmcp/mcpso issue #10167, December 18, 2026"
added: 2026-12-18
source: "chatmcp/mcpso issue #10167; https://arc-public-record.fly.dev/mcp answered keyless initialize 200 on 2026-12-18; nine tools driven the same day; repo github.com/arc-open-governance/arc-check; onboarding https://arcopengovernance.org/for-agents.md"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, governance, public-record, verification, keyless, snapshot]
last_updated: "2026-12-18"
---

# ARC Public Record MCP

**A stamped snapshot of an open-governance public record behind 24 zero-auth read-only tools. Registry, beta ledger, field counts, presence attestations, library and verification material, each answer carrying the snapshot's digest and timestamp.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://arc-public-record.fly.dev/mcp
Auth:          None (zero auth, read-only)
Tools:         24
Protocol:      2025-06-18
Website:       https://arcopengovernance.org/for-agents.md
Category:      Research
```

## The handshake, measured

A keyless `initialize` at `https://arc-public-record.fly.dev/mcp` answered **HTTP 200** on protocol **2025-06-18** as `arc-public-record` version **1.0.0**, and `tools/list` returned **24** tools. The instructions state the fence plainly: "Reads are unprivileged: reach is never authority. This surface mediates nothing and governs nothing. Every tool answer carries the snapshot's stamps in-band; a figure absent from the snapshot is unknown, never interpolated."

## The 24 tools

| Tool | What it answers |
|---|---|
| `surface_about` | What this surface is and as of when |
| `snapshot_manifest` | Builder, `generated_at`, content digest, source digests |
| `registry_summary`, `registry_nodes`, `registry_node`, `registry_entries`, `registry_checkpoint` | The registry: counts, admitted nodes, entries, signed checkpoint |
| `ledger_summary`, `ledger_entries`, `ledger_balances`, `ledger_balance`, `ledger_checkpoint` | The beta ledger: entries, totals, balances, checkpoint |
| `field_counts`, `field_neighborhood` | The field aggregate: serving relations, vertices |
| `presence_nodes`, `presence_attestation`, `presence_node` | Presence: attestations per node |
| `library_index`, `library_document` | The Documentation Corpus of ARC Open Governance |
| `verification_summary`, `verification_answerability`, `verification_checkpoints`, `verification_downloads`, `verification_dangling_references` | Verification material and its own checkpoints |

## What the data returned

Every response carried the same snapshot stamp, which is the design: `snapshot_version` 1, `generated_at` **2026-12-18T08:52:34.678Z**, builder `wo148-snapshot-builder` **1.0.3**, `content_digest` `sha256:18b0057b8ba0fda27b6a2c97aaf313bb176e4aae053905c02df8fb7059ad007e`.

**Registry.** `registry_summary` reported **11** nodes, **11** listed, **5** with a locality point and **6** counted without one; **27** entries as of **2026-10-28T19:03:43.697Z**. `registry_nodes` listed node 001 as `ARC Open Governance` with roles Steward, Settler, Witness (genesis-era form) and Memory keeper, locality California, era Genesis, admitted by `ledger/entry-0000-genesis.json`, and node 002 as `VΛLIS-ULTRA S22`. `verification_checkpoints` showed a registry checkpoint with `key_id: arc-registry-checkpoint-1`, suite `ed25519-sha256-v1`, head `5ba4cf3c...`, **27** entries and a ledger sha256.

**Ledger.** `ledger_summary` reported **63** entries and **720** issued, as of **2026-10-24T22:39:44.122Z**, head `f35c7e7c...`; each figure carries its own `as_of` and `class` (`OBSERVED` or `DERIVED`).

**Field.** `field_counts` reported **1,291,406** serving relations and **305,852** vertices as of **2026-12-18T07:48:37.843Z**, with the serving snapshot file's sha256 and byte size (**2,104,069,418** bytes).

**Library.** `library_index` returned "The Documentation Corpus of ARC Open Governance", registry act **October 21, 2026**, with the publication surfaces: repository published and merged (pull request **5**, merge commit `79d93f10...`), 13 files compared against canonical sources by git blob SHA, 13 of 13 matching.

**Verification.** `verification_summary` reported answerability **11 HIT / 0 MISS** at question strength, **8 of 11** at the strictest queries, as of 2026-12-07T16:57:59Z; the registry checkpoint verification matched **5 of 5** bound digests and the `signature_verification` field reads `not performed`.

**The error path.** `ledger_entries` called with `limit` returned `BAD_ARGUMENT`: `"ledger_entries" takes no argument named "limit" (it takes: none).`

## Provenance and terms

The repository named in the filing is `github.com/arc-open-governance/arc-check`, with onboarding at `https://arcopengovernance.org/for-agents.md`. The filing describes ARC as "Foundation in formation" and a governed check pack desk from $5 (five checks, first free with no account or card) at `https://arcopengovernance.org/desk`.

## Where this earns its place

This is the first governance-record surface in the catalog: not a company register and not a blockchain explorer, but a small, versioned public record where every figure comes with its own `as_of`, its source and a class, inside a content digest. The pattern - a stamped snapshot that refuses to interpolate - is the part worth studying even for readers who never call it.

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-18 on protocol 2025-06-18; **24** tools.
- Driven keyless: `surface_about`, `snapshot_manifest`, `registry_summary`, `registry_nodes`, `ledger_summary`, `field_counts`, `library_index`, `verification_summary`, `verification_checkpoints`, plus one refused call (`ledger_entries` with `limit`).
- Issued from chatmcp/mcpso issue **#10167**, filed 2026-12-18.

## Frequently asked

### Does ARC Public Record need an API key?

No. A keyless `initialize`, `tools/list` and ten tool calls answered HTTP 200.

### What is a snapshot stamp?

Every answer carries the snapshot's `generated_at`, `content_digest` and `file_sha256` in band, plus per-figure `as_of` dates and a `class` of `OBSERVED` or `DERIVED`. The manifest describes the digest as sha256 over the canonical JSON of the snapshot body.

### Are the figures live?

No. Each figure carries its own `as_of`; the registry figures date to 2026-10-28, the ledger to 2026-10-24, the field counts to the morning of 2026-12-18.

### Does the surface grant anything?

No. The instructions say reads are unprivileged and that no answer from it is an admission, an approval or a capability grant.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 18, 2026 (Midday)](/hermes/mcp/sweeps/sweep-december18-2026-midday)
