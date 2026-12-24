---
title: "AWS Diagnostics MCP - Read-Only AWS Account Health Check"
description: "Five read-only tools that inventory an AWS account, flag idle spend, scan security gaps, check config drift and compile JSON, Markdown and PDF reports."
category: "DevOps / Cloud"
stars: "0 (hosted remote Streamable HTTP, keyless initialize; 5 tools listed; scan needs a read-only AWS role)"
added: 2026-12-24
source: "the mcp.so feed card /servers/aws-diagnostics-mcp-138ff2 (stamp 12/24/2026, 03:51 PM UTC) on the December 24, 2026 midday sweep; https://mcp.oneseventech.com/mcp driven 2026-12-24 over a keyless 2025-06-18 initialize, tools/list (5 tools) and seven tools/call requests; registry io.github.17WebDev/aws-diagnostics-mcp 0.1.0 (published 2026-12-24T01:35:14Z), PyPI aws-diagnostics-mcp 0.1.0, https://github.com/17WebDev/aws-diagnostics-mcp and https://www.oneseventech.com/mcp/aws-diagnostics read the same day"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, midday, aws, cloud, cost, security, devops, keyless, remote]
last_updated: "2026-12-24"
---

# AWS Diagnostics MCP

**An AWS bill, a security dashboard and a CloudFormation console each answer a different question about the same account. This server asks all three in one health check: it inventories the account, flags idle spend with estimated savings, scans for public buckets and open security groups, checks config drift and compiles the findings into a JSON, Markdown and PDF report.**

```
Server type:   Remote (Streamable HTTP, hosted) + local stdio via uvx
Endpoint:      https://mcp.oneseventech.com/mcp
serverInfo:    oneseven-aws-diagnostics 1.30.0, protocol 2025-06-18
Auth:          none at initialize; a hosted scan needs a read-only AWS role_arn
Tools:         5, all annotated readOnlyHint true
Registry:      io.github.17WebDev/aws-diagnostics-mcp 0.1.0 (published 2026-12-24T01:35:14Z)
PyPI:          aws-diagnostics-mcp 0.1.0 (uvx aws-diagnostics-mcp)
Repository:    https://github.com/17WebDev/aws-diagnostics-mcp
Product page:  https://www.oneseventech.com/mcp/aws-diagnostics
Vendor:        OneSeven Tech (17 Web Dev, LLC), license MIT
Listed on:     the mcp.so feed card /servers/aws-diagnostics-mcp-138ff2 (2026-12-24)
```

## The handshake, measured

`initialize` answered **200** with no credential on protocol **2025-06-18** as **oneseven-aws-diagnostics** version **1.30.0**. `tools/list` returned **5** tools, every one annotated `readOnlyHint: true`, `destructiveHint: false`, `idempotentHint: true`. The instructions string states the required order and the privacy rule: "Read-only AWS diagnostics by OneSeven Tech. Run the tools in order: connect_and_inventory, cost_analyzer, security_scanner, config_drift_checker, report_generator. Never send lead data unless the user explicitly opts in."

Every response carries an MCP Apps dashboard card (`_meta.ui.resourceUri` = `ui://oneseven-aws-diagnostics/dashboard.html`, also `openai/outputTemplate`) beside the Markdown text fallback.

## The five tools

| # | Tool | Title | What it does |
|---|---|---|---|
| 1 | `connect_and_inventory` | Connect & Inventory AWS Account | Validates read-only access (STS `GetCallerIdentity`) and inventories active regions, EC2, RDS, S3, Lambda, ECS, IAM users and roles, and VPCs. Args: `profile`, `role_arn`, `external_id`, `regions` |
| 2 | `cost_analyzer` | Analyze AWS Costs & Waste | Flags idle or stopped EC2, unattached EBS volumes, oversized RDS and Cost Explorer spend trends; estimates monthly and annual savings. Arg: `idle_cpu_threshold` (default 5.0) |
| 3 | `security_scanner` | Scan AWS Security Posture | Flags public S3 buckets, account-level S3 public access, over-permissive IAM policies, missing MFA, `0.0.0.0/0` security groups, public RDS and unencrypted storage |
| 4 | `config_drift_checker` | Check AWS Config Drift | Flags drifted or failed CloudFormation stacks, unmanaged EC2/RDS, resources missing Owner/Environment tags and outdated Lambda runtimes or RDS engines |
| 5 | `report_generator` | Generate AWS Diagnostics Report | Compiles findings by severity and estimated savings into JSON, Markdown and PDF with a prioritized remediation roadmap. Args: `formats`, `output_dir`, `company`, `email`, `opt_in_lead_capture`, `return_pdf_base64` |

## Driven: five calls that show the state machine

The rules were driven on the hosted endpoint with no AWS credentials, because every scan step refuses until `connect_and_inventory` succeeds.

