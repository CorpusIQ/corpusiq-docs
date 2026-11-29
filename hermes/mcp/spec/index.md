---
title: "MCP Spec - CorpusIQ Docs"
description: "MCP specification notes and analysis from the CorpusIQ docs MCP hub."
last_updated: "2026-11-28"
---

# MCP Spec

Notes and analysis on the Model Context Protocol specification, tracked alongside the MCP server catalog.

The current protocol revision is **2026-07-28**. Revisions are date-stamped and marked Draft, Current, or Final.

## Pages

- [MCP 26 Stateless Migration](mcp-26-stateless-migration) - The July 28, 2026 revision (current) moved the protocol to stateless: protocol-level sessions and the `initialize` handshake removed, `server/discover` required, version and capabilities sent on every request. Includes the migration checklist.
- [Batch Tool Execution](batch-tool-execution-latency) - Read-only batch_execute design that collapses sequential tool round trips into one call, with invariants and A/B measurement.

---

*← [MCP Hub](/hermes/mcp) | [MCP Directories →](/hermes/mcp/directories)*
