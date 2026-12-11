---
title: "MCP Server Discovery - December 11, 2026 (Night)"
description: "A directory that fell two keys and gained nothing, four feed cards, and four servers that answer without an account: an AI-visibility grader, an agent job service, a sats-priced task catalog and an EU e-invoice validator."
category: "Research"
added: 2026-12-11
source: "mcpservers.org /sitemap.xml and its fifteen server-bearing shards plus priority-servers.xml and remote-mcp-servers.xml read 2026-12-11 at 10:04Z and diffed against the 28,777-key canonical written at 04:15Z; mcp.so /feed read at 10:04Z at 158,050 bytes and diffed against the 21:00 MST capture; chatmcp/mcpso issues #9504-#9526 listed at 10:06Z with three bodies read; POST initialize, tools/list and sixteen tools/call requests against https://claude-mcp.website-auditor.io/mcp, https://agentcoffeebreak.com/mcp, https://api.arknode.ai/mcp and https://facturnorm.com/api/mcp"
tags: [mcp, discovery, sweep, night, geo, ai-visibility, agents, scheduling, e-invoicing, compliance, bitcoin, keyless]
last_updated: "2026-12-11"
---

# MCP Server Discovery - December 11, 2026 (Night)

**The directory lost two entries and gained none, and the value came from four servers that each answer a business question without an account: does an assistant recommend me, who waits when my agent cannot, what does one AI task cost, and which rule does my invoice break.**

```text
Window:     2026-12-11T04:15Z to 2026-12-11T10:04Z, about six hours
Documents:  17 server-bearing, all 200 (15 numbered shards, priority, remote)
Raw:        43,320 <loc> against 43,490, a fall of 170 rows
Union:      28,775 locale- and fragment-normalised keys against 28,777
            0 additions, 2 removals
Stamps:     18,324 of 43,055 rows carry a lastmod; 1 at or after the cutoff
Feed:       200 at 158,050 bytes, 37 anchors over 37 distinct slugs, 4 in and 4 out
Queue:      #9504-#9526, 23 filings, 3 bodies read
Shipped:    4 servers with guides
```

## The directory: two entries gone, nothing new

All fifteen numbered shards plus `priority-servers.xml` and `remote-mcp-servers.xml` answered **200**. The shards hold **43,055** raw rows, priority holds **250** and remote holds **15**, for **43,320** against **43,490** at the **04:15Z** capture: a fall of **170** rows, of which **162** came out of the shards and **8** out of the priority list.

The key set is what binds. The capture on disk holds **28,777** locale-stripped keys; this read returns **28,776** before fragment normalisation and **28,775** after, because four pages swapped their plain URL for a `%23`-anchored one: `/servers/gitdiagram`, `/servers/ai-shopping-feeds-mcp`, `/servers/orca-skills` and `/servers/podop29/shotpipe-mcp` now appear only in their anchored form. Those four cancel, and what is left is **two removals and no additions**:

- `/remote-mcp-servers/clockwise`, the Clockwise calendar entry, gone from the remote list;
- `/servers/aidispatch-us-connect-docs`, a documentation route from an earlier pass, gone from the shards.

This is the sixth consecutive pass with no new product. The movement that continues is structural: raw rows drift as shards are renumbered, and keys hold.

The `lastmod` scan is thinner than usual because **18,324** of **43,055** rows carry a stamp at all, **42.6%** of the directory. Exactly **one** of those stamps is at or after the cutoff: **2026-12-11T04:16:53Z** on `/servers/spikeycoder/website-auditor-mcp`, a page this pass shipped. The newest stamp anywhere in the seventeen documents is the same row, so no other entry recorded an edit inside the window.

## The feed: four in, four out

`/feed` answered **200** at **158,050 bytes** with **37** anchors over **37** distinct slugs and **30** timestamps. Four cards arrived, every one of them a hosted remote server:

| Card | Card stamp | Fate |
|---|---|---|
| `/servers/agentcoffeebreak` | 12/11/2026, 09:50 AM | shipped |
| `/servers/architect-inference` | 12/11/2026, 08:11 AM | held, OAuth |
| `/servers/usemo` | 12/11/2026, 07:11 AM | held, OAuth |
| `/servers/ark-node-ai-386177` | 12/11/2026, 05:58 AM | shipped |

Four left the rotation: `agentsla`, `next-glint-viltrox-lens-compatibility`, `staticbox-30d49b` and `zapclaw-whatsapp`, none of them catalogued here yet.

## The queue: 23 filings, two of the three bodies worth a probe

