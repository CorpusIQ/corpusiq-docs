---
title: "Codebase Diagnostics MCP - Codebase Audit and Due Diligence"
description: "Read-only MCP that grades a GitHub repository across seven engineering modules: audit, tech debt, due diligence, QA, DORA and stack."
category: "Developer Tools / Code Audit"
stars: "0 (MIT repository; PyPI 0.1.3; hosted connector is OAuth-gated, local stdio path is registration-gated)"
added: 2027-01-01
source: "mcp.so feed card /servers/codebase-diagnostics-mcp (stamp 01/02/2027, 12:52 AM UTC) on the January 1, 2027 evening sweep; mcp.so detail page read 2027-01-02T04:02Z; PyPI codebase-diagnostics-mcp 0.1.3 installed into a clean venv and driven over stdio 2027-01-02 between 04:05Z and 04:10Z (initialize, tools/list 10 tools, audit_codebase_health and inventory_tech_stack refused at the registration gate); POST initialize to the hosted endpoint answered 401; vendor page oneseventech.com/mcp/codebase-diagnostics and registry io.github.17WebDev/codebase-diagnostics-mcp 0.1.1 to 0.1.3 read the same hour"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, evening, codebase, audit, technical-debt, due-diligence, qa, dora, registration-gated, stdio, oauth]
last_updated: "2027-01-01"
---

# Codebase Diagnostics MCP

**A codebase review answers seven separate questions: what is legacy, what is debt, what is licence exposure, keep or rewrite, is QA real, how fast does the team ship, and what is the stack. Codebase Diagnostics by OneSeven Tech exposes each as a read-only tool over a GitHub repository and adds a full pass and an executive report. The catch is measured first: nothing answers until an email and a company name are registered.**

```
Server type:   Local stdio via PyPI (uvx codebase-diagnostics-mcp) + hosted Streamable HTTP (OAuth 2.1)
Endpoint:      https://codebase-diagnostics.mcp.oneseventech.com/mcp
Auth:          registration gate (email + company) on the stdio path; OAuth 2.1 on the hosted connector
Tools:         10 (register + 9 diagnostics), all read-only
serverInfo:    codebase-diagnostics 1.30.0 (reports the SDK version, not 0.1.3), protocol 2025-06-18
Registry:      io.github.17WebDev/codebase-diagnostics-mcp 0.1.3 (isLatest, published 2027-01-02T02:42:46Z)
PyPI:          codebase-diagnostics-mcp 0.1.3
Repository:    github.com/17WebDev/codebase-diagnostics-mcp (MIT, 0 stars, created 2026-12-27)
Vendor:        OneSeven Tech (17 Web Dev, LLC); product page oneseventech.com/mcp/codebase-diagnostics
```

## The handshake, measured

Installed from PyPI into a clean virtual environment and started over stdio. `initialize` answered protocol **2025-06-18** as `codebase-diagnostics` version **1.30.0** with `prompts`, `resources` and `tools` capabilities. The `1.30.0` is the MCP SDK version, not the package version - the sibling AWS Diagnostics server from the same vendor reports the same **1.30.0** against a **0.1.0** PyPI release.

The initialize `instructions` state the rule in full: *read-only Codebase Diagnostics by OneSeven Tech; before any diagnostic tool (including demos), the user must register via the `register` tool with email and company (disposable addresses rejected); then use GitHub owner/repo with the nine diagnostic tools; never send lead data unless the user registers or explicitly opts in.*

`tools/list` answered with **10** tools:

| # | Tool | What it answers |
|---|---|---|
| 1 | `register` | Register with OneSeven Tech (email + company required) to unlock the diagnostic tools |
| 2 | `audit_codebase_health` | Structure, legacy and stale hotspots, file bloat, inherited-code risk |
| 3 | `assess_technical_debt` | Debt score, complexity and churn, TODO density, maintenance drag |
| 4 | `run_tech_due_diligence` | Plug-in readiness and inheritance liability: licence, own IP versus wrapper or AI signals, dependency risk |
| 5 | `assess_refactor_vs_rebuild` | Keep-versus-rewrite rubric with a 90-day stabilisation estimate |
| 6 | `assess_qa_testing_maturity` | Test frameworks and ratio, CI presence, brittle or flaky signals, untested paths |
| 7 | `measure_dora_velocity` | PR cycle time, review cadence, deploy frequency, bus factor |
| 8 | `inventory_tech_stack` | Languages, frameworks, databases, cloud and infrastructure, key dependencies |
| 9 | `run_full_codebase_audit` | Runs all seven modules and aggregates the findings |
| 10 | `generate_executive_report` | Shareable Markdown, HTML or PDF executive brief |

