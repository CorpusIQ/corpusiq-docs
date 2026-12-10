---
title: "Post-Quantum Ready MCP - TLS Grading for the 2027 Deadline"
description: "Grades a website's TLS for post-quantum readiness with one live handshake, a 100-point rubric and the dated 2027 deadlines."
category: "Security"
stars: "n/a (hosted endpoint, keyless to every tool)"
added: 2026-12-10
source: "chatmcp/mcpso issue #9411 filed 2026-12-10T08:36:51Z; POST initialize, tools/list, check_domain and get_pq_deadlines on https://postquantumready.dev/mcp read 2026-12-10 between 10:07Z and 10:09Z"
relevance: "★★★"
tags: [mcp, discovery, sweep, night, security, tls, post-quantum, ml-kem, compliance, keyless, remote-mcp]
last_updated: "2026-12-10"
---

# Post-Quantum Ready MCP

**The cryptography migration has dates on it now, and most websites cannot say which side of them they are on.** This server performs a real TLS 1.3 handshake offering X25519MLKEM768, reads the certificate chain that comes back, and scores the result out of 100 against a published rubric. It also publishes the deadline list those scores are racing.

```text
Server type:   Remote, Streamable HTTP (also runs locally over stdio)
Endpoint:      https://postquantumready.dev/mcp
Auth:          none
Tools:         6
Protocol:      2025-03-26
Server:        io.github.nirholas/post-quantum-ready 1.2.0
Licence:       MIT
Operator:      postquantumready.dev (author @nichxbt)
```

## The handshake, measured

`initialize` with no credential answered **200** as **io.github.nirholas/post-quantum-ready** version **1.2.0**, and `tools/list` returned **6** tools: `check_domain`, `get_scoring_methodology`, `get_pq_deadlines`, `get_developer_docs`, `scan_repository` and `scan_source`. The split is the useful part. One tool touches the live wire, one publishes the rubric, one publishes the calendar, and two read source code rather than servers.

| Tool | What it does |
|---|---|
| `check_domain` | A live wire-level TLS 1.3 handshake offering X25519MLKEM768 plus certificate chain inspection, returned as a scored report |
| `get_scoring_methodology` | The complete 100-point rubric, letter-grade thresholds and the NIST, IETF, NSA and CA/B Forum references behind it |
| `get_pq_deadlines` | Dated post-quantum milestones that affect public websites, each with an action and a source URL |
| `scan_repository` | Downloads a public GitHub repository and scans its source and configuration for cryptography quantum computers break |
| `scan_source` | The same scanner over files you already have, passed as path and content |
| `get_developer_docs` | Integration guidance for the Streamable HTTP server, the versioned REST API and its OpenAPI contract |

## Two calls driven

**Our own domain, graded at 10:07:28Z.** `check_domain` on **corpusiq.io** returned **90/100 (A)** in a **1,369 ms** live probe with the verdict *"Post-quantum traffic, classical certificates"*: traffic encryption **60/60** with key exchange **X25519MLKEM768 (0x11ec)** negotiated on **TLSv1.3** at a **TLSv1.2** floor, forward secrecy enabled, static RSA rejected, and the server upgrading X25519-only clients through a HelloRetryRequest. Certificates scored **30/40**, and the deduction is specific: the leaf is **RSA-2048** with a **SHA-256 with RSA** signature, a **90-day** validity with **47 days** remaining, a chain of **4** certificates to **ISRG Root X1**, CAA restricted to `letsencrypt.org`, `pki.goog` and `sectigo.com`, and **DNSSEC not signed**. The probe resolved **216.150.16.193** to **Vercel**, and the report is addressable at `https://postquantumready.dev/corpusiq.io`.

The report separates what is done from what is left: *"Most important step you can take on the open web today"* is already taken on the traffic side, while public WebPKI post-quantum certificates do not exist yet. Its next step is **RSA-3072 or P-384**, with issuance kept automated so the switch to Merkle Tree Certificates can happen when browsers support them, and it notes that **ML-KEM-1024** groups are not offered, which matters only to CNSA 2.0 customers.

**The calendar the score is racing.** `get_pq_deadlines` returned a dated list with actions and sources:

| Date | Body | What it requires |
|---|---|---|
| 2026-12-10 | Apple | Root Program v2.1 bans P-256 subordinate CAs, with 2027 cutoffs behind it |
| 2027-01-01 | NSA / CNSS | CNSA 2.0 required in new US national-security acquisitions |
| 2027-01-13 | GitHub | `ssh-rsa` SHA-1 signatures and DH-GEX drop; use `rsa-sha2-256/512` or Ed25519 |
| 2027-01-15 | Apple | P-256 CA keys may no longer sign subscriber certificates |
| 2027-02-10 | Let's Encrypt | 64-day certificates begin; ACME client must renew automatically and support ARI |
| 2027-02-23 | Microsoft | Windows reportedly removes P-256 roots from its trust store |
| 2027-03-15 | Chrome, Edge and Apple | Every chain through a P-256 CA is distrusted; re-issue on RSA or P-384 |
| 2027-03-19 | CISA and NIST | CBOM minimum elements due under EO 14412 |
| 2027-07-01 | Google Chrome | Quantum-resistant Root Program targets Merkle Tree Certificates |

## Why this matters for operators

- **The score is a live measurement, not a questionnaire.** The A grade comes from bytes on the wire and a chain that was actually presented, which is the only way to know whether a CDN terminated the connection in a way the origin does not reflect.
- **The deductions name the next action.** A **60/60** on traffic and **30/40** on certificates with an explicit RSA-2048 warn tells a team exactly where the remaining ten points live, instead of a badge.
- **The calendar converts security into procurement.** Nine dated milestones with sources turn "post-quantum readiness" into a renewal decision that has a month attached.
- **The same server reads code.** `scan_repository` and `scan_source` look for classical cryptography in source and configuration, so the answer covers the application behind the certificate.

## Limits recorded

- **A grade measures the endpoint it reached, not the whole estate.** One hostname, one handshake, at one moment. A DNS name with several addresses or an origin reachable only from inside will read differently from what a customer sees, and the probe states the IP it resolved.
- **Only two of six tools were driven.** `get_scoring_methodology`, `scan_repository`, `scan_source` and `get_developer_docs` were listed but not called, so this page quotes no rubric line and no scanner finding as measured.
- **The deadline list mixes confirmed and reported items.** The Microsoft entry says *"reportedly"* in its own text and the two 2027 entries dated the 19th and 1st are marked approx., so a plan should be built on the 2027-03-15 browser date rather than on the earliest reported one.
- **Public post-quantum certificates are not available yet.** The traffic half can be done today; the certificate half is a 2027 problem with a 90-day issuance rhythm, which is why the recommendation is re-issuable RSA or P-384 rather than a wait.
- **The vendor is one author with an MIT repository.** The rubric is published and the probe is reproducible, but this is a single-maintainer tool rather than a certification body, and a procurement argument should cite the sources the deadline list links rather than the letter grade.
