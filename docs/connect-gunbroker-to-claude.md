---
title: "Connect GunBroker to Claude via MCP - Seller Data"
description: "Connect GunBroker to Claude through CorpusIQ MCP. Ask about active listings, sold items, watchers, fees and fraud claims in plain English, read-only."
category: Claude Integrations
tags: ["connect GunBroker to Claude", "GunBroker Claude integration", "MCP GunBroker connector", "GunBroker listings in Claude", "GunBroker seller data", "CorpusIQ MCP"]
last_updated: "2026-12-15"
canonical: "https://www.corpusiq.io/docs/connect-gunbroker-to-claude"
robots: "index,follow"
---

# How to Connect GunBroker to Claude with CorpusIQ MCP

Listings, watchers, bids, sold items and fees are recorded in GunBroker. The questions about them get asked somewhere else, usually after someone opens three screens and exports two lists to rebuild what the account already knows. Connecting GunBroker to Claude through CorpusIQ MCP puts those records in the conversation, so the answer arrives with the listing or the order behind it.

### Why Connect GunBroker to Claude?

- **Active listings in one question.** How many listings are live right now, and which ones end in the next 24 hours.
- **Sold and unsold together.** What sold in the last 30 days and which expired listings ended with watchers.
- **Watchers against bids.** Listings people are watching that have not drawn a bid yet.
- **Fees and billing.** Listing fees and final value fees read from the account's billing lines.
- **Disputes up front.** Open fraud or dispute claims answered before they are chased by email.
- **Read path only.** The connection reads records. Claude cannot list an item, edit a price or contact a buyer.

### How It Works

1. **Prepare your GunBroker login.** If two-factor sign-in is on, temporarily disable it, then re-enable it after connecting.
2. **Connect GunBroker to CorpusIQ** by entering your username and password in the GunBroker connector form. CorpusIQ exchanges them for an API token and discards the password.
3. **Connect CorpusIQ to Claude** as an MCP server, using the config block from your CorpusIQ account settings.
4. **Claude answers** from the retrieved listings, inventory and orders, naming the records it used.

CorpusIQ uses read-only access for direct MCP live retrieval. It does not retain raw customer files or full connector response payloads; operational logs retain query text, per-user tool-call metadata, and bounded outcome summaries for up to 30 days.

### Setup Steps

**In GunBroker**

1. Have your GunBroker username and password ready. The username is case-sensitive.
2. If two-factor sign-in is on, temporarily disable it. You can re-enable it after the connection is made.

**In CorpusIQ**

3. Log in and open **Connectors**.
4. Find **GunBroker**, click **Connect**, enter your username and password and save.
5. Copy the MCP config block shown under **Settings, Integrations, Claude Desktop**.

**In Claude Desktop**

6. Open **Settings, Developer, Edit Config**. This opens `claude_desktop_config.json`.
7. Add the CorpusIQ entry:

```json
{
  "mcpServers": {
    "corpusiq": {
      "command": "npx",
      "args": [
        "-y", "mcp-remote",
        "https://mcp2.corpusiq.io/mcp"
      ]
    }
  }
}
```

8. Save the file and fully quit Claude Desktop. Not just the window: quit the application.
9. Reopen Claude, complete the device login when prompted, and the tools indicator appears next to the message box.

