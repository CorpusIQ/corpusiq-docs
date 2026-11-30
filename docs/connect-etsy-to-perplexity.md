---
title: "Connect Etsy to Perplexity via MCP - Shop Numbers"
description: "Connect Etsy to Perplexity through CorpusIQ MCP. Ask which listings convert, how orders trend and what reviewers mention, beside what the market does."
category: Perplexity Integrations
tags: ["connect Etsy to Perplexity", "Etsy Perplexity integration", "Etsy MCP", "Etsy shop analytics", "marketplace conversion rate", "CorpusIQ MCP"]
last_updated: "2026-11-30"
canonical: "https://www.corpusiq.io/docs/connect-etsy-to-perplexity"
robots: "index,follow"
---

# How to Connect Etsy to Perplexity with CorpusIQ MCP

Perplexity knows the market: typical conversion for a handmade category, what shipping expectations buyers bring, which listing photo conventions sell, what a good review profile looks like.

What it does not know is your shop. Views, visits, orders, revenue, listings and reviews sit in the Etsy dashboard, one screen per metric, and they disappear when the tab closes.

Connecting Etsy through CorpusIQ MCP puts your own numbers in the same thread as the market view, read-only, with the listings named in the answer.

### Why Connect Etsy to Perplexity?

- **Conversion against the category.** "20,000 views and 300 orders last quarter. Is that normal for handmade jewellery, and what would move it?"
- **Listing diagnostics.** "These five listings get views and no orders. What usually causes that, and what would you change first?"
- **Price positioning.** "My prices run from $18 to $140. Where does that sit for this niche, and which band should I add?"
- **Review themes.** "Reviews keep mentioning sizing. Is that common in this category, and how do sellers usually fix it?"
- **Channel comparison.** "Etsy orders are down against Shopify for the same period. What is happening in the marketplace?" (requires the Shopify connector)
- **Read-only by scope.** The retrieval tools documented on this page are read-only, and the consent screen asks for read access only.

### How It Works

1. **Connect Etsy to CorpusIQ** from the dashboard and approve the read permissions on Etsy's consent screen.
2. **Add CorpusIQ to Perplexity** as a custom remote MCP server, using the endpoint from your CorpusIQ account settings.
3. **Perplexity asks** your shop performance, listings, orders and review trends alongside its public answer.
4. **The answer names the listings or periods it used**, so the figure can be checked against the shop dashboard.

Direct MCP retrieval does not retain raw customer files or full connector response payloads; operational logs keep query text, per-user tool-call metadata and bounded outcome summaries for up to 30 days.

### Setup Steps

**In CorpusIQ**

1. Log in and open **Connectors**.
2. Select **Etsy**.
3. Sign in with the shop owner account and approve the read permissions.

**In Perplexity**

4. Open **Settings** and find the **MCP servers** section.
5. Add a custom MCP server and paste the endpoint:

```
https://mcp2.corpusiq.io/mcp
```

6. Connect and approve the CorpusIQ authorization page once.
7. Start a new thread and ask about a listing, a period or a category.

### What Perplexity Can Read

- Shop performance: visits, views, orders and revenue summaries
- Listings: title, state, price and per-listing performance
- Orders: receipt-level detail for orders placed in the shop
- Review trends: ratings and review volume over time

The connection issues read calls only. CorpusIQ does not edit listings, change prices, refund orders or message buyers.

### Example Perplexity Questions

**Conversion**

- "Which Etsy listings sold best in the last 30 days, and how does that conversion compare with the handmade category?"
- "These listings get views but no orders. What are the usual reasons, and what should I test first?"

**Trends**

- "How did Etsy revenue trend month over month this year, and what does the marketplace look like over the same period?"
- "What was my average order value last quarter, and where does that sit for this price band?"

**Reviews**

- "What do my recent reviews complain about most, and how do other sellers in this niche handle it?"
- "How has review volume changed over six months, and is that normal seasonality?"

