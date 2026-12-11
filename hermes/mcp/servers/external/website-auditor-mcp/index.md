---
title: "Website Auditor MCP - AI Visibility Graded, Engine by Engine"
description: "A 0-100 AI-visibility score across six assistants, a full site audit, a competitor comparison and a weekly tracker, exposed to an agent as twenty tools."
category: "Marketing"
stars: "1 (SpikeyCoder/website-auditor-mcp, MIT)"
added: 2026-12-11
source: "mcpservers.org /servers/spikeycoder/website-auditor-mcp, lastmod 2026-12-11T04:16:53Z; POST initialize and tools/list on https://claude-mcp.website-auditor.io/mcp plus tools/call get_sample_audit and get_ai_visibility, read 2026-12-11 between 10:00Z and 10:30Z; protected-resource metadata at /.well-known/oauth-protected-resource"
relevance: "★★★"
tags: [mcp, discovery, sweep, night, geo, ai-visibility, seo, audits, remote-mcp]
last_updated: "2026-12-11"
---

# Website Auditor MCP

**The question a business owner actually asks is not "where do I rank", it is "does ChatGPT recommend me".** This server answers that second question with a number, splits the number by assistant, and keeps a weekly series behind it. It is the audit half of AI visibility, reachable from any MCP client.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://claude-mcp.website-auditor.io/mcp
Auth:          account connection (OAuth); one tool works with no credential at all
Tools:         20
Protocol:      2025-06-18
Server:        website-auditor 1.0.33
Scopes:        audit, openid, email
Repository:    SpikeyCoder/website-auditor-mcp (MIT, 1 star)
Pricing:       3 audits a month free on a connected account with no plan; Pro $49 per month
```

## The handshake, measured

`initialize` with no credential answered **200** as **website-auditor** version **1.0.33** on protocol **2025-06-18**, declaring tools and prompts, both with `listChanged`. `tools/list` returned **20** tools in one pass.

The 401 that arrives on a real domain is not a defect, it is the design: the connector is account-bound rather than key-bound. `get_ai_visibility` on **corpusiq.io** with no credential returned **401** `invalid_token` in **132 ms** with the message *"Sign in to Website Auditor to use this tool. Already connected an account and still seeing this? Start a new chat and ask there (a chat begun before connecting may not use the connection)."* The protected-resource document at `/.well-known/oauth-protected-resource` answered **200** naming the resource, the authorization server **api.website-auditor.io** and the three scopes; the authorization-server document is **404** at the MCP host, so discovery has to follow the `authorization_servers` field rather than append a suffix.

| Tool | What it does |
|---|---|
| `get_ai_visibility` | Current 0-100 score with a per-engine split across ChatGPT, Perplexity, Claude, Gemini, Microsoft Copilot and Google AI Overviews, plus the competitor named in your place, `recommendation_gap` and `stance_counts` |
| `run_audit` | A full one-time audit: AI visibility, crawlability and markup, security, performance, top issues and a shareable report URL |
| `get_changes` | What moved since the last snapshot that asked the same question, overall and per engine, with a note naming which engines answered each |
| `compare_competitors` | Head-to-head AI visibility against named competitors |
| `track_site`, `untrack_site`, `list_tracked_sites`, `get_monitoring_status` | The weekly series: start and stop tracking, list what is tracked, summarise how it is doing |
| `get_benchmark` | Visibility against the industry and location |
| `get_recommendations`, `generate_schema` | Prioritised fixes, and JSON-LD generated for the site |
| `list_fixes`, `get_fix_facts`, `get_fix`, `confirm_facts`, `check_fix` | A fix pipeline: which fixes are needed, the facts they are written from, the finished fix with paste steps, owner confirmation, and a live check that it landed |
| `get_gtm_plan`, `get_report` | A go-to-market plan grounded in citation evidence, and a shareable report plus badge snippet |
| `get_upgrade_status` | The caller's own plan standing |
| `get_sample_audit` | A complete fixed sample report, no key, no network, no account |

## Two calls driven

**The sample, at 10:24Z.** `get_sample_audit` answered **200** in **151 ms** with `"is_sample": true` for **example.com** and the note that it is fixed data, not a live audit. The shape is the useful part: a summary of **20** tests, **16** passed, **2** failed, **2** warnings and a **80%** pass rate, then per-test rows carrying `test_id`, `module`, `status`, `severity`, `url`, `details` and a `recommendation`. Two failures were shown in full, a missing `Strict-Transport-Security` header marked **high** and a **404** on `/old`, each with its own one-line fix.

**The paywall, at 10:24Z.** `get_ai_visibility` on a real domain returned the **401** above. The sample note carries the commercial terms in the vendor's own words: **3** audits a month free on an account connected through Claude with no plan, and Pro at **$49** a month adding weekly tracking.

## Why this matters for operators

- **The score has engines behind it, not questions.** A split by ChatGPT, Perplexity, Claude, Gemini, Copilot and Google AI Overviews tells a business whether the gap is one assistant or all of them, which decides whether the fix is content or distribution.
- **The competitor column is the commercial fact.** Being absent is normal; being absent while a named rival is recommended is the problem worth spending money on, and `recommendation_gap` puts points on it.
- **A weekly series turns a check into a trend.** `get_changes` only compares snapshots that asked the same question, and says so when it cannot, which is the honest form of a movement number.
- **Fixes come out finished.** `get_fix` returns the paste-ready fix for the platform the site runs on and `check_fix` verifies it is live, so the loop closes inside the conversation instead of in a ticket.

## Limits recorded

- **Nothing paid was driven.** The account surface was not connected for this pass, so this page quotes no score for any real domain and no audit finding of ours. The only measured output is the fixed sample.
- **One tool answers without a credential, and it is a sample.** `get_sample_audit` is fixed data for example.com by its own admission; it is a contract preview, not evidence about a site.
- **The score is a snapshot of a moving answer set.** The tool's own text separates `places` measurement from the citywide score, marks areas `not_measured` rather than **0**, and flags partial runs `partial: true`. Two runs a week apart can differ because the engines' answers differ, not only because the site changed.
- **A single-maintainer repository and a thin wrapper.** The GitHub repo carries **1** star, was created **2026-07-01** and pushed **2026-12-11**. By the vendor's own description the server is a thin authenticated wrapper over the Website Auditor API, so correctness lives in the hosted service, not in the open code.
- **`get_changes` will often have nothing to compare.** Its description states `competitor_changes`, `new_issues` and `resolved_issues` are always empty, so a change report is a score delta rather than a work queue.
