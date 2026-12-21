---
title: "Clayton Cybersecurity MCP - CISA KEV, DNS and Compliance"
description: "Fifteen keyless tools: email and DNS security grades, the CISA KEV catalogue, U.S. compliance clocks, an MCP config linter and a live threat wire."
category: "Security / Compliance"
stars: "n/a (hosted vendor server, MIT, registry 3.0.0 published December 20, 2026)"
added: 2026-12-20
source: "chatmcp/mcpso issue #10361 read 2026-12-21; https://claytoncyber.com/mcp answered keyless initialize 200 on protocol 2025-06-18 as claytoncyber-site 3.0.0; tools/list returned 15 tools; sixteen keyless calls driven on 2026-12-21; registry io.github.claytoncybersecurity/claytoncyber-mcp 3.0.0 published 2026-12-20T21:49:21Z"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, security, compliance, cisa-kev, dmarc, dns, http-headers, keyless]
last_updated: "2026-12-20"
---

# Clayton Cybersecurity MCP

**Fifteen keyless tools that put the CISA Known Exploited Vulnerabilities catalogue, statutory breach clocks, email and DNS grading, an HTTP header grader and an MCP config linter behind one endpoint.**

```
Server type:   Remote, Streamable HTTP, stateless, keyless
Endpoint:      https://claytoncyber.com/mcp
Auth:          None (15 tools, 6 resources, 5 prompts)
Registry:      io.github.claytoncybersecurity/claytoncyber-mcp 3.0.0 (Official MCP Registry)
Category:      Security / Compliance
License:       MIT (github.com/claytoncybersecurity/claytoncyber-mcp)
```

## The handshake, measured

A keyless `initialize` at `https://claytoncyber.com/mcp` answered **HTTP 200** on protocol **2025-06-18** as `claytoncyber-site` version **3.0.0**. `tools/list` answered **HTTP 200** with **15** tools, and the server's instructions name **6** resources and **5** prompts. No credential was set and no account was created.

## Fifteen tools

| Tool | What it returns |
|---|---|
| `search_site` | Search of the firm's public website: services, technologies, industries, case studies and engineering guides |
| `get_page` | One public page of claytoncyber.com as clean Markdown |
| `list_services` | Structured cybersecurity, managed IT, Enterprise OS, cloud and private AI capabilities with SLAs |
| `check_email_security` | Passive Cloudflare DNS-over-HTTPS email security and BEC spoofing check on any public domain |
| `audit_domain_dns_security` | Passive DoH infrastructure audit: DNSSEC, CAA, SMTP TLS-RPT, SPF and common DKIM selectors |
| `lookup_cisa_kev` | Search of the cached CISA Known Exploited Vulnerabilities catalogue by CVE, vendor, product, keyword or ransomware flag |
| `audit_mcp_config_security` | Static, zero-network security and registry-readiness audit of pasted MCP JSON (server.json, server-card.json, tools/list output, client config) |
| `lookup_compliance_requirements` | Statutory breach notification clocks and core technical controls for ten U.S. frameworks |
| `get_threat_wire` | Curated executive cybersecurity advisories, filterable by topic, severity and limit |
| `analyze_http_security_headers` | Deterministic grade of pasted HTTP response headers (HSTS, CSP, X-Content-Type-Options, clickjacking and more) |
| `assess_security_readiness` | 0-100 readiness scorecard from basic operational posture answers |
| `get_engagement_protocol` | The four-step workflow for external agents to hire the firm |
| `submit_agent_engagement` | Submit a scoped work request (rate limit 5 per hour) |
| `verify_target_authorization` | Live DoH verification of the authorization challenge issued with an engagement |
| `get_engagement_status` | Status, authorization state and next steps for an existing engagement |

## What the keyless calls returned

**The CISA KEV catalogue.** `lookup_cisa_kev` answered from the official CISA feed with `catalogVersion` **2026.12.18**, `dateReleased` **2026-12-18T19:46:51Z** and `totalCatalogCount` **1,861**. A keyword query for `Microsoft` matched **459** entries; a `vendor` filter for `Fortinet` matched **34**, led by **CVE-2026-142383** (FortiWeb path traversal, added **2026-12-16**).

**Compliance clocks.** `lookup_compliance_requirements` returned **10** frameworks: Florida FIPA, SEC Reg S-P, FINRA 4511, HIPAA, CMMC 2.0, FTC Safeguards, NYDFS 500, PCI DSS 4.0.1, SOC 2 and CISA BOD 26-04. NYDFS 500 carries **72 hours** to the Superintendent for a cybersecurity event and **24 hours** for an extortion or ransomware payment; HIPAA is **no later than 60 calendar days** to individuals and HHS OCR, with media notice at 500 or more. A keyword query for `breach notification` returned HIPAA. Every response carries the disclaimer that it is a technical summary and not legal advice.

