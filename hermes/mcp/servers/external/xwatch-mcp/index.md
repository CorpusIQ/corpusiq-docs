---
title: "XWatch MCP - App Security Checks for Coding Agents"
description: "Six local tools map an app and scan git changes, alerting only on a finding a test reproduced; free, AGPL-3.0, mock mode with no key."
category: "Security"
stars: "mcp.so submission #10320, December 20, 2026"
added: 2026-12-20
source: "chatmcp/mcpso issue #10320 (XWatch, December 20, 2026 night sweep); npm @xtarwall/xwatch 0.2.5 installed and driven over stdio on 2026-12-20 (initialize, tools/list, six tools/call requests); registry record io.github.xtarwall/xwatch 0.2.5 published 2026-12-19T14:17:30Z; https://xtarwall.com/products/xwatch/ read the same day"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, security, appsec, coding-agents, npm, stdio, local, agpl]
last_updated: "2026-12-20"
---

# XWatch MCP - App Security Checks for Coding Agents

**A local stdio server of six tools that map an app's routes and scan what changed in a git checkout, alerting only on a finding a test reproduced. No key is needed to start it in its mock, passive mode.**

```
Server type:   Local, stdio (npm @xtarwall/xwatch 0.2.5, bin xwatch)
Install:       npx -y @xtarwall/xwatch mcp
Auth:          None; optional model key and a free-brain consent
Tools:         6 (xtarwall_status, xtarwall_check_app, xtarwall_scan_changes, xtarwall_get_findings, xtarwall_explain_finding, xtarwall_add_xdefend)
Registry:      io.github.xtarwall/xwatch 0.2.5 isLatest
Category:      Security
License:       AGPL-3.0 (XDefend guard: Apache-2.0)
```

## The handshake, measured

`npx -y @xtarwall/xwatch mcp` started a stdio server; `initialize` answered on protocol **2025-06-18** as `xwatch` version **0.2.5**, titled XWatch, with the tools and prompts capabilities. `tools/list` returned **6** tools:

| Tool | Required input | What it does |
|---|---|---|
| `xtarwall_status` | none | model mode, whether a key is set (never its value), budget, candidates, grants, whether active tests are allowed, the ledger, the free brain consent state |
| `xtarwall_check_app` | `repoPath` | zero-config mapping of a local app's routes, then a check of suspected weak spots; no attacks are run |
| `xtarwall_scan_changes` | `repoPath`, optional `baseRef`, `paths` | scans what changed in a local git repo (working tree and untracked lines against HEAD or a merge-base) before a push or deploy |
| `xtarwall_get_findings` | none | the last scan's findings in this session, redacted: no proof of concept, target or evidence |
| `xtarwall_explain_finding` | `id` | explains one finding (state, CWE, next step) |
| `xtarwall_add_xdefend` | `repoPath` | steps to add the free XDefend in-app request guard in observe mode |

`xtarwall_check_app` and `xtarwall_scan_changes` require `DH_MCP_ALLOWED_ROOTS` to be set in the server environment: a path outside it returned `isError: true` and "repoPath is outside the roots allowed by DH_MCP_ALLOWED_ROOTS".

## Driven: status, a scan and a check

- `xtarwall_status` returned `model.mode: mock` with `keyPresent: false` and the note "no model key set: mock/static mode, $0"; `budget: none (DH_RUN_BUDGET_CENTS unset)`; `activeTests: off (passive only)`; `brain.consent: not_asked`; brain limits of **20** checks per repo per day and **3** repos per install per day; `ledger.key: ephemeral`; and a warning that without `DH_KEY_DIR` the ledger is signed with a key that lives only as long as the process.
- `xtarwall_scan_changes` on a one-commit demo repo with one new file returned `mode: static`, `against: HEAD`, `changed.count: 1` (`server.js`), all four finding counters at **0**, an empty findings list and the notes "no candidates configured (DH_CANDIDATES): change summary only, nothing assessed" and "model: no key, offline mock ($0)". The ledger read `2 events: 2 content-checked, 0 compacted`.
- `xtarwall_check_app` on the same demo returned "framework not recognised, no known sign-in library found, 0 routes", zero routes touching money, credits, an AI model or customer data, and "Suspected weak spots: 0. That is not proof there are none." It adds that offline checks ran and that the free Xtarwall brain needs one `xwatch brain allow` consent.
- `xtarwall_get_findings` returned an empty list with the redaction note; `xtarwall_explain_finding` on `f1` returned `isError: true` and "not_found: no such finding in the last scan".

## Limits and defects, measured

- Passive by default: `activeTests` is off until the user consents per target, and the free brain is `not_asked` until `xwatch brain allow` is run.
- No model key means mock/static mode ($0): the pass measured plumbing, not detection quality. A trivial demo app with no routes is not a test of the rules.
- One output defect: the closing upsell block in `xtarwall_check_app` returns backslash-escaped Markdown (`XGuard \(prove, early access\)&\#58;` and `xtarwall\.com/products/`) and an escape like `XWATCH\_NO\_TIPS=1`, which a plain-text MCP client renders literally.
- The ledger is ephemeral by default; set `DH_KEY_DIR` to sign it across runs.
- Vendor licensing: XWatch is AGPL-3.0 and free; the site lists XGuard from US$29 a month, XShield from US$49 and XDefeat from US$79, and quotes a benchmark of 195 attack types with 161 proven by real attack (vendor claim, not re-run here).

## Where this earns its place

The catalog's closest neighbour is [Vibe Shield MCP](/hermes/mcp/servers/external/vibe-shield-mcp/), a static scanner with a rule catalogue and an agent-surface audit. XWatch takes a different angle: a change-aware scan before a push or deploy, a route mapper, and a rule that an alert is raised only on a finding a test reproduced, with an in-app guard (XDefend) as the next step. It also runs as a CLI and a GitHub Action, and the MCP server is the same tool surface over stdio.

## Verification

- `npx -y @xtarwall/xwatch mcp`: stdio `initialize` answered on protocol 2025-06-18 as `xwatch` 0.2.5; `tools/list` returned **6** tools.
- Six `tools/call` requests answered: status, check_app (twice, one refused outside allowed roots), scan_changes, get_findings and explain_finding; outputs quoted above.
- npm `@xtarwall/xwatch` version **0.2.5**; Official MCP Registry `io.github.xtarwall/xwatch` 0.2.5, published 2026-12-19T14:17:30Z.
- No account was created; no model key was set.

## Frequently asked

### Do I need an API key or a model key for XWatch?
No. The server started with no key in mock/static mode at $0; a model key is optional and a budget is refused until set.

### Does XWatch run attacks on my app?
No by default. Active tests are off and require consent per target; `xtarwall_check_app` says itself that no attacks are run.

### What does an alert mean?
The listing says an alert is raised only on a finding a test reproduced ("no exploit, no alert"); `xtarwall_get_findings` returns findings without proof of concept, target or evidence, which stay in the signed ledger.

### Can I limit which folders the server reads?
Yes. `DH_MCP_ALLOWED_ROOTS` set in the server environment gates the repo paths; a path outside the roots returned `outside_allowed_roots`.

### What licence is XWatch under?
AGPL-3.0, free and open source; the companion XDefend guard is Apache-2.0.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 20, 2026 (Night)](/hermes/mcp/sweeps/sweep-december20-2026-night)
- [Vibe Shield MCP - The Scan Before an Agent Says Done](/hermes/mcp/servers/external/vibe-shield-mcp/)
