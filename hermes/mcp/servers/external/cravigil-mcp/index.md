---
title: "CRAVigil MCP - EU Cyber Resilience Act SBOM Checks"
description: "Scores a CycloneDX or SPDX SBOM for EU CRA readiness and computes Article 14 CISA KEV reporting deadlines."
category: "Compliance"
stars: "mcpservers.org canonical addition, December 19, 2026"
added: 2026-12-19
source: "mcpservers.org canonical addition (servers/17, 2026-12-19) and https://cravigil.zybric.com/mcp initialized, listed and driven on 2026-12-19; cravigil.zybric.com/pricing read the same day; Official MCP Registry io.github.coobeet/cravigil 1.0.0 isLatest"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, compliance, cyber-resilience-act, cra, sbom, cve, kev, eu, remote]
last_updated: "2026-12-19"
---

# CRAVigil MCP

**Score an SBOM against EU Cyber Resilience Act readiness and German BSI TR-03183-2, and compute the Article 14 24-hour and 72-hour reporting deadlines from a CVE and an awareness time. Three tools answer anonymously; two account tools need OAuth 2.1.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://cravigil.zybric.com/mcp
Auth:          None for the three anonymous tools; OAuth 2.1 (scope mcp) for account tools
Tools:         5 (SBOM readiness, BSI scoring, KEV 24h obligation, monitored assets, obligations)
Registry:      io.github.coobeet/cravigil 1.0.0 (Official MCP Registry, isLatest)
Category:      Compliance
```

## The handshake, measured

`initialize` at `https://cravigil.zybric.com/mcp` answered **HTTP 200** on protocol **2025-06-18** as `CRAVigil MCP` **1.0.0**. The `instructions` string describes a read-only server for EU Cyber Resilience Act (Regulation (EU) 2024/2847) SBOM readiness, German BSI TR-03183-2 v2.0 scoring and Article 14 CISA KEV and ENISA EUVD 24-hour reporting obligations; the three tools `check_cra_sbom`, `score_bsi_tr03183` and `check_kev_24h_obligation` are anonymous and stateless, while `list_cra_monitored_assets` and `list_cra_obligations` require OAuth 2.1 with scope `mcp`. `tools/list` answered **HTTP 200** with **5** tools, all marked read-only.

## Five tools

| Tool | What it does |
|---|---|
| `check_cra_sbom` | Accepts CycloneDX JSON, SPDX JSON or a supported lockfile and returns a CRA readiness score, grade, per-check scores, gaps and remediation steps |
| `score_bsi_tr03183` | Splits the same SBOM into BSI TR-03183-2 v2.0 minimum and additional requirements with a score and grade |
| `check_kev_24h_obligation` | Takes CVE ids, awareness time, EU-market status and exploitation status, checks live CISA KEV and ENISA EUVD feeds and returns the Article 14 deadlines |
| `list_cra_monitored_assets` | Workspace inventory (OAuth required: 401 without a token) |
| `list_cra_obligations` | Tracked Article 14 deadlines (OAuth required) |

## An SBOM driven: score 54, grade F on one component

`check_cra_sbom` was driven with a CycloneDX 1.5 document holding one component, `log4j-core` 2.14.1 with a purl. It answered **HTTP 200** with `ok: true`, `detected_format: cyclonedx`, `spec_version: 1.5`, `component_count: 1`, **score 54**, **grade F**:

| Check | Status | Score |
|---|---|---|
| Machine-readable SBOM format | pass | 15 / 15 |
| SBOM metadata completeness | warn | 3 / 10 |
| Unique identifiers (purl or CPE) | pass | 15 / 15 |
| Exact version pinning | pass | 10 / 10 |
| Cryptographic hash integrity | fail | 0 / 15 |
| Dependency graph, direct vs transitive | fail | 0 / 10 |
| License metadata | fail | 0 / 5 |

The four gaps returned were `sbom-metadata` (missing creation timestamp and creator, 30% coverage), `cryptographic-hashes` (0 of 1 components carry a SHA-256, SHA-384 or SHA-512 hash), `dependency-graph` (no dependencies relation) and `license-metadata` (0 of 1). `score_bsi_tr03183` on the same payload returned **54** and grade **F** with `minimum_requirements_met: false` and one additional requirement failing (`license-metadata`).

## The Article 14 clock driven

`check_kev_24h_obligation` with `cve_ids: ["CVE-2021-44228"]`, `placed_on_eu_market: true`, `actively_exploited: true` and an awareness timestamp of 2026-12-19T08:00:00Z returned **HTTP 200**:

- `inCisaKev: true`, `kevDateAdded: 2021-12-10`, `kevDueDate: 2021-12-24`, `euvdExploited: false`, `euvdId: null`, `feed_status: ok`.
- `obligation_status: mandatory_24h_early_warning`, `triggers_24h_early_warning: true`.
- Deadlines: **24h early warning** due 2026-12-20T08:00:00Z, **72h vulnerability notification** due 2026-12-22T08:00:00Z, **14-day final report** reference 2027-01-02T08:00:00Z.
- The rationale cites EU CRA Article 14(1)-(2) and the reporting channel is the ENISA Single Reporting Platform (SRP) and the designated CSIRT; the recommended actions name the Article 14(2)(a), (b) and (c) filings and a CycloneDX VEX statement.

The two account tools returned JSON-RPC `-32001` stating the tool requires OAuth 2.1 authentication.

## Plans and pricing

Read on `https://cravigil.zybric.com/pricing` on 2026-12-19 (USD, Creem as merchant of record):

- **Forever Free $0/mo** for testing CRA readiness on a first repo or open-source maintenance, plus the zero-signup SBOM checker.
- **Starter $49/mo** and **Pro $129/mo** for private repos, monitoring and the Article 14 workflow.
- **Founding Annual Pro $299/yr** for the first 50 teams (listed as $1,548/yr at the full annual Pro rate), covering 15 private repositories.
- The site states Article 14 has been active since 11 September 2026 and that the three anonymous tools need no signup.

## Where this earns its place

EU compliance coverage in the catalog names the frameworks ([ISMS Copilot](/hermes/mcp/servers/external/isms-copilot-mcp/), which lists the Cyber Resilience Act among its regulations) and the AI Act explainer ([EU AI Act Explorer](/hermes/mcp/servers/external/eu-ai-act-explorer-mcp/)). CRAVigil is the first server built for Article 14 itself: it turns an SBOM into a deterministic readiness score with the exact missing fields, and it turns a CVE plus an awareness timestamp into the 24-hour, 72-hour and 14-day deadlines with the reporting channel named. Used beside [DoraFolio MCP](/hermes/mcp/servers/external/dorafolio-mcp/) it covers two EU filings an operator faces in the same quarter.

## Verification

- `initialize` and `tools/list`: **HTTP 200** on 2026-12-19 at `https://cravigil.zybric.com/mcp`; `serverInfo` `CRAVigil MCP` 1.0.0, protocol 2025-06-18, **5** tools.
- `check_cra_sbom` on a one-component CycloneDX 1.5 payload: **HTTP 200**, score 54, grade F, 7 checks with the scores quoted above.
- `score_bsi_tr03183` on the same payload: **HTTP 200**, score 54, grade F, minimum requirements not met.
- `check_kev_24h_obligation` on CVE-2021-44228: **HTTP 200**, CISA KEV match, mandatory 24-hour early warning with the three deadlines quoted.
- `list_cra_monitored_assets` and `list_cra_obligations`: JSON-RPC `-32001`, OAuth 2.1 required.
- Official MCP Registry `io.github.coobeet/cravigil` 1.0.0 `isLatest`.
- No account was created; every call used the anonymous tools.

## Frequently asked

### Do I need an account to check an SBOM?

No. `check_cra_sbom`, `score_bsi_tr03183` and `check_kev_24h_obligation` answered anonymously. The workspace inventory and tracked obligations need OAuth.

### What does Article 14 require?

For an actively exploited vulnerability in a product with digital elements placed on the EU market: a 24-hour early warning to the designated CSIRT and ENISA SRP, a 72-hour vulnerability notification, and a final report within 14 days of a corrective or mitigating measure.

### Which SBOM formats are accepted?

CycloneDX JSON (1.4 and 1.5+), SPDX JSON (2.2 and 2.3+) and several lockfiles, including package-lock.json, pnpm-lock.yaml, Cargo.lock, go.mod and requirements.txt.

### How is the BSI score different from the CRA score?

`score_bsi_tr03183` splits the assessment into BSI TR-03183-2 v2.0 minimum requirements and additional requirements and returns `minimum_requirements_met`, while `check_cra_sbom` returns one CRA readiness score with per-check detail.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 19, 2026 (Night)](/hermes/mcp/sweeps/sweep-december19-2026-night)
- [DoraFolio MCP](/hermes/mcp/servers/external/dorafolio-mcp/)
- [ISMS Copilot MCP](/hermes/mcp/servers/external/isms-copilot-mcp/)
- [EU AI Act Explorer MCP](/hermes/mcp/servers/external/eu-ai-act-explorer-mcp/)
