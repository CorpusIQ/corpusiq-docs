---
title: "Loopthink Google Ads MCP - One Ads Gate for a Whole Team"
description: "Google Ads over MCP as a shared team workspace: read-only reports and GAQL queries, per-role permissions, masked fields and an audit trail."
category: "Marketing"
stars: "n/a (hosted gateway; free for two connectors, Pro EUR 19 a month)"
added: 2026-12-09
source: "the mcp.so /feed card for google-ads-by-loopthink created 2026-12-09T18:42Z and its detail page read at 21:20 MST; https://www.loopthink.ai/connect/google-ads and https://www.loopthink.ai/pricing read the same hour (tools, role matrix, masking, setup, prices); POST initialize on https://mcp.eu.loopthink.ai/chatgpt/google-ads answering 401 invalid_token; the protected-resource path on the host root answering 403 with an AWS API Gateway style body"
relevance: "★★"
tags: [mcp, discovery, sweep, evening, google-ads, ppc, gaql, marketing, team-gateway, roles, field-masking, audit-log, oauth, remote-mcp, eu-hosted]
last_updated: "2026-12-09"
---

# Loopthink Google Ads MCP

**Google's own Ads MCP server is a good tool with a quiet assumption inside it: it runs on one laptop, under one person's Google credential, for one person. That is fine for a freelancer and wrong for a team, where three people ask the same campaign question and only one of them should see the customer IDs.**

Loopthink wraps Google Ads in a workspace: one connector URL, a server per connection, per-person OAuth, a role matrix that decides which tool each role may call, masked fields set once for everyone, and every call in an audit log. This entry covers the Google Ads connector; the same gateway carries HubSpot, Salesforce, Stripe, GA4, Search Console, GitHub, PostgreSQL and a generic REST connector.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://mcp.eu.loopthink.ai/chatgpt/google-ads (per-workspace URL)
Auth:          OAuth 2.1 authorization code, Google Ads scope + the workspace grant
Tools:         list accounts, report, GAQL query, field metadata, write actions (off by default)
Price:         Free (1 person, 2 connectors, 1,000 calls a month), Pro EUR 19, Team EUR 49
```

## The handshake, measured

`POST https://mcp.eu.loopthink.ai/chatgpt/google-ads` with a JSON-RPC `initialize` and no credential answered **401** with `content-type: application/json` and the body `{"error":"invalid_token","error_description":"A valid bearer token is required"}`. Like several hosted gateways, this refusal carries **no `WWW-Authenticate` header**, so a client cannot discover OAuth from the challenge alone.

The discovery documents are not at the host root either: `https://mcp.eu.loopthink.ai/.well-known/oauth-protected-resource` answered **403** with `{"message":"Missing Authentication Token"}`, an AWS API Gateway style refusal rather than a document. That is consistent with the product's model - the addressable unit is one workspace's connector URL, printed by the console after the connection exists, and the OAuth client is detected by the assistant from that URL. The practical consequence is recorded as a limit below: the bootstrap is the console-issued URL, not a well-known path.

## What the connector can do

The publisher's page is the reference; the endpoint publishes no tool list without a token, so this is declared rather than driven.

| Tool | What it does |
|---|---|
| List accessible accounts | The Google Ads accounts the workspace ticked, per role |
| Report per account | Performance reporting for a chosen account over a chosen period |
| Query per account (GAQL) | Raw Google Ads Query Language against an account, restricted by role |
| Field metadata | The fields available to the other tools, so an agent can build a valid query |
| Write actions | Present but **off by default** for every role |

The roles are the part worth reading. In the same table, Marketing may use list, report, query and field metadata; Finance may list and report but **may not** run GAQL queries; Management may list and report and may not query or see field metadata; and **no role** may use write actions unless the workspace turns them on. Masked for every role: user emails in change history, and the customer IDs of accounts nobody ticked. The setting is made once per server and every user in every client gets exactly that policy.

The published example is the shape of a real answer: "Which search terms spent more than EUR 100 last week without a single conversion?" returned through the tool `acct_7043912886_report` - three search terms, **EUR 444** last week and **0** conversions - marked read-only and logged.

## Why this matters for operators

- **The permission problem sits at the gateway, not in the prompt.** A role matrix that a server enforces is the difference between "the assistant was told not to" and "the call was refused".
- **Query language is the most dangerous tool, and it is gated separately.** GAQL can reach any field the account exposes, so allowing reports to Finance while withholding raw queries is a sensible default that most connectors do not offer.
- **Field masking is set once.** Customer IDs of unticked accounts and user emails in change history are masked for everyone, which matches how a media agency actually works: reports for many clients, one shared assistant.
- **One credential per person, not one credential per team.** Each colleague connects with their own Google account and every call runs as them, so removing a person removes their access rather than rotating a shared key.
- **It divides the work with the Google Ads entries already here.** [Markifact](/hermes/mcp/servers/external/markifact-google-ads-mcp/) puts a human approval step on every write; [LoomaScale](/hermes/mcp/servers/external/loomascale-google-ads-mcp/) is a full campaign operator with guardrails. Loopthink's subject is who may ask what, across a team and several systems.

## Limits recorded

- **Nothing was authenticated and nothing was driven.** The OAuth flow needs a Google Ads account and a workspace, neither of which a sweep holds; the tool behaviour above is the publisher's, and the only measured facts are the two refusals.
- **Write actions being "off by default" means they exist.** The connector is not read-only by capability, only by configuration, so the guarantee is a setting an admin can change rather than a missing tool.
- **The bootstrap is the workspace URL.** No `WWW-Authenticate` header and no root-level discovery document, so a client must be given the console URL instead of deriving it from the host.
- **The Google Ads connector is one of many, and prices are per workspace.** Free covers **1** person, **2** connectors and **1,000** calls a month; Pro is **EUR 19** a month with every connector and **25,000** calls; Team is **EUR 49** a month for **10** people with **100,000** calls and your own REST API and SQL; Enterprise from **EUR 299**. Roles per person and field masking start at Pro.
- **The connector path is shared across clients.** The published URL carries a `/chatgpt/` segment for Claude, Cursor and the rest as well; it is the workspace route, not a ChatGPT-only one, which is easy to misread from the address.
- **Vendor claims are recorded as claims.** The page lists ISO 27001, EU hosting and a sovereignty whitepaper, and the server is in the official registry as `ai.loopthink/google-ads` with a Glama listing; none of that was independently audited here.

## Connect it

In the Loopthink console, create a workspace, add a server, choose Google Ads, press Connect Google account, tick the accounts the team may report on, then copy the workspace connector URL into the assistant's custom-connector form. Each colleague then connects once with their own Google account.
