---
title: "Arcaeon Ledger MCP - CorpusIQ Docs"
description: Tamper-evident action logging for AI agents - hash-chained ledger tools over one JSONL file with an external witness, built toward EU AI Act Article 12 logging.
category: Compliance
stars: n/a (new listing)
added: 2026-08-15
source: mcpservers.org
relevance: ★★
tags: [tamper-evident-logging, audit-trail, eu-ai-act, hash-chain, agent-governance, compliance, artifact-binding, self-hosted]
last_updated: "2026-12-30"
---

# Arcaeon Ledger MCP

**MCP tools (stdio, self-hosted via pip)** - Arcaeon ships one package now: `arcaeon`, a command line and MCP server. It keeps a tamper-evident, hash-chained action log for AI agents, grades MCP server source, and pins ledger heads with a hosted witness. `ledger_append` and `ledger_verify` write and check a single JSONL chain with zero dependencies; an edit, deletion, or reorder breaks the record and `ledger_verify` names the line. `witness_pin` records the ledger head with the hosted witness, which catches the two attacks a chain alone cannot see - truncation and re-minting.

```
Server type: Self-hosted (stdio, pip install "arcaeon[mcp]")
Auth: None locally; ARCAEON_KEY only for the two paid witness tools
Endpoint: local JSONL file (stdio command: arcaeon mcp)
Tools: 19 (17 free, 2 paid: witness_pin, witness_renew)
Version: 0.11.1
Pricing: Free; hosted witness 10 pins/month free, membership $9/month or $99/year, pin packs $5 (200) and $20 (1,000)
Category: Compliance / Agent Governance
Built by: Arcaeon (arcaeon.io, sole-proprietor studio)
```

## Why This Matters for Operators

When an agent acts on your behalf, the first compliance question is always the same: can you prove what it did, in order, without trusting the record keeper? Arcaeon's answer is a hash chain over plain JSONL - cheap, local, and verifiable by anyone, with the vendor's own limits named in the README before the features. `evidence_pack_build` assembles one folder for one agent and one time window, aimed at the EU AI Act logging duties, and `evidence_pack_verify` rehashes every file in it against the manifest.

**The differentiator is the honesty doctrine** - the vendor publishes what the ledger does NOT prove (truncation without a witness, truth of recorded content, authorship) next to every claim, and the package ships `arcaeon selftest`, a bundled self-check suite.

## Tools & Capabilities

| Tool | Purpose |
|---|---|
| `ledger_append` | Append one action record to the hash-chained JSONL log; returns the chain hash |
| `ledger_verify` | Verify the chain over a log; a broken chain names the line |
| `ledger_declare_break` | Append a row naming an out-of-band break in your own ledger instead of hiding it |
| `ledger_prove_my_conduct` | Log a batch of actions and return one chain head to hand a principal |
| `ledger_verify_peer_ledger` | Recompute the chain over another agent's exported ledger text |
| `witness_pin` | Paid (needs `ARCAEON_KEY`): record the ledger head (rows + chain) with the hosted witness |
| `witness_renew` | Paid (needs `ARCAEON_KEY`): restate an unchanged head so a finished log stops looking abandoned |
| `vet_scan` / `vet_grade` | Statically scan and grade a Python MCP server's source, with a re-testable grade artifact |
| `vet_audit_verify` | Recompute the hash chain over mcp-vet's own call-record ledger |
| `deal_mandate` / `deal_commit` / `deal_dispute` | Record a purchase on both sides' ledgers and return one verdict (MATCHED, MISSING, ALTERED) |
| `mandate_check` | Check whether one tool call sits inside a mandate file (spend cap, time window, allowed acts) |
| `second_read_submit` / `second_read_compare` | File an independent reading of a claim and compare two readings ledgers claim by claim |
| `evidence_pack_build` / `evidence_pack_verify` | Build and verify an evidence pack folder for one agent and one time window |
| `arcaeon_status` | Report versions, the free/paid tool split, and whether an `ARCAEON_KEY` is set |

The earlier thirteen packages (`arcaeon-ledger`, `arcaeon-audit`, `arcaeon-compact`, `arcaeon-dedup`, `arcaeon-meter`, `arcaeon-baseline`, `arcaeon-distill` and the rest) are consolidated into `arcaeon`. Each old name ships one last release that installs `arcaeon` and keeps the old command working; `arcaeon-ledger` is now a compatibility shim.

## Installation

```bash
pip install "arcaeon[mcp]"
arcaeon mcp --tools      # list the 19 tools without starting the server
arcaeon selftest         # run every bundled self-check
```

The base `pip install arcaeon` has zero dependencies; the `[mcp]` extra pulls the MCP Python SDK so `arcaeon mcp` can start the server on stdio. Python 3.10 or newer. `arcaeon connect <client>` prints the config a client needs.

## Configuration

```json
{
  "mcpServers": {
    "arcaeon": {
      "command": "arcaeon",
      "args": ["mcp"]
    }
  }
}
```

Auth notes: the free tools need no key and run locally against the JSONL file. The hosted witness sits at witness.arcaeon.io and uses a bearer key (`ARCAEON_KEY`): 10 pins a month are free per key, membership is $9/month or $99/year (unlimited pins, up to 15 an hour), and pin packs are 200 pins for $5 and 1,000 pins for $20.

## Business Relevance

- **Compliance operators** get a tamper-evident agent log plus an evidence pack built toward EU AI Act logging duties
- **Agencies running agents for clients** get receipts that survive hostile review, not just internal dashboards
- **Engineering managers** get pre-registered baseline probes for model swaps (`arcaeon baseline`)
- **Security teams** get static MCP-server grading (`vet_scan`, `vet_grade`) and peer-ledger verification

## Integration with CorpusIQ

Arcaeon composes with the catalogued compliance layer rather than competing with it. A composed workflow: AgenticRail Gate MCP enforces step order and writes signed receipts, glc PromptGuard gates prompts and tool outputs, and Arcaeon binds everything to a hash-chained record an auditor can verify offline - CorpusIQ's own OAuth-grant-scoped connectors then become the data sources whose reads get logged. For operators building ISO 42001 or EU AI Act evidence packs, `evidence_pack_build` is the artifact that pairs with CorpusIQ connector access logs.

## Limitations

- Brand new listing - no long track record yet
- Self-hosted stdio only - no hosted MCP endpoint
- Named non-proofs: truncation without a witness, truth of recorded content, and authorship are outside the ledger's scope
- The hosted witness is operated by the vendor (arcaeon.io) - a pin there shows the head as it stood, not a second independent party
- Two tools are paid and need an `ARCAEON_KEY`; free tools work without a key
- Sole-proprietor studio - bus factor of one, stated plainly by the vendor

## See Also

- [MCP Servers Index](/hermes/mcp/servers/external)
- [CorpusIQ Connectors](/hermes/mcp/connectors)
