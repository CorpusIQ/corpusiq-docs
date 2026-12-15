---
title: "Connect GunBroker to Perplexity via MCP - Listing Data"
description: "Connect GunBroker to Perplexity through CorpusIQ MCP. Ask about active listings, sold items, watchers and fees against Perplexity's answer."
category: Perplexity Integrations
tags: ["connect GunBroker to Perplexity", "GunBroker Perplexity integration", "MCP GunBroker connector", "GunBroker listings in Perplexity", "GunBroker seller data", "CorpusIQ MCP"]
last_updated: "2026-12-15"
canonical: "https://www.corpusiq.io/docs/connect-gunbroker-to-perplexity"
robots: "index,follow"
---

# How to Connect GunBroker to Perplexity with CorpusIQ MCP

Perplexity can tell you what a normal sell-through looks like for a category and how marketplace fees usually work. It cannot tell you which of your own listings are live, which ended with watchers and no bid, or what you actually sold last month.

Those records live in GunBroker. Connecting GunBroker through CorpusIQ MCP puts the two halves in one thread: Perplexity answers from your live listings, inventory and orders, and names the records it read.

### Why Connect GunBroker to Perplexity?

- **Live listings against the market.** "How many listings do I have active right now, and how does the count compare with what I ran last quarter?"
- **Ending soon.** "Show me listings ending in the next 24 hours and what a usual last-day bid pattern looks like."
- **Sold and unsold.** "What sold in the last 30 days, and which expired listings ended with watchers?"
- **Fees and billing.** "What did final value fees come to last month?"
- **Disputes.** "Are there any open fraud claims on my account?"
- **Read-only tools.** The retrieval tools documented on this page are read-only, and the connection is established with your GunBroker login.

### How It Works

1. **Connect GunBroker in CorpusIQ** by entering your GunBroker username and password in the connector form. CorpusIQ exchanges them for an API token and discards the password.
2. **Add CorpusIQ to Perplexity** as a custom remote MCP server, using the endpoint from your CorpusIQ account settings.
3. **Perplexity asks** your listing, inventory and order records alongside its public answer.
4. **The answer names the records it used**, so a figure can be checked against GunBroker itself.

Direct MCP retrieval does not retain raw customer files or full connector response payloads; operational logs keep query text, per-user tool-call metadata and bounded outcome summaries for up to 30 days.

### Setup Steps

**In GunBroker**

1. Have your GunBroker username and password ready. The username is case-sensitive.
2. If two-factor sign-in is on, temporarily disable it. You can re-enable it after the connection is made.

**In CorpusIQ**

3. Log in and open **Connectors**.
4. Find **GunBroker**, click **Connect**, enter your username and password and save.

**In Perplexity**

5. Open **Settings** and find the **MCP servers** section.
6. Add a custom MCP server and paste the endpoint:

```
https://mcp2.corpusiq.io/mcp
```

7. Connect and approve the CorpusIQ authorization page once.
8. Start a new thread and ask about a listing, an order or a period.

### What Perplexity Can Read

- Account summary, seller rating and standing
- Active listings with bids, watchers, end dates and title
- Sold items, unsold (expired) items and scheduled launches
- Inventory summary with exact counts
- Watched items
- Orders with buyer info, item, amount and fulfillment status
- Feedback received and open fraud or dispute claims
- Billing - listing fees, final value fees and account charges
- Marketplace search and category browsing
- FFL lookups by buyer ZIP code

The connection reads. It never lists an item, edits a price or contacts a buyer.

### Example Perplexity Questions

**Listings and inventory**

- "How many active GunBroker listings do I have right now?"
- "Show me listings ending in the next 24 hours."
- "Which active listings have watchers but no bids?"

**Sales and orders**

- "What did I sell on GunBroker in the last 30 days?"
- "Show me orders that have not been fulfilled yet."

**Fees and disputes**

- "What did I pay in final value fees last month?"
- "Are there any open fraud claims on my account?"

**Cross-source**

