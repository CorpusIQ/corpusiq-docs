---
title: "Builderlog Ad Compliance MCP - Ad Copy Preflight"
description: "Deterministic offline checks for ad copy against US FTC, UK ASA, AU ACCC, Canada and EU rules plus TikTok Shop banned claims."
category: "Marketing & Advertising"
stars: "0 (local stdio npm package, zero dependencies; two tools, both driven)"
added: 2026-12-23
source: "chatmcp/mcpso issue #10555 (builderlog-ad-compliance-mcp, December 23, 2026 midday sweep); github.com/bluelove0836-netizen/builderlog-ad-compliance-mcp read 2026-12-23; npm package builderlog-ad-compliance-mcp 1.0.0 installed and driven over stdio on 2026-12-23 (initialize, tools/list, both tools and eight check_ad_compliance calls)"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, advertising, compliance, ftc, asa, accc, tiktok-shop, local, stdio]
last_updated: "2026-12-23"
---

# Builderlog Ad Compliance MCP

**A creator caption, an ad script or a product listing goes out in one click and the regulator's rulebook is not in the room. This server runs a deterministic preflight before publication: it applies fourteen built-in rules drawn from US FTC, UK ASA, AU ACCC, Canada's Ad Standards, EU (DE/SE) DSA and TikTok Shop policy, returns a risk verdict, and rewrites the copy into three compliant alternatives.**

```
Server type:   local stdio, zero-dependency Node.js (16+)
Package:       builderlog-ad-compliance-mcp 1.0.0 (npm; bin builderlog-ad-compliance-mcp -> src/server.js)
serverInfo:    free-ad-compliance-mcp 1.0.0, protocol 2025-06-18
Auth:          none (no key, no network call outbound)
Tools:         2
Repository:    https://github.com/bluelove0836-netizen/builderlog-ad-compliance-mcp (MIT, created 2026-12-23)
Release:       v1.0.0
Web tool:      https://builderlog.net/en/ftc-check/ (free 30-second web audit, read 2026-12-23)
Listed on:     the mcp.so submission queue as #10555
Install:       npx -y github:bluelove0836-netizen/builderlog-ad-compliance-mcp
```

## The handshake, measured

Installed from the npm registry on 2026-12-23 and driven over stdio. `initialize` answered on protocol **2025-06-18** as **free-ad-compliance-mcp** version **1.0.0**, with `tools` capability only. `tools/list` returned **2** tools. The repository was created and pushed on **2026-12-23** (MIT, zero stars at read), and the package declares two binaries: `builderlog-ad-compliance-mcp` (the server) and `ad-compliance-check` (a CLI).

## The two tools and the rule set

| Tool | Required | What it returns |
|---|---|---|
| `check_ad_compliance` | `text` | A risk verdict (`HIGH RISK`, `MEDIUM RISK` or `LOW RISK (PASS)`), a summary of markets checked, fail and warn counts, per-rule findings with the matched phrase and the reason, three ready-to-use compliant rewrites, and engine metadata |
| `list_compliance_rules` | none | The supported markets and all fourteen rules: six disclosure rules, six content rules at fail severity and two at warn severity |

**Six markets**, per `list_compliance_rules`: `US`, `UK`, `AU`, `CA`, `EU`, `TIKTOK_SHOP`. `check_ad_compliance` takes `markets` as `ALL` (the default), a comma-separated string or an array, and `is_sponsored` as a boolean defaulting to `true`.

**The fourteen rules.** Six are disclosure rules keyed to a market and a lead-window length: `US_FTC_DISCLOSURE_MISSING` (`#ad`, 140 leading characters), `UK_ASA_DISCLOSURE_MISSING` (`#Ad`, 80), `AU_ACCC_DISCLOSURE_MISSING` (`#ad`, 120), `CA_AD_STANDARDS_DISCLOSURE_MISSING` (`#ad`, 120), `EU-DISC-01` (`Anzeige`, 120; the guidance says English `#ad` alone fails it) and `TIKTOK_SHOP_DISCLOSURE_MISSING` (`#ad #TikTokShopPartner`, 120). The eight content rules cover a disease cure or treatment claim, exaggerated weight-loss promises, guaranteed income claims, before-and-after transformation claims, absolute guarantee exaggeration and TikTok Shop off-platform payment redirection at fail severity, plus false urgency pricing and origin or strike-through pricing substantiation at warn severity.

## Driven: four checks, eight calls