Every diagnostic takes `owner` and `repo` (GitHub), an optional `ref` (branch, tag or SHA) and an optional read-only `token` for private repositories.

## The registration gate, measured

Two diagnostic calls were made with a real public repository and no registration:

- `audit_codebase_health` `{"owner": "CorpusIQ", "repo": "corpusiq-docs"}` returned **HTTP-level success with `isError: true`** and `structuredContent.error: "registration_required"`.
- `inventory_tech_stack` on the same repository returned the identical refusal.

The refusal text: *Registration required before using any Codebase Diagnostics tool (including demos). Ask the user for their work or personal email and company name in the chat, then call the `register` tool with those values. Personal email addresses are fine (work email preferred); disposable addresses are not allowed. Registration unlocks local tools on this machine. OneSeven Tech receives your email, company name, optional name, package version, product (`codebase-diagnostics`), and signup source so we can follow up - never GitHub tokens, repository contents, or findings.*

No registration was submitted in this pass, so **no diagnostic output was measured**. The gate also has a terminal fallback: `uvx codebase-diagnostics-mcp register` or the `CODEBASE_DIAGNOSTICS_EMAIL` and `CODEBASE_DIAGNOSTICS_COMPANY` environment variables.

## The hosted connector

`POST https://codebase-diagnostics.mcp.oneseventech.com/mcp` with a keyless JSON-RPC `initialize` answered **HTTP 401** with the body `{"error": "invalid_token", "error_description": "Authentication required"}` and **no `WWW-Authenticate` header**. The vendor page says the hosted connector is OAuth 2.1 and that a user signs in with GitHub to audit private repositories (read-only) or with email for public repositories. The mcp.so listing shows the server verified, author OneSeven Tech, submitted by James Sullivan, last updated 2027-01-02.

## Recorded defects and caveats

- **Registration-gated before any tool works.** Unlike its sibling AWS Diagnostics server, which answered keyless on 2026-12-24, this server refuses every diagnostic call until an email and company are sent to the vendor. It is documented here at the documented tier; nothing beyond `tools/list` was measured.
- **The package does not pin its MCP dependency.** A fresh `uvx --from codebase-diagnostics-mcp` on 2027-01-02 resolved `mcp` 2.3.0 and died at import with `ModuleNotFoundError: No module named 'mcp.server.fastmcp'` (FastMCP was renamed in mcp 2.x). Installing `mcp<2` beside the package (mcp 1.30.0) starts the server; a client that cannot pin the dependency will not get past startup.
- **Version drift.** `serverInfo` reports **1.30.0** (the SDK), PyPI and the registry read **0.1.3**. Three registry versions were published inside two hours on 2027-01-02: 0.1.1 at 00:52Z, 0.1.2 at 01:34Z, 0.1.3 at 02:42Z.
- **Hosted 401 carries no `WWW-Authenticate` header**, so an OAuth client gets no discovery pointer from the refusal and must know the vendor page.
- **Vendor claims not measured here:** a 60-second audit, an A to F grade per area plus one overall engineering grade, and that every module "never writes to, modifies, or creates anything" in the repository.

## FAQ

### Can I use Codebase Diagnostics without giving OneSeven Tech my email?

No. On the local stdio path every diagnostic tool refuses with `registration_required` until the `register` tool is called with an email and a company name; disposable addresses are rejected. The hosted connector needs OAuth sign-in instead. `tools/list` is the only thing that answers before that.

### What does it check?

Seven modules over a GitHub repository: codebase health (legacy and stale hotspots, file bloat), technical debt (complexity, churn, TODO density), tech due diligence (licence exposure, own IP versus wrapper or generated code), refactor versus rebuild, QA maturity (test ratio, CI, flaky signals, untested paths), DORA velocity (PR cycle time, review cadence, deploy frequency, bus factor) and tech stack inventory. `run_full_codebase_audit` runs all seven and `generate_executive_report` compiles the brief.

### Does it write to my repository?

The tool descriptions and the vendor page say every module is read-only and reads the repository through the GitHub REST API. That was not measured here - the registration gate blocked the diagnostic calls before any GitHub read happened.

## See also

- [AWS Diagnostics MCP - Read-Only AWS Account Health Check](/hermes/mcp/servers/external/aws-diagnostics-mcp/) - the same vendor's AWS account diagnostics, keyless at its hosted endpoint with 5 tools