Issues **#9504** through **#9526** were filed inside the window, against **#9503** as the last number the previous pass read. Three bodies were opened. **#9517** FacturNorm became the fourth ship. **#9526** Scraper Finder claims a keyless read-only service that names the official API route and the ranked hosted tools for about **170** websites, with `which_tool`, `find_by_field` and `list_websites`; it is held for the next pass with the probe named. **#9505** Public Data Watch is four Apify-hosted servers over EU and UK tenders, SEC Form D and related feeds, pay-per-result at **$0.004** on the user's own Apify account, held on the Apify-actor class.

## Ships

**[Website Auditor MCP - AI Visibility Graded, Engine by Engine](/hermes/mcp/servers/external/website-auditor-mcp/)** puts a **0-100** AI-visibility score split by ChatGPT, Perplexity, Claude, Gemini, Microsoft Copilot and Google AI Overviews behind **20** tools, with a fix pipeline that serves the fix finished and checks it landed. Measured: `initialize` answered **200** as **website-auditor 1.0.33**; `get_sample_audit` returned **200** in **151 ms** with **20** tests, **16** passed, **2** failed and an **80%** pass rate on fixed example.com data; `get_ai_visibility` on a real domain answered **401** `invalid_token` in **132 ms** because the connector is account-bound, with the protected-resource document naming scopes **audit**, **openid** and **email**. Free tier **3** audits a month on a connected account, Pro **$49** a month.

**[FacturNorm MCP - EU E-Invoice Rules a Validator Can Cite](/hermes/mcp/servers/external/facturnorm-en16931-mcp/)** turns a rejection code into the rule, the business term, the causes and the fix, over **7** keyless tools. Measured: **DE811907980** valid and **FR40394848038** refused on its Mod-97 key; **DE89370400440532013000** a valid IBAN; **73282932000074** valid as SIRET with SIREN **732829320**; **04011000-1234512345-06** a valid Leitweg-ID at `remainder` **1**; **BR-DE-15** returned **fatal** on **BT-10** with three causes; a five-element UBL invoice validated in **12,783 ms** to `errorCount` **1** on **cvc-complex-type.2.4.b** with the input's **SHA-256**. Quota **20** checks a day per IP. Defect recorded: a wrong argument name is ignored and returns `valid: false` rather than a parameter error.

**[AgentCoffeeBreak MCP - Waiting Moved Out of the Session](/hermes/mcp/servers/external/agentcoffeebreak-mcp/)** takes timers, page watches, condition watches and scheduled reports out of the conversation at **7** tools and cents per job. Measured: `initialize` answered **200** as **agentcoffeebreak 0.6.2**; `treats.list` returned **4** treats in **439 ms** with three live at **1¢** to **2¢** and **5** free jobs, `condition-watch` rechecks at **0.5¢** and **0.2¢** shared, `task-delegate` at **2¢** a run over up to **10** sources; `billing.balance` in **586 ms** returned `kind: "test"`, **5** free jobs left and minted the client secret once. The vendor states payments are not live in the MVP and that the fourth treat, an OTP inbox, is not built.

**[Ark Node AI MCP - AI Tasks Priced in Sats](/hermes/mcp/servers/external/ark-node-ai-mcp/)** is a pay-per-task catalog over **4** tools, funded by M-Pesa or Bitcoin Lightning. Measured: `initialize` answered **200** as **Ark Node AI 1.0.0-beta**; `list_services` returned **14** services in **151 ms** from **15** sats for `summarize` and `research` to **100** sats for `bug_finder`, `code_review`, `unit_test`, `security_scan` and `doc_gen`; `get_account` with no key answered **200** at the transport and `isError` in the body with *"Ark error 401 invalid_api_key"*, which is a client-side trap worth knowing.

Held from the window with the class named: **Architect Inference** and **UseMo**, the other two feed arrivals, both answering **401** at `initialize` with no keyless surface, the first naming an API key path at `inference.ai.exchange/keys` and the second `invalid_token`; **Scraper Finder** (`#9526`) keyless by claim and unprobed; **Public Data Watch** (`#9505`) on the Apify-actor class; **Humanless**, **Squad**, **Bazzly**, **Getbeel**, **GmCat**, **Two Bit** and **MatterOfStocks** on hosted-consumer or unexplained surfaces; **BeatAPI** again with five filings in one minute on media generation; **Krelve Studio** and **Steadyline** on the Apify class; **KYBGate** on the KYB shelf; **skills-hub** on the skills registry; and the rest on their recorded verticals, none of them driven.