If the tools indicator does not appear, work through [Claude can't see CorpusIQ](troubleshooting/claude-cant-see-corpusiq.md) before changing anything else.

### What Claude Can Read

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

The connection issues read calls only. Your GunBroker listings, orders and account details are not modified.

### Example Claude Questions

**Listings and inventory**

- "How many active GunBroker listings do I have right now?"
- "Show me listings ending in the next 24 hours."
- "Which active listings have watchers but no bids?"

**Sales and orders**

- "What did I sell on GunBroker in the last 30 days?"
- "Show me orders that have not been fulfilled yet."
- "Which unsold listings from the last 14 days had watchers?"

**Fees and disputes**

- "What did I pay in final value fees last month?"
- "Are there any open fraud claims on my account?"

**Cross-source**

- "For the items sold last month, what did the payouts look like in Stripe?" (requires the Stripe connector)
- "Which orders belong to customers with an open invoice in QuickBooks?" (requires the QuickBooks connector)

### Security

- **Read access only.** The connection reads the account summary, listings, orders, feedback, billing and FFL records. Claude cannot create, update or delete a listing or an order, and cannot contact a buyer.
- **Credential handled once.** Your username and password are exchanged for an API token during setup and the password is discarded.
- **Revocable at any time.** Disconnect GunBroker in CorpusIQ to end the connection.
- **Scoped direct-MCP retention.** Direct MCP retrieval is read-only. Raw customer files and full connector payloads are not retained. Operational logs keep query text, per-user tool-call metadata, and bounded outcome summaries for up to 30 days.
- **TLS in transit** between GunBroker, CorpusIQ, and Claude.

### Comparison: GunBroker Screens vs GunBroker Through Claude

| Aspect | GunBroker screens | CorpusIQ MCP with Claude |
|---|---|---|
| Input | Pick a listing status and a filter | A question about a period or an item |
| Output | Lists you then read | An answer with the records behind it |
| Listings plus orders plus fees | Switch between screens | Asked in one question |
| Cross-source | Export to a spreadsheet | Asked across connectors |
| Write access | Yes, by you | None, read access only |

The screens show one view at a time. Claude answers the question that crosses views.

### FAQ: Common Questions

<details>
<summary><strong>Can Claude list an item, change a price or contact a buyer?</strong></summary>

No. The connection reads the account summary, active listings, sold and unsold items, scheduled launches, inventory counts, watched items, orders, feedback, billing, marketplace categories and FFL records. Listing, editing and messaging stay in GunBroker, done by a person.
</details>

<details>
<summary><strong>Why does the connection refuse my login?</strong></summary>

GunBroker is case-sensitive on the username. Check the capitalization and try again. If two-factor sign-in is on, disable it for the connection, then re-enable it after connecting.
</details>

<details>
<summary><strong>Why does an inventory summary show zeros?</strong></summary>

An account with no active listings returns zero counts. Check the active listings list directly to confirm.
</details>

<details>
<summary><strong>Why does a list stop at a round number?</strong></summary>

Lists come one page at a time. CorpusIQ pages the collection and hands the assistant one window at a time together with the total record count and a `has_more` flag, so it can tell you that more records exist and ask for the next page rather than quietly showing a truncated list.
</details>

<details>
<summary><strong>How current is the data?</strong></summary>

Live. Listings, bids, watchers and orders are read when you ask, so a bid that landed a minute ago is already visible.
</details>

<details>
<summary><strong>Where is my data stored?</strong></summary>

CorpusIQ does not retain raw customer files or full connector response payloads. Retrieval happens on demand. Operational logs may persist for up to 30 days. See our [security documentation](../security/) for detail.
</details>

### Related Pages

- [GunBroker connector reference](connectors/gunbroker.md) - what is visible and what to check when it is not
- [Connect GunBroker to ChatGPT](connect-gunbroker-to-chatgpt.md) - the same records asked from a ChatGPT thread
- [Connect GunBroker to Perplexity](connect-gunbroker-to-perplexity.md) - listings and orders beside Perplexity's public answer
- [Connect eBay to Claude](connect-ebay-to-claude.md) - marketplace listings and orders for a seller
- [Connect Shopify to Claude](connect-shopify-to-claude.md) - storefront orders and inventory
- [Connect QuickBooks to Claude](connect-quickbooks-to-claude.md) - fees beside the accounting record
- [Browse all CorpusIQ connectors](connectors.md) - the full list

---

**Next steps:** [Start a free 30-day trial and connect GunBroker](https://www.corpusiq.io/connectors/claude?utm_source=docs&utm_medium=referral&utm_campaign=docs-connect-gunbroker-to-claude)

*Part of the MCP knowledge base at [corpusiq.io](https://www.corpusiq.io) - connect 40+ business tools to AI.*

---

*This Hermes repo is one of the largest structured collections of public AI, automation, business, and technology documentation. Content remains attributed to original authors and repositories. Indexed and organized by [www.CorpusIQ.io](https://www.corpusiq.io).*