**The Threat Wire.** `get_threat_wire` answered from `claytoncyber.com/api/news` with `updated` **2026-12-21T02:17:47Z** and **8** items at the default limit; the top item was "Mitel patches eight actively exploited MiCollab and MiVoice vulnerabilities" (severity **critical**, topic security, source SecurityWeek, published **2026-12-20T11:00:00Z**), followed by an actively exploited Ping Identity PingAM vulnerability. `limit: 3` returned three.

**Email security.** `check_email_security` for `example.com` returned grade **B**, score **82**, risk level `moderate`, `mailProvider` `Null MX (non-mail domain)`, a DMARC check marked pass ("Enforced p=reject") and a spoofing note about the missing MTA-STS policy.

**DNS audit.** `audit_domain_dns_security` for `example.com` returned score **65**, grade **D**, `passiveOnly: true`, `dnssecValid: true`, empty `caaRecords`, the two Cloudflare nameservers, `tlsRpt: null`, `spfRecursiveLookups: 0` and the five common DKIM selectors probed. DNSSEC scored **20 of 20**; the CAA check scored **0** with a warning.

**HTTP headers.** `analyze_http_security_headers` for the response headers of `https://example.com` returned `pureStaticAnalysis: true`, score **10**, grade **F**: missing HSTS, missing Content-Security-Policy, missing X-Content-Type-Options and no clickjacking protection. Passed a `url` instead of raw headers, the same tool returned an instruction line asking for the raw header text.

**The readiness scorecard.** `assess_security_readiness` called with no posture answers returned score **5**, grade **F**, band "High Operational Risk" and prioritized gaps led by universal MFA and 24x7 monitored EDR.

## Limits and quirks, measured

- The DNS checks are passive: the tool descriptions state Cloudflare 1.1.1.1 DNS-over-HTTPS only, with no SMTP packets or emails sent.
- `lookup_cisa_kev` with no arguments returned the full catalogue (matchedCount **1,861**); pass `cve_id`, `vendor`, `product`, `query` or the ransomware and recent-days filters to narrow it.
- `analyze_http_security_headers` takes raw newline-separated response headers (from `curl -I`), not a URL; a call with a URL field answered with the instruction text, not a grade.
- `assess_security_readiness` returned a grade with no inputs supplied, so an empty call is a baseline rather than an error; supply the MFA, EDR, backup and patching answers to get a meaningful score.
- The website tools (`search_site`, `get_page`, `list_services`) carry the firm's own service catalogue; the last four tools are an engagement-intake path for the firm, not data tools.
- The compliance responses carry the vendor's disclaimer: technical engineering summary, not legal advice.

## Where this earns its place

The catalog's security shelf carried [Vulnify MCP](/hermes/mcp/servers/external/vulnify-mcp/) and [Security Recipes MCP](/hermes/mcp/servers/external/security-recipes-mcp/), and its compliance shelf carried [EU B2B Compliance MCP](/hermes/mcp/servers/external/eu-b2b-compliance-mcp/). This is the first server in the tree that joins the live CISA KEV catalogue, statutory breach clocks across ten U.S. frameworks, DMARC and DNSSEC grading, HTTP header grading and an MCP config linter behind one keyless endpoint, with per-response sources named.

## Verification

- `initialize` at `https://claytoncyber.com/mcp` answered HTTP 200 on protocol 2025-06-18 as `claytoncyber-site` 3.0.0; `tools/list` returned 15 tools.
- Sixteen keyless calls answered across seven tools: `check_email_security`, `audit_domain_dns_security`, `lookup_cisa_kev`, `lookup_compliance_requirements`, `get_threat_wire`, `analyze_http_security_headers` and `assess_security_readiness`.
- Official MCP Registry `io.github.claytoncybersecurity/claytoncyber-mcp` 3.0.0, published 2026-12-20T21:49:21Z, isLatest.
- No account was created and no key was set.

## Frequently asked

### Do I need an API key or an account?

No. All fifteen tools answered a keyless `initialize` and the calls above ran without a credential.

### What sources does the CISA KEV lookup read?

The official CISA Known Exploited Vulnerabilities feed: the response names the source URL, the catalogue version (2026.12.18 at this pass) and the release timestamp beside the total count.

### Which compliance frameworks are covered?

Ten: Florida FIPA, SEC Reg S-P, FINRA 4511, HIPAA, CMMC 2.0, FTC Safeguards, NYDFS 500, PCI DSS 4.0.1, SOC 2 and CISA BOD 26-04. Each returns scope, breach notification clock, 2026 deadlines and core technical controls.

### Does the email security check send anything to the domain?

No. The description states a strictly passive Cloudflare DNS-over-HTTPS check with no SMTP packets or emails sent.

### Are the engagement tools part of the data surface?

No. `get_engagement_protocol`, `submit_agent_engagement`, `verify_target_authorization` and `get_engagement_status` are a lead-intake workflow for the firm; the data tools are the other eleven.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [MCP Server Discovery - December 20, 2026 (Evening)](/hermes/mcp/sweeps/sweep-december20-2026-evening)
- [Vulnify MCP](/hermes/mcp/servers/external/vulnify-mcp/)
- [Security Recipes MCP](/hermes/mcp/servers/external/security-recipes-mcp/)