**Cross-source**

- "Compare Etsy orders with Shopify orders for the same period, and explain the gap." (requires the Shopify connector)
- "Which Etsy fees landed in Stripe this month, and what does fee structure usually look like at this volume?" (requires the Stripe connector)

### Security

- **Read-only retrieval tools.** The tools documented on this page are read-only, and the consent screen grants read access to shop data.
- **Shop-scoped.** Each shop is authorized on its own. If you run more than one shop, connect each separately so answers stay scoped to the right store.
- **Revocable at any time.** Disconnect in CorpusIQ, or revoke the grant from your Etsy account settings. Either ends the connection.
- **Scoped direct-MCP retention.** Raw customer files and full connector payloads are not retained. Operational logs keep query text, tool-call metadata and bounded outcome summaries for up to 30 days.
- **TLS in transit** between Etsy, CorpusIQ and Perplexity.

### Comparison: Etsy Shop Manager vs Etsy in Perplexity

| Aspect | Etsy shop dashboard | CorpusIQ MCP with Perplexity |
|---|---|---|
| Input | One metric at a time, one period at a time | A question across listings, orders and reviews |
| Output | Charts and counts | An answer with the listings behind it, plus the market view |
| Benchmarks | Not available | Asked in the same thread |
| Review themes | Read the reviews yourself | Summarised, and compared with the category |
| Cross-channel | Export and compare by hand | Asked across connectors |
| Write access | Yes, by you | None through the retrieval tools |

The dashboard shows last month. Perplexity tells you whether last month was good.

### FAQ: Common Questions

<details>
<summary><strong>Can Perplexity change a price, edit a listing or refund an order?</strong></summary>

No. The connection carries read access and the connector exposes retrieval tools only. It does not edit listings, change prices, refund orders or message buyers.
</details>

<details>
<summary><strong>It says no shop was found.</strong></summary>

The Etsy account you authorized does not own a shop. Sign in with the shop owner account and reconnect.
</details>

<details>
<summary><strong>My most recent orders are missing.</strong></summary>

Recent orders can take a few hours to appear. If a full day passes with no new orders, disconnect and reconnect the connector.
</details>

<details>
<summary><strong>I run more than one shop. How does that work?</strong></summary>

Connect each shop separately, so every answer stays scoped to the store you asked about rather than blending two shops together.
</details>

<details>
<summary><strong>Does it read buyer names and addresses?</strong></summary>

Order retrieval returns receipt-level detail for orders placed in the shop, including what Etsy exposes on the receipt. Ask only for the fields you need, and keep buyer personal data out of the question when totals are enough.
</details>

<details>
<summary><strong>Does this work only in Perplexity?</strong></summary>

No. Etsy is exposed to ChatGPT, Claude and Perplexity through the same endpoint on the same subscription.
</details>

<details>
<summary><strong>What is retained after a query?</strong></summary>

Direct MCP retrieval does not retain raw customer files or full connector response payloads. Operational logs keep query text and bounded outcome summaries for up to 30 days.
</details>

### Related Pages

- [Etsy connector reference](connectors/etsy.md) - what the connection can see and the shop-scoping rules
- [Connect Etsy to Claude](connect-etsy-to-claude.md) - the same listing and review questions in Claude Desktop
- [Connect Etsy to ChatGPT](connect-etsy-to-chatgpt.md) - listing and order questions inside a ChatGPT thread
- [Connect Shopify to Perplexity](connect-shopify-to-perplexity.md) - the store you run on your own domain
- [Connect eBay to ChatGPT](connect-ebay-to-chatgpt.md) - the marketplace numbers beside the handmade ones
- [Browse all CorpusIQ connectors](connectors.md) - the full list

---

**Next steps:** [Connect Etsy to Perplexity now](https://www.corpusiq.io/connectors/perplexity)

*Part of the MCP knowledge base at [corpusiq.io](https://www.corpusiq.io) - connect 40+ business tools to AI.*