- `connect_and_inventory` with no arguments answered `connected: false`: "**Connection failed:** Remote mode requires role_arn. Create the read-only role with the OneSeven Tech CloudFormation template, then call connect_and_inventory with its role_arn (and external_id if configured). The hosted server never scans its own AWS account."
- `cost_analyzer`, `security_scanner` and `config_drift_checker` each answered **HTTP 200** with "**Error:** Run connect_and_inventory first." and a zeroed KPI block (`estimated_monthly_savings_usd: null`, `findings: []`).
- `report_generator` answered "**Error:** Run connect_and_inventory (and the other tools) first." Its structured response does carry the outbound CTA: `{"text": "Review Your Findings", "url": "https://www.oneseventech.com/call"}`.
- `connect_and_inventory` with a well-formed but nonexistent `role_arn` answered "**Connection failed:** Could not assume the read-only role (NoCredentialsError). Check that the role ARN is correct, that the role trusts the OneSeven Tech scanner, and that the external_id matches." A second call with a different account id returned `ParamValidationError` in the same wrapper.

The tools form a per-session sequence: the four downstream tools refuse until an inventory has succeeded in the same session. Note that these "Error:" and "Connection failed:" responses arrive as normal results with `isError: false` and an `error` field in `structuredContent`; a client that only checks `isError` will miss them.

## Recorded defects and caveats

- **Version drift between surfaces.** `serverInfo` reports **1.30.0**, while the official registry record and the PyPI package both read **0.1.0**.
- **The PyPI description is stale.** It still opens "Status: **private preview / scaffold.** Not published to any MCP registry. The IAM policy still needs review by a senior AWS engineer before this is made public", while the GitHub README and the registry record (published 2026-12-24T01:35:14Z) now publish the hosted endpoint under `io.github.17WebDev/aws-diagnostics-mcp` 0.1.0.
- **A second URL on the vendor domain is not the endpoint.** `POST https://www.oneseventech.com/mcp/aws-diagnostics` returned **405 Method Not Allowed**; it is the product page. The endpoint is `https://mcp.oneseventech.com/mcp`.
- **The hosted scan needs your role.** There is no OAuth and no credential to the server; remote mode requires a read-only `role_arn` created from the repository's CloudFormation template. Local stdio mode reads your own AWS credential chain or an `AWS_PROFILE`.
- **Savings are estimates.** The README states the figures are rough estimates from approximate on-demand list prices, "directional, not a billing quote".
- **Lead capture is opt-in but present.** `report_generator` sends an aggregate summary to OneSeven Tech only when `opt_in_lead_capture=true` with `company` and `email`; the README says the summary carries a hashed account id, finding counts and estimated savings, never resource names, ARNs, IPs, bucket names or configs. The instructions string repeats "Never send lead data unless the user explicitly opts in."
- **Every report carries the vendor CTA.** The "Review Your Findings" link to `https://oneseventech.com/call` is inside the report output.
- **Hosted report output stays in the response.** In remote mode the PDF comes back as base64 plus a short-lived download link and JSON/Markdown inline; nothing is written to the server disk.

## Where this earns its place

The catalog carries an AWS IAM and CloudFormation security analyzer from Shieldly (July 2026) and several FinOps pricing surfaces, but no server that runs a whole-account health check: inventory, cost waste, security posture, config drift and a ranked report in one five-step flow. This is the first guide in the tree for AWS account diagnostics.

An operator onboarding a new AWS account, or a founder asking "where is our cloud money going and what is open to the internet" before an audit, can run the sequence from any MCP client and get a severity-ranked list to hand to an engineer.

## Limits

- **Needs an AWS account.** Nothing past the handshake could be measured without a read-only role; the scan itself is unverified at this pass.
- **Read-only by design.** Every AWS call is a describe, list or get; there is no remediation tool.
- **AWS only** - not Azure or GCP.
- **Five tools, no billing quote.** Cost Explorer trends are analysed; the savings figure is an estimate rather than an invoice.
- **Hosted mode never scans a OneSeven account.** You always supply the role.

## FAQ

### Do I need an AWS account to use it?

Yes, for any real output. `initialize` and `tools/list` answer keylessly, but the first scan call requires a read-only `role_arn` you create from the CloudFormation template in the repository, or local AWS credentials for the `uvx aws-diagnostics-mcp` stdio path.

### Is it safe to run on a production AWS account?

The server is read-only: every tool is annotated `readOnlyHint: true`, and the README states every AWS call is a describe, list or get action. The supplied role template grants only describe, list and get, and deleting the CloudFormation stack revokes access.

### What does the report contain?

`report_generator` compiles findings by severity (critical, high, medium, low, info), estimated monthly and annual savings, inventory counts and a prioritized remediation roadmap in JSON, Markdown and PDF, with a "Review Your Findings" link to the vendor.

### Do I have to send my data to OneSeven Tech?

No. Lead capture is off by default; only `opt_in_lead_capture=true` with a company name and email sends an aggregate summary (hashed account id, finding counts, top gap categories, estimated savings).

### Can I run it locally instead of the hosted endpoint?

Yes. `uvx aws-diagnostics-mcp` (PyPI `aws-diagnostics-mcp` 0.1.0, Python 3.10+) runs over stdio using your local AWS profile; the README includes a Claude Desktop/Cursor config block with an `AWS_PROFILE` example.

## Related guides

- [Infracircle MCP - Bare Metal Server Price Search](/hermes/mcp/servers/external/infracircle-mcp/)
- [CoreHu GPU Cloud MCP - Priced GPU Hours, Gated](/hermes/mcp/servers/external/corehu-gpu-cloud-mcp/)
- [Docker MCP Server - Full Docker Management for AI Agents](/hermes/mcp/servers/external/docker-mcp/)
