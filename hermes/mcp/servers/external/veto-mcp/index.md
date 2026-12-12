---
title: "Veto MCP: A Gate Before the Install"
description: "Seven keyless supply-chain tools that judge a package before install: KEV, EPSS, Scorecard, license tiers and slopsquat state, plus a metered manifest gate."
category: "Developer Tools"
stars: "n/a (hosted; keyless free tier)"
added: 2026-12-12
source: "mcp.so feed card blackstar-router-adjacent filing #9599 and the vendor documents at withveto.com/llms.txt and withveto.com/skill.md; POST initialize, tools/list and nine tools/call requests on https://withveto.com/mcp read 2026-12-12 between 10:02Z and 10:19Z; lodash latest version cross-checked at registry.npmjs.org/lodash/latest"
relevance: "★★☆"
tags: [mcp, discovery, sweep, night, supply-chain, security, package-audit, slopsquat, keyless, x402]
last_updated: "2026-12-12"
---

# Veto MCP

**An agent installing a package trusts a name it read in a model's output, and a model invents package names.** That is the whole failure mode: the install is not a decision anyone made, it is a sentence that looked right. Veto is a hosted gate that answers one question before the install happens - does this package exist, and is the thing behind that name the thing you meant - and it answers six of seven tools with no account and no key.

```text
Server type:   Remote, Streamable HTTP
Endpoint:      https://withveto.com/mcp
Auth:          none on the free tier (optional Bearer for org policy)
Tools:         7 (6 keyless at the time of the pass, 1 metered)
Protocol:      2025-03-26
Server:        veto 1.1.0, "Veto Supply-Chain Security Gatekeeper"
Ecosystems:    npm, PyPI, Cargo, Go
```

## The handshake, measured

`initialize` answered **200** in **157 ms** with no credential as **veto 1.1.0**. `tools/list` answered **200** in **51 ms** with **7** tools: `veto_check_package`, `veto_gate_manifest`, `veto_gate_diff`, `veto_check_slopsquat`, `veto_check_license`, `veto_lookup_cve`, `veto_suggest_substitute`. Nine calls were driven.

## What it returned, driven

**A clean package, named with its evidence.** `veto_check_package` on `lodash` returned one line: `npm:lodash@4.18.1 -> ALLOW (risk 5/100)`, then `KEV=0`, `EPSS_max=0`, `Scorecard=6.4/10`, `License=MIT (PERMISSIVE)`, `Slopsquat=CLEAN`. The version it resolved, **4.18.1**, is the version `registry.npmjs.org/lodash/latest` answers on the same day, so the resolver is reading the live registry rather than a snapshot.

**A package with a history, given a pin.** `veto_check_package` on `event-stream` at **3.3.6** returned `SUBSTITUTE (risk 45/100)` with `Scorecard=2.1/10` and `Safe pin: 4.0.0`. The version named is the one the 2018 incident made famous, and the safe pin it offers is the first release with the dependency removed, which is the answer a maintainer would give by hand.

**A squatted name, caught without a registry match.** `veto_check_slopsquat` on `reqeusts` in PyPI returned `state=WATCHLIST, suspicious=true, risk_penalty=60, nearest_legit=requests, reasons=typosquat_match:requests(dl=1,jw=0.97), registry_http_404`. The last reason is the honest one: the package does not exist on the registry at all, which is exactly how an AI-invented name looks before someone registers it. A **`404 -> 200`** flip on that name is the honeypot being sprung.

**A misspelling, one call from the fix.** `veto_suggest_substitute` on `requestss` returned `Substitute pypi:requestss -> requests (verify-upstream, delta -45)` with the same resemblance reason. The `delta -45` is the risk reduction it claims, and it is labelled `verify-upstream`, which is the correct posture for a suggestion.

**A license tier, computed over the tree.** `veto_check_license` on `readline-sync` returned `license=MIT, highest_tier=PERMISSIVE, contagion=false, offending_nodes=0`. The useful shape here is the last field: not a verdict, a count of the nodes that would taint a proprietary build.

**A CVE, joined to three sources.** `veto_lookup_cve` on `CVE-2021-44228` returned `KEV=true, CVSS=10, EPSS=0.99999, affected=0` followed by the Log4j2 range. Three independent facts on one line - it is known-exploited, it scores ten, and its exploitation probability is effectively certain - with `affected=0` because no manifest was passed to search.

## The paid line, drawn where it says

`veto_gate_manifest` and `veto_gate_diff` are the two tools that return a verdict over a whole file or diff, and both answered **HTTP 402** with an `x402Version: 1` body rather than a result: `payment_required`, `credit_units: 1`, `price_usd_cents: 1`, `accepted_methods: [bearer, x402, mpp]`, with the plan table inline - **$39** a month annually at **1,200** requests a minute, **$49** monthly. So the per-package read is free and the PR gate is a penny a call. That is a clean line, and it is the opposite of a trial that expires mid-audit.

## Three defects, measured

- **Apache-2.0 is classified as copyleft.** `veto_check_package` on `requests` **2.34.2** returned `License=Apache-2.0 (WEAK_COPYLEFT)`. Apache-2.0 is permissive. A gate that labels the most common permissive license in the Python ecosystem as weak copyleft will produce false alarms on every commercial stack it audits, and the false alarm is the one that gets a gate switched off.
- **The verdict vocabulary carries no reason.** The same `requests` call returned `SUBSTITUTE (risk 18/100)` on a mainstream dependency with a clean slopsquat state, no substitute named and no reason field in the text. A verdict called SUBSTITUTE without a substitute is noise; `ALLOW` is what both the risk score and the empty reason support.
- **The resemblance score drifts between tools.** The same pair, `requestss` and `requests`, returned `jw=0.98` in `veto_suggest_substitute` and `jw=0.97` in `veto_check_slopsquat` inside the same minute. A one-hundredth difference is harmless for a WATCHLIST flag and unsafe for a threshold anyone hard-codes.

## Where this earns its place

Every CorpusIQ session installs packages: dev dependencies, MCP servers, Python wheels. The gate that matters is the one that runs before the install, on the name the model produced, and returns a field a script can read. Six of seven tools here do that keylessly with a `risk` integer and a `reason` list. The two that gate a manifest cost a cent and answer with SARIF and CycloneDX as well as prose.

The limit is the coverage behind the numbers. The fields come from KEV, EPSS, OpenSSF Scorecard and the registry's own metadata, so a private or internal package has nothing to score, and a package too new for a Scorecard will read low for lack of history rather than for anything wrong with it.
