---
title: "Connect Postscript to ChatGPT via MCP - SMS Subscribers"
description: "Connect Postscript to ChatGPT through CorpusIQ MCP. Ask about SMS subscribers, opt-ins and keywords in plain English, read-only."
category: ChatGPT Integrations
tags: ["connect Postscript to ChatGPT", "Postscript ChatGPT integration", "MCP Postscript connector", "Postscript subscribers in ChatGPT", "Postscript SMS keywords", "CorpusIQ MCP"]
last_updated: "2026-12-16"
canonical: "https://www.corpusiq.io/docs/connect-postscript-to-chatgpt"
robots: "index,follow"
---

# How to Connect Postscript to ChatGPT with CorpusIQ MCP

An SMS list lives in Postscript: subscribers, opt-in keywords, and the Shopify customer each subscriber is linked to. The questions about that list - how fast it grew last month, which keyword brings people in - get asked somewhere else, usually after an export. **Connecting Postscript to ChatGPT through CorpusIQ MCP** lets the assistant read those records directly, so the answer arrives with the subscriber or the keyword behind it instead of a rebuilt count.

Direct MCP retrieval is read-only and does not retain raw customer files or full connector response payloads; operational query logs are retained for up to 30 days.

## What Questions Can You Ask?

- "How many new SMS subscribers did we get last month?"
- "Show me my active Postscript keywords."
- "Which Postscript subscribers are also Shopify customers?"
- "Find SMS opt-ins from the last 7 days."
- "Which opt-in keyword brought in the most subscribers?"
- "Look up the subscriber record for this phone number."

## FAQ: Common Questions

<details>
<summary><strong>Is this read-only?</strong></summary>

Yes. The connector reads your SMS subscriber list, individual subscriber records and active opt-in keywords. It never sends SMS, edits a subscriber or changes a keyword.
</details>

<details>
<summary><strong>How does the connection authenticate?</strong></summary>

With a Postscript API key. Create one in Postscript under Settings, then API, and paste it on the Postscript connector in CorpusIQ. The key is issued for one Postscript shop.
</details>

<details>
<summary><strong>What does ChatGPT actually receive?</strong></summary>

The records that answer the question: the subscriber list with phone numbers and Shopify customer linkage, subscriber details such as opt-in date, source and status, and your active opt-in keywords with their IDs. The list filters by email, phone number, Shopify customer ID and created or updated date ranges.
</details>

<details>
<summary><strong>Can ChatGPT show campaign or message analytics?</strong></summary>

No. This connector reads subscribers and opt-in keywords only. The Postscript API does not expose individual message-level metrics here, so use Postscript's own dashboard for campaign analytics.
</details>

<details>
<summary><strong>Why does a list stop at a round number?</strong></summary>

The subscriber list comes back one page at a time. CorpusIQ hands the assistant one page with each call so it can ask for the next page rather than treating one page as the whole list.
</details>

<details>
<summary><strong>How current is the data?</strong></summary>

Live. Subscribers and keywords are read when you ask, so a subscriber who opted in a minute ago is already visible.
</details>

<details>
<summary><strong>Where is my data stored?</strong></summary>

CorpusIQ does not retain raw customer files or full connector response payloads. Retrieval happens on demand. Operational query logs may persist for up to 30 days. See our [security documentation](../security/) for the detail.
</details>

## How It Works

1. You create a Postscript API key under Settings, then API, and paste it on the Postscript connector in CorpusIQ.
2. You add the CorpusIQ MCP server to ChatGPT. See the [Quick Start guide](quick-start.md).
3. ChatGPT discovers the Postscript tools and calls them when a question needs subscriber or keyword data.
4. Answers name the records they came from, so a count can be checked against Postscript itself.

## Setup Guide

1. **Sign up** at [corpusiq.io](https://www.corpusiq.io). The 30-day trial needs no credit card.
2. **Copy the API key.** In Postscript, open Settings, then API, and create a new key (or copy an existing one).
3. **Connect Postscript.** In the CorpusIQ dashboard, open Connectors, find Postscript, click Connect, paste the key and save. The tile turns from gray to green once the connection is verified.
4. **Connect ChatGPT.** Add the CorpusIQ MCP server per the [Quick Start guide](quick-start.md).
5. **Verify.** Ask "how many new SMS subscribers did we get last month" and compare the number against Postscript.
6. **Explore.** Then ask the question that used to take an export: which opt-in keyword brings in the most subscribers.

## Related Pages

- [Postscript connector reference](connectors/postscript.md) - what is visible and what to check when it is not
- [Connect Postscript to Claude](connect-postscript-to-claude.md) - subscribers and keywords inside a Claude conversation
- [Connect Postscript to Perplexity](connect-postscript-to-perplexity.md) - SMS subscriber data beside Perplexity's public answer
- [Connect Klaviyo to ChatGPT](connect-klaviyo-to-chatgpt.md) - email and SMS marketing records in one place
- [Connect Shopify to ChatGPT](connect-shopify-to-chatgpt.md) - storefront orders and customer records
- [Browse all CorpusIQ connectors](connectors.md) - the full list
- [How to Connect Business Data to ChatGPT](how-to-connect-business-data-to-chatgpt.md) - the general setup
- [Benefits of MCP for Business](benefits-of-mcp-for-business.md) - the operating argument

**Next steps:** [Start a free 30-day trial and connect Postscript](https://www.corpusiq.io/connectors?utm_source=docs&utm_medium=referral&utm_campaign=docs-connect-postscript-to-chatgpt)

*Part of the MCP knowledge base at [corpusiq.io](https://www.corpusiq.io) - connect 40+ business tools to AI.*