- `"Clinically proven to cure acne in 3 days. GUARANTEED RESULTS!"` with default markets returned **HIGH RISK** across all six markets, **7** fail findings and no warns.
- `"#ad Our coffee beans are ethically sourced from small farms. Shop the winter blend today."` on `["US","UK"]` with `is_sponsored: true` returned **LOW RISK (PASS)**, 0 findings, and three safe alternatives. The alternative texts keep the opening `#ad`; the second offers a first-person reframe (`Sharing my personal experience; results vary.`).
- `"Best sleep supplement on the market. Cures insomnia fast."` on `TIKTOK_SHOP` returned **HIGH RISK** with **2** findings: `TIKTOK_SHOP_DISCLOSURE_MISSING` and `TTS_BANNED_HEALTH_DISEASE`, which matched `"Cures insomnia"` and explains that unlicensed wellness goods cannot claim to cure or treat a condition.
- `"Join our webinar on Q1 planning."` on `US` with `is_sponsored: false` returned **LOW RISK (PASS)** with 0 findings, and still returned the three safe alternatives.
- `list_compliance_rules` returned the full rule table: **14** rules, six disclosure and eight content, with the per-market guidance text quoted above.

## Recorded defects and caveats

- **The server name and the npm package name disagree.** `serverInfo.name` is `free-ad-compliance-mcp` while the package, the repository and the filing all say `builderlog-ad-compliance-mcp` (and the tool returns `meta.engine: free-ad-compliance-mcp`).
- **The rule set is fourteen keyword rules, not a legal review.** `"Best sleep supplement on the market"` on TikTok Shop did not raise a finding of its own; the two findings were the missing disclosure and the `"Cures insomnia"` phrase. Superlative and substantiation questions sit in the two warn rules, and "Best" alone did not reach them.
- **Safe alternatives are always returned, even on a pass.** A non-sponsored webinar announcement on `US` came back with three rewrites including the first-person `This is how I use this in my daily setup:` frame, which does not fit a B2B announcement.
- **TikTok Shop disclosure also expects the platform toggle.** The rule text says the hashtag disclosure is in addition to enabling the platform branded-content toggle, which no local check can see.
- **No official MCP registry record.** A registry search for `ad-compliance` returned nothing; a search for `builderlog` returns `net.builderlog/connector`, a separate Korean Naver-blog helper, not this package.
- **EU coverage is Germany and Sweden only** (DSA plus national UWG and Marketing Act rules), and every market's check is a text scan: no image, video or landing-page check.

## Where this earns its place

This is the first guide in the tree for **ad copy compliance preflight**. The catalog index returns no match for `ad compliance`; the nearest neighbours are [Tiana & Co. MCP - Marketplace Seller Compliance](/hermes/mcp/servers/external/tiana-seller-compliance-mcp/) (product-safety certificates and marketplace requirements) and [EU/FR B2B Compliance MCP: SIREN, VAT and Factur-X](/hermes/mcp/servers/external/eu-b2b-compliance-mcp/) (company and VAT checks).

The question is one operators and creators ask daily: can this caption go out? A deterministic offline check across five jurisdictions plus TikTok Shop's own banned-claim list gives an answer before publication instead of an enforcement email after it, and the rewrite alternatives make the fix a paste.

## Limits

- **Deterministic keyword matching.** Fourteen rules cannot carry the judgement of a regulator; treat a PASS as "no rule fired", not as clearance.
- **Text only.** No image, video, audio or landing-page inspection, and the tool never fetches a URL.
- **Local stdio only.** No hosted endpoint; the server is installed through npm or `npx`.
- **No registry record and a one-day-old repository** (created 2026-12-23, MIT, zero stars at read).

## FAQ

### Do I need an API key or an account?

No. The server is a local stdio process over npm with zero dependencies and no outbound network call. Both tools answered with no credential.

### Which markets and rule sets does it cover?

Six: US (FTC Endorsement Guides), UK (ASA / CAP Code), AU (ACCC, Australian Consumer Law), CA (Ad Standards), EU (DSA plus German and Swedish national rules) and TIKTOK_SHOP. Fourteen rules in total, six disclosure and eight content.

### What does `is_sponsored: false` change?

It turns off the disclosure rules for that call. A non-sponsored webinar announcement on US returned a pass with zero findings, while a sponsored caption with the same wording would be expected to fail the disclosure rule.

### Does a LOW RISK verdict mean the ad is legally compliant?

No. It means none of the fourteen built-in rules fired on the text. The tool's own guidance quotes the regulations it mirrors, and the definitive answer remains with the regulator or a lawyer.

### Where does the risk verdict come from?

`check_ad_compliance` returns `HIGH RISK`, `MEDIUM RISK` or `LOW RISK (PASS)` with the failing and warning findings beside it; the rules and their severity are listed by `list_compliance_rules`.

## Related guides

- [Tiana & Co. MCP - Marketplace Seller Compliance](/hermes/mcp/servers/external/tiana-seller-compliance-mcp/)
- [EU/FR B2B Compliance MCP: SIREN, VAT and Factur-X](/hermes/mcp/servers/external/eu-b2b-compliance-mcp/)
- [PreTestAds - Ad Creative Scoring MCP for AI Agents](/hermes/mcp/servers/external/pretestads-mcp/)