- "Compare what sold on GunBroker last month with what Stripe actually collected." (requires the Stripe connector)
- "Which sold items belong to customers with an open invoice in QuickBooks?" (requires the QuickBooks connector)

### Security

- **Read access only.** The connection reads the objects listed above. There is no path from Perplexity that creates, edits or deletes a listing or an order.
- **Credential handled once.** Your username and password are exchanged for an API token during setup and the password is discarded.
- **Revocable at any time.** Disconnect GunBroker in CorpusIQ and the connection ends.
- **Account-scoped.** Access follows the GunBroker account you connected. An account you have not connected stays out of reach.
- **Scoped direct-MCP retention.** Raw customer files and full connector payloads are not retained. Operational logs keep query text and bounded outcome summaries for up to 30 days.
- **TLS in transit** between GunBroker, CorpusIQ, and Perplexity.

### Comparison: GunBroker Screens vs GunBroker in Perplexity

| Aspect | GunBroker screens | CorpusIQ MCP with Perplexity |
|---|---|---|
| Input | Pick a listing status and a filter | A question about a period or an item |
| Output | Lists you then interpret | An answer with the records behind it |
| Listings plus orders plus fees | Switch between screens | Asked in one question |
| Cross-source | Export to a spreadsheet | Asked across connectors |
| Write access | Yes, by you | None, read access only |

The screens show what the account recorded. Perplexity answers what it means alongside the records.

### FAQ: Common Questions

<details>
<summary><strong>Can Perplexity create or change a listing in GunBroker?</strong></summary>

No. The connection carries read access and there is no write tool. Listings, orders, feedback, claims and billing are read only.
</details>

<details>
<summary><strong>Why does the connection refuse my login?</strong></summary>

GunBroker is case-sensitive on the username. Check the capitalization and try again. If two-factor sign-in is on, disable it for the connection and re-enable it after connecting.
</details>

<details>
<summary><strong>Why does an inventory summary show zeros?</strong></summary>

An account with no active listings returns zero counts. Check the active listings list directly to confirm.
</details>

<details>
<summary><strong>Why does a list stop at a round number?</strong></summary>

Lists come one page at a time. CorpusIQ pages the collection and returns the total record count and a `has_more` flag with each window, so the assistant can ask for the next page instead of showing a truncated list.
</details>

<details>
<summary><strong>How current is the data?</strong></summary>

Live. Listings, bids, watchers and orders are read at the moment you ask.
</details>

<details>
<summary><strong>Where is my GunBroker data stored?</strong></summary>

CorpusIQ does not retain raw customer files or full connector response payloads. Operational logs may persist for up to 30 days. See the [security documentation](../security/) for detail.
</details>

### Related Pages

- [GunBroker connector reference](connectors/gunbroker.md) - connection requirements, visible objects and troubleshooting
- [Connect GunBroker to ChatGPT](connect-gunbroker-to-chatgpt.md) - the same records asked from a ChatGPT thread
- [Connect GunBroker to Claude](connect-gunbroker-to-claude.md) - listings and orders inside a Claude conversation
- [Connect eBay to Perplexity](connect-ebay-to-perplexity.md) - marketplace listings and orders for a seller
- [Connect Shopify to Perplexity](connect-shopify-to-perplexity.md) - storefront orders and inventory
- [Connect QuickBooks to Perplexity](connect-quickbooks-to-perplexity.md) - fees beside the accounting record
- [Browse all CorpusIQ connectors](connectors.md) - the full list

---

**Next steps:** [Start a free 30-day trial and connect GunBroker](https://www.corpusiq.io/connectors/perplexity?utm_source=docs&utm_medium=referral&utm_campaign=docs-connect-gunbroker-to-perplexity)

*Part of the MCP knowledge base at [corpusiq.io](https://www.corpusiq.io) - connect 40+ business tools to AI.*

---

*This Hermes repo is one of the largest structured collections of public AI, automation, business, and technology documentation. Content remains attributed to original authors and repositories. Indexed and organized by [www.CorpusIQ.io](https://www.corpusiq.io).*
