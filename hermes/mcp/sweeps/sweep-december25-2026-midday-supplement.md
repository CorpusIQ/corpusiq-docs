---
title: "MCP Server Discovery - December 25, 2026 (Midday Supplement)"
description: "Midday supplement: directory byte-identical, feed unchanged, four queue filings, and one guide for the Arcane Docker management server."
category: "Research"
added: 2026-12-25
source: "mcpservers.org /sitemap.xml index read 2026-12-25 at 18:01Z (11:01 MST) naming twenty-three maps; its nineteen numbered shards plus priority-servers.xml and remote-mcp-servers.xml read the same minute and compared byte-for-byte against the capture written 2026-12-25 at 17:01Z; mcp.so /feed read at 18:01Z at 144,766 bytes and compared card-for-card against the 17:01Z capture; chatmcp/mcpso issues #10722-#10725 read with bodies in one authenticated call; https://console.pulseagent.io/api/knowledge/mcp and https://console.pulseagent.io/api/agent-ready/mcp probed over keyless POST initialize and tools/list; the npm package @jmrp.io/arcane-mcp 3.0.0 installed and driven over stdio on 2026-12-25 from 18:02Z to 18:05Z (initialize, tools/list on three surfaces, resources/list, resources/templates/list, prompts/list, resources/read arcane://tools, arcane_find_action, five tools/call requests and a -read-only run); the Arcane MCP repository, documentation site and official registry record io.github.jmrplens/arcane-mcp 3.0.0 read the same hour"
tags: [mcp, discovery, sweep, midday-supplement, docker, containers, devops, self-hosted, arcane, queue, directory-flat]
last_updated: "2026-12-25"
---

# MCP Server Discovery - December 25, 2026 (Midday Supplement)

**The 11:00 MST tick, one hour after the 10:00 MST midday sweep closed its capture. A supplement owns only the delta since the pass before it. All 23 sitemaps came back byte-identical, the feed's 37 cards did not move, the queue grew by four filings, and one of them carried the pass's guide: Arcane MCP Server, the Docker management platform's API surface.**

```
Window:        2026-12-25T17:01Z (10:00 MST midday read) to 2026-12-25T18:01Z (11:01 MST supplement read), about one hour
Documents:     23 maps named, 21 server-bearing all 200 (19 shards, priority, remote)
Raw:           51,907 shard <loc> rows plus priority 250 and remote 15
Union:         36,835 keys against 36,835 = 0 additions, 0 removals
Stamps:        48,691 lastmod rows, 34,470 distinct stamps; 0 rows at or after the 17:01Z cutoff (newest 2026-12-25T12:57:41Z)
Feed:          200 at 144,766 bytes, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 stamps, 0 in, 0 out
Queue:         #10722-#10725, 4 filings
Shipped:       1 server with a guide
```

## The directory: all 23 maps byte-identical

`/sitemap.xml` still names **23** maps, the same nineteen numbered shards, `priority-servers.xml`, `remote-mcp-servers.xml`, `static.xml` and `skills.xml`. All **21** server-bearing maps answered **200**, and all **23** maps came back **byte-identical** (`cmp`) to the 10:01Z capture the midday sweep wrote - not a count that matches, the same bytes.

The nineteen shards hold **51,907** raw `<loc>` rows, `priority-servers.xml` **250** rows over **34** keys, `remote-mcp-servers.xml` **15** rows over **15** keys. Because the inputs did not change, every per-map distinct count is the midday figure: `servers/1` **1,987**, `servers/2` **1,990**, `servers/3` **1,994**, `servers/4` **1,999**, `servers/5` **1,996**, `servers/6` **1,999**, `servers/7` to `servers/18` **2,000** each, `servers/19` **836**.

The locale- and fragment-normalised union reads **36,835 on both bases** - **0 additions and 0 removals**. A `lastmod` scan over the server maps returns **48,691** rows and **34,470** distinct stamps with **0** rows at or after the **17:01Z** cutoff; the newest stamp on any map is still **2026-12-25T12:57:41Z**. Byte-identity is the strongest flat reading this surface produces, and the pass claims nothing beyond it.

## The feed: the same 37 cards

mcp.so `/feed` answered **200** at **144,766 bytes** against the stored 17:01Z capture's 145,057 - a difference in the document bytes, so the cards were compared rather than the bytes. All **37** anchors over **37** distinct slugs (**33** `/servers/`, **4** `/agents/`) and all **30** paired slug-and-stamp tuples are identical to the stored capture, the top card still `/servers/gpyou` stamped `12/25/2026, 03:14 PM` UTC followed by `/servers/aron-dental-tools` at `12:33 PM`. **0 in, 0 out.**

## The queue: four filings

The queue ran **#10722-#10725**, four filings after the midday window closed at **#10721**, read with bodies in one authenticated call.

