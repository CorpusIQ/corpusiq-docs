---
title: "NovaMX Public MCP - Mail Auth Checks, No Account"
description: "Twelve keyless EU-hosted tools for SPF, DMARC, DKIM, MTA-STS, BIMI and DNSSEC, a Dutch mail-security census, and prices that disagree with the page."
category: "Security"
stars: "n/a (closed platform, no public repository; submitted by Peter Bodelier for NovaMX B.V. on 2026-11-29)"
added: 2026-11-29
source: "mcp.so listing createdAt 2026-11-29T20:21:53Z; keyless initialize 200 as eu.novamx/public 1.3.1 with 12 tools on 2026-11-29; seven calls driven (get_packages, get_pricing, list_research, check_mail_auth, check_domain_security, compare_with_sector, get_public_metrics); the DMARC record and SPF record it reported were re-read from public DNS on 2026-11-29; pricing.html read the same day"
relevance: "★★☆"
tags: [email, dmarc, spf, dkim, dns, security, eu-hosting, research-data]
last_updated: "2026-11-29"
---

# NovaMX Public MCP

**Every operator who sends mail eventually asks the same question and gets a different answer from every tool that answers it. NovaMX answers it without an account: twelve tools, no authentication, a EU-hosted endpoint that returns SPF, DMARC, DKIM, MTA-STS, TLS-RPT, BIMI, DNSSEC and HTTPS findings for any public domain, plus two published Dutch mail-security censuses with machine-readable datasets. It is a registrar's marketing surface rather than a neutral standard, and the guide records exactly how that shows up in the output. Two numbers in this server do not agree with the vendor's own public pages, and both are reproducible.**

```
Server type:  Remote (Streamable HTTP, POST only)
Endpoint:     https://novamx.eu/mcp
Auth:         none, no account, no key
Server:       eu.novamx/public 1.3.1, capabilities tools only, no session id
Tools:        12, all read-only
Hosting:      European Union; no customer accounts; no write actions
Stated limits: rate limited per IP with a concurrency cap, results cached,
              queried domains not stored, aggregate metrics only
Directory:    mcp.so, submitted by Peter Bodelier, category Developer Tools
```

## POST only, and it says so

A `GET` on the endpoint answers **405** with a JSON-RPC error body: `SSE listen is not offered; use POST for JSON-RPC.` That is the most honest transport refusal recorded in this catalog. The streamable HTTP specification allows a server to answer a JSON response instead of opening a stream, and most servers simply leave the `GET` route undefined; this one names the behaviour and tells the client what to do instead. A keyless `initialize` then answers **200** as **`eu.novamx/public 1.3.1`** with `tools: {listChanged: false}` and no session id issued, so there is no session to keep and no state to lose.

The twelve tools are `search_docs`, `get_packages`, `get_pricing`, `get_public_metrics`, `check_mail_auth`, `check_domain_security`, `check_domain_availability`, `request_security_report`, `compare_with_sector`, `list_research`, `get_research` and `get_dataset`. `check_mail_auth` is documented as the legacy SPF, DKIM and DMARC check, kept beside the wider `check_domain_security` rather than removed, and the initialize instructions tell the model to prefer `search_docs` for Guides, `get_packages` or `get_pricing` for live prices, and `check_domain_security` for DNS and mail posture. `request_security_report` is the only tool that sends an email, it requires an explicit user request and an address, and it starts a double opt-in with a privacy notice and an unsubscribe line.

## The abuse surface is closed before the check runs

A public endpoint that resolves DNS on behalf of strangers is a scanner, a port prober and an SSRF primitive unless it is built otherwise. This one is built otherwise, and the tool description states the rules before the response does:

- **Reserved names are rejected** (`.invalid`, `.test`, `.example`, `.localhost`), along with nonexistent domains. A probe sending `corpusiq-docs-test-9x7.example` was answered with `-32602 Invalid params: Reserved test domains cannot be checked.`
- **Targets that resolve to non-public addresses are rejected**: loopback, private, link-local, CGNAT, whether the name's own A or AAAA records point there or its MX targets do.
- **Rate limited per IP with a concurrency cap**, results cached for a few minutes, and queried domains not stored. `get_public_metrics` returns counts only: no domain, no address.
- Every payload carries `untrusted_data: true`, so a client that honours the field will treat the vendor's own findings as data rather than instruction.

For an operator this matters at the procurement level: a domain-security checker that can be pointed at internal hostnames is an incident waiting to be written, and this one cannot be.

## One record, two verdicts

The checks are real and specific. A run against `example.com` returned `overall: needs_attention` with eight findings, and the two that were flagged as issues are worth printing because both are checkable from any resolver:

```
SPF     v=spf1 -all                                  status ok, 0 DNS lookups
DMARC   v=DMARC1;p=reject;sp=reject;adkim=s;aspf=s    flagged: "Issue found"
BIMI    not published                                 status info
TLS-RPT not configured                                status info
```

**The DMARC finding is the defect.** That record is the strictest policy a domain can publish: reject on the domain, reject on subdomains, strict alignment for both DKIM and SPF. NovaMX reports it as an issue that "weakens how receivers trust mail or the website for this domain", and the accompanying summary line says the opposite in plain words, that the policy asks receivers to reject unauthenticated mail. The only element the record lacks is an aggregate report address, which is a reporting gap rather than a trust weakness. An assistant reading the finding and not the record will tell an operator to harden a policy that is already at maximum, and that is the exact failure mode this catalog tracks: a verdict that contradicts its own evidence.

## The census is the durable part

Two public research reports ship as tools rather than as blog posts, each with an HTML page, a Markdown mirror, a PDF, and JSON, CSV and JSON-LD datasets:

- **`noab-mailbeveiliging-2026`**, a public DNS census of active NOAB administration offices, 1 to 7 October 2026, published 8 October: **854 unique domains, 68.6 percent with no enforcing DMARC policy**. Organisations are not named; figures are counts only.
- **`nederland-mailbeveiliging-sectoren-2026`**, the same method over Dutch domains, September to October 2026, published 3 November: **110,172 unique domains, 76.6 percent that did not ask receivers to block or quarantine spoofed mail**, with sector and branch aggregates and no domain list.

`compare_with_sector` puts one domain against those aggregates and cites the report. `get_dataset` returns the aggregate JSON, a flat CSV or a summary, and is rate limited. `get_public_metrics` returns the instrument's own counters, which is how the guides' arithmetic can be checked: at the time of writing it reported **7 checks in total, 2 weak DMARC and a rate of 0.2857**, which is 2 in 7 exactly.

## The price that is two prices

This is the second number that does not agree with itself, and it is the reason the guide exists.

`get_packages` and `get_pricing` return **net amounts in euro from the registrar catalog, not hardcoded**. The public pricing page shows **amounts including 21 percent Dutch VAT by default**. The scale factor is exactly the one that converts them, which a reader can verify with a calculator:

| Package | MCP tool, net EUR | Pricing page, incl. VAT |
|---|---|---|
| Mail Basic | 4.95 | 5.99 |
| Web Basic | 9.95 | 12.04 |
| Business | 24.95 | 30.19 |
| App hosting | 3.95 | 4.78 |
| Website staging | 6.95 | 8.41 |

Every pair is net times 1.21 rounded to the cent. Neither figure is wrong and neither is labelled in a way a model will reliably repeat: the tool returns a bare `monthly_price_eur` with no VAT marker, the page says prices include VAT by default and can be switched to exclude it in Preferences, and checkout applies the VAT of the billing country. Ask the same assistant what Business hosting costs and the answer depends on which surface it read. For a business outside the Netherlands the page amount is not the amount that will be charged either, because the Dutch rate is only the website default.

## Where the sales line enters the answer

Every finding carries a `next_en` string, and on all eight findings of a single scan it pointed at the vendor's MailControl product with `utm_source=mcp` and the tool name in the campaign field, or at a contact page. The vendor does not hide this: the tool description says the next step points to MailControl, and the response's own note reads *"Public DNS only. No DNS records are generated. Fixing is a paid product."* The honest reading is that a free diagnostic is being used as the top of a paid funnel, and the disclosure is unusually good. The practical consequence is still worth knowing before connecting it: the model is handed a sales line and told to relay it as a next step, so an operator who wants only the finding should read the `risk_en` field and ignore `next_en`.

## Connecting it

```json
{
  "mcpServers": {
    "novamx": {
      "type": "http",
      "url": "https://novamx.eu/mcp"
    }
  }
}
```

No header, no key, no account, and no session to clean up. A client that sends `GET` first will see a 405 with a readable explanation, which is the client's problem rather than the server's.

## Where it belongs

Beside the DNS and deliverability readers in the security group, and it earns the place on **being drivable without a credential and on shipping its method as a public dataset**. The pattern this catalog keeps looking for is a diagnostic that tells you which record it read: this one reads DMARC, SPF, DKIM selectors, MTA-STS, TLS-RPT, BIMI, DNSSEC and HTTPS, and hands back the finding rather than a score. The honest limits are the DMARC verdict that contradicts the strictest possible policy, net prices on the tool against gross prices on the page, a sales line embedded in every finding, and a coverage that is Dutch-centric in its research even though the checks are universal. An operator who wants to know what a domain publishes about its own mail will find it useful; one who wants a compliance verdict should read the record and not the label.
