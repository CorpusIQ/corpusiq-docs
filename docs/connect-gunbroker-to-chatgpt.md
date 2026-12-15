---
title: "Connect GunBroker to ChatGPT via MCP - Live Listings"
description: "Connect GunBroker to ChatGPT through CorpusIQ MCP. Ask about active listings, sold items, watchers, fees and fraud claims in plain English."
category: ChatGPT Integrations
tags: ["connect GunBroker to ChatGPT", "GunBroker ChatGPT integration", "MCP GunBroker connector", "GunBroker listings in ChatGPT", "GunBroker sold items", "CorpusIQ MCP"]
last_updated: "2026-12-15"
canonical: "https://www.corpusiq.io/docs/connect-gunbroker-to-chatgpt"
robots: "index,follow"
---

# How to Connect GunBroker to ChatGPT with CorpusIQ MCP

A GunBroker seller's listings, watchers, bids, sold items and fees all live in one place. The questions about that side of the business get asked somewhere else: in a spreadsheet rebuilt from exports, or in a message from a buyer asking what shipped. **Connecting GunBroker to ChatGPT through CorpusIQ MCP** lets the assistant read those listings and orders directly, so the answer arrives with the listing or the order behind it instead of a rebuilt total.

Direct MCP retrieval is read-only and does not retain raw customer files or full connector response payloads; operational query logs are retained for up to 30 days.

## What Questions Can You Ask?

- "How many active GunBroker listings do I have right now?"
- "What did I sell on GunBroker in the last 30 days?"
- "Show me listings ending in the next 24 hours."
- "Which listings have watchers but no bids?"
- "Are there any open fraud claims on my account?"
- "What did I pay in final value fees last month?"
- "Find an FFL near ZIP 30303."

## FAQ: Common Questions

<details>
<summary><strong>Is this read-only?</strong></summary>

Yes. The connector reads your account summary, active listings, sold and unsold items, scheduled launches, inventory counts, watched items, orders, feedback, billing, marketplace categories and FFL records. It never lists an item, edits a price or contacts a buyer.
</details>

<details>
<summary><strong>How does the connection authenticate?</strong></summary>

With your GunBroker username and password, entered once in the secure connector form. CorpusIQ exchanges them for an API token and discards the password. If two-factor sign-in blocks the connection, temporarily disable 2FA, connect, then re-enable it. CorpusIQ keeps the long-lived token after the first login.
</details>

<details>
<summary><strong>What does ChatGPT actually receive?</strong></summary>

The records that answer the question: active listings with bids, watchers and end dates, sold and expired items, the inventory summary with its exact counts, watched items, orders with buyer and fulfillment details, feedback, open claims, and your billing lines. Marketplace search and FFL lookups are available too.
</details>

<details>
<summary><strong>Why does a list stop at a round number?</strong></summary>

Lists come one page at a time. CorpusIQ hands the assistant the total count and a `has_more` flag with each window, so it can tell you more records exist and ask for the next page rather than quietly showing a truncated list.
</details>

<details>
<summary><strong>How current is the data?</strong></summary>

Live. Listings, bids and watchers are read when you ask, so a bid that landed a minute ago is already visible.
</details>

<details>
<summary><strong>Where is my data stored?</strong></summary>

CorpusIQ does not retain raw customer files or full connector response payloads. Retrieval happens on demand. Operational query logs may persist for up to 30 days. See our [security documentation](../security/) for the detail.
</details>

## How It Works

1. You enter your GunBroker username and password on the GunBroker connector in CorpusIQ, which exchanges them for an API token.
2. You add the CorpusIQ MCP server to ChatGPT. See the [Quick Start guide](quick-start.md).
3. ChatGPT discovers the GunBroker tools and calls them when a question needs listing, inventory or order data.
4. Answers name the listing or the order they came from, so a figure can be checked against GunBroker itself.

## Setup Guide

1. **Sign up** at [corpusiq.io](https://www.corpusiq.io). The 30-day trial needs no credit card.
2. **Prepare your login.** Disable GunBroker two-factor sign-in for about a minute; you can re-enable it right after connecting.
3. **Connect GunBroker.** In the CorpusIQ dashboard, open Connectors, find GunBroker, click Connect, enter your username and password and save. The tile turns from gray to green once the connection is verified.
4. **Connect ChatGPT.** Add the CorpusIQ MCP server per the [Quick Start guide](quick-start.md).
5. **Verify.** Ask "how many active listings do I have right now" and check the number against GunBroker.
6. **Explore.** Then ask the question that used to take a spreadsheet: what sold in the last 30 days and what the fees were.

## Related Pages

- [GunBroker connector reference](connectors/gunbroker.md) - what is visible and what to check when it is not
- [Connect GunBroker to Claude](connect-gunbroker-to-claude.md) - listings and orders inside a Claude conversation
- [Connect GunBroker to Perplexity](connect-gunbroker-to-perplexity.md) - seller and listing data beside Perplexity's public answer
- [Connect eBay to ChatGPT](connect-ebay-to-chatgpt.md) - marketplace listings and orders for a seller
- [Connect Shopify to ChatGPT](connect-shopify-to-chatgpt.md) - storefront orders and inventory
- [Connect QuickBooks to ChatGPT](connect-quickbooks-to-chatgpt.md) - fees beside the accounting record
- [Browse all CorpusIQ connectors](connectors.md) - the full list
- [How to Connect Business Data to ChatGPT](how-to-connect-business-data-to-chatgpt.md) - the general setup
- [Benefits of MCP for Business](benefits-of-mcp-for-business.md) - the operating argument

**Next steps:** [Start a free 30-day trial and connect GunBroker](https://www.corpusiq.io/connect/gunbroker-with-chatgpt?utm_source=docs&utm_medium=referral&utm_campaign=docs-connect-gunbroker-to-chatgpt)

*Part of the MCP knowledge base at [corpusiq.io](https://www.corpusiq.io) - connect 40+ business tools to AI.*