- **#10722 PulseAgent Enterprise Knowledge Hub** (`muyanaicode`, 2026-12-25T17:26:07Z) - a keyless `initialize` to `https://console.pulseagent.io/api/knowledge/mcp` answered **200** as `pulseagent-enterprise-knowledge` **1.0.0**, and `tools/list` answered **401**; the filing describes 7 tools for B2B product ontology, case proof, sales playbooks, hybrid document search and knowledge gaps. Held: the 8th filing of the PulseAgent fleet the midday pass held, on the knowledge and enterprise-search shelf carried by DragApp, HelpDocs and Wiki.js, and the memory shelf.
- **#10723 PulseAgent Agent Ready Diagnostics** (`muyanaicode`, 2026-12-25T17:26:40Z) - keyless `initialize` **200** as `pulseagent-agent-ready` **1.0.0**, `tools/list` **401**; 3 tools (`agent_ready_check`, `agent_ready_rules`, `agent_ready_remediate`). Held: same fleet, on the AI-visibility and buyer-readiness shelf already carrying nine scanners, the shelf named at midday for the fleet's AX 3.0 filing (#10717).
- **#10724 Arcane MCP Server** (`jmrplens`, 2026-12-25T17:36:48Z) - shipped, see below.
- **#10725 Instahyre Jobs Scraper** (`benthepythondev00`, 2026-12-25T17:52:33Z) - an Apify actor on `mcp.apify.com` billing the caller's Apify account ($0.00075 per saved job on Free, $0.005 per run); the same publisher's 16-filing Apify and RapidAPI fleet was held on December 24 evening and five Apify filings were held at midday; the filing itself notes Instahyre's terms restrict automated collection. Held: Apify scraping fleet, scraping and job-board shelves carried.

## Shipped: Arcane MCP Server

[Arcane MCP Server](/hermes/mcp/servers/external/arcane-mcp/) is a community MCP server for Arcane, a self-hosted Docker management platform (getarcaneapp/arcane, **11,275★**, BSD-3-Clause, **v3.5.0** released 2026-12-24). The npm package `@jmrp.io/arcane-mcp` **3.0.0** was installed and driven over stdio on 2026-12-25 between 18:02Z and 18:05Z against an unreachable `ARCANE_URL`: `initialize` **200** on protocol **2025-06-18** as **arcane-mcp** **3.0.0**, `tools/list` returned **2** tools on the default dynamic surface, **53** on the meta surface and **536** on the individual surface, and the `arcane://tools` resource reports `count` **536** over **53** domains (**264** read-only, **272** mutating, **143** destructive). Seven resources and seven prompts are served.

Four safety behaviours were measured: `container.delete` without `confirm` is refused before any request ("Nothing was done. Repeat the call with confirm: true once the user has approved it."); with `confirm: true` it sends the DELETE; a wrong parameter returns the accepted field list; an unknown action suggests five near names; and `-read-only` narrows the catalog to **264** actions, none mutating. `arcane_find_action` on "container list" answered "Found 389 action(s)" and showed the best 10, led by `container.list`. Registry `io.github.jmrplens/arcane-mcp` **3.0.0**, published 2026-12-24T16:43:52Z; repository `jmrplens/arcane-mcp` (MIT), created 2026-12-23, **0★** at read.

Documented counts exceed measured ones and are recorded, not reconciled: the README and docs page say **549 actions in 55 domains** and the README says the meta surface has **55 tools**, against **536 / 53 / 53** measured on the v3.0.0 binary. No hosted endpoint exists, so the documented tier applies: an Arcane server and an API key are required to reach a real host.

## The shelf reading

The catalog's Docker coverage held **one** guide - [Docker MCP Server](/hermes/mcp/servers/external/docker-mcp/) (QuantGeekDev, 494★, a stdio wrapper over the Docker CLI) - plus two table rows without guides (Oriel, a safety-gated Docker and Colima driver; Control Plane), a read-only homelab dashboard mention, and a Kubernetes server guide. That is one guide rather than a saturated class. Arcane adds a platform-level surface none of them documents: registries, Git repositories and GitOps, templates, S3 destinations, volume and project backups, image vulnerability scans, environments with agents on other hosts, Podman pods and quadlets, roles, users, OIDC and passkeys, and settings. The incumbent Docker MCP guide stays as the CLI-wrapper entrance; this one is the documented-tier reference.

## Listings

CorpusIQ's own listing surfaces were re-measured one hour ago by the midday sweep and are unchanged; they were not re-probed this pass.

## Verification

- `/sitemap.xml`: **23** maps named, **21** server-bearing, all **200**, all **23 byte-identical** to the 10:01Z capture; 19 shards **51,907** raw `<loc>` rows, priority **250** over **34** keys, remote **15** over **15** keys.
- Union **36,835** keys against **36,835** = **0 additions, 0 removals**; `lastmod` 48,691 rows, 34,470 distinct stamps, **0** rows at or after the 17:01Z cutoff, newest **2026-12-25T12:57:41Z**.
- mcp.so `/feed` **200** at **144,766 bytes**, 37 anchors over 37 distinct slugs (33 servers, 4 agents), 30 paired stamps identical to the stored 17:01Z capture, **0 in, 0 out**.
- chatmcp/mcpso issues **#10722-#10725** read with bodies in one authenticated call.
- Arcane MCP Server: npm package **3.0.0** driven over stdio; `initialize` **200** as `arcane-mcp` **3.0.0**; `tools/list` **2 / 53 / 536** on dynamic / meta / individual; catalog `count` **536**; `-read-only` **264** with 0 mutating; destructive call refused without `confirm`; registry **3.0.0**; upstream **11,275★**; docs **200**.

## External catalog

One guide added at this pass, taking the external catalog to **1,558** guide directories and the `hermes/mcp` Markdown total to **2,152**.
