---
title: "Connect Postscript to Perplexity via MCP - SMS Data"
description: "Connect Postscript to Perplexity through CorpusIQ MCP. Ask about SMS subscribers, opt-ins and keywords beside Perplexity's answer."
category: Perplexity Integrations
tags: ["connect Postscript to Perplexity", "Postscript Perplexity integration", "MCP Postscript connector", "Postscript subscribers in Perplexity", "Postscript SMS keywords", "CorpusIQ MCP"]
last_updated: "2026-12-16"
canonical: "https://www.corpusiq.io/docs/connect-postscript-to-perplexity"
robots: "index,follow"
---

# How to Connect Postscript to Perplexity with CorpusIQ MCP

Perplexity can tell you what a normal SMS opt-in rate looks like for a category and how list growth usually works. It cannot tell you how many subscribers your own shop gained last month, which keyword brought them in, or which of them are also Shopify customers.

Those records live in Postscript. Connecting Postscript through CorpusIQ MCP puts the two halves in one thread: Perplexity answers from your live subscriber list and keywords, and names the records it read.

### Why Connect Postscript to Perplexity?

- **Subscriber growth against the market.** "How many new SMS subscribers did we get last month?"
- **Opt-in keywords.** "Show me my active Postscript keywords."
- **Shopify linkage.** "Which Postscript subscribers are also Shopify customers?"
- **Recent opt-ins.** "Find SMS opt-ins from the last 7 days."
- **Subscriber lookup.** "Look up the subscriber record for this phone number."
- **Read-only tools.** The retrieval tools documented on this page are read-only, and the connection is established with a Postscript API key.

### How It Works

1. **Connect Postscript in CorpusIQ** by pasting your Postscript API key in the connector form.
2. **Add CorpusIQ to Perplexity** as a custom remote MCP server, using the endpoint from your CorpusIQ account settings.
3. **Perplexity asks** your subscriber and keyword records alongside its public answer.
4. **The answer names the records it used**, so a count can be checked against Postscript itself.

Direct MCP retrieval does not retain raw customer files or full connector response payloads; operational logs keep query text, per-user tool-call metadata and bounded outcome summaries for up to 30 days.

### Setup Steps

**In Postscript**

1. Open **Settings**, then **API**, and create a new API key (or copy an existing one).
2. Confirm the key was issued for the correct Postscript shop.

**In CorpusIQ**

3. Log in and open **Connectors**.
4. Find **Postscript**, click **Connect**, paste the API key and save.

**In Perplexity**

5. Open **Settings** and find the **MCP servers** section.
6. Add a custom MCP server and paste the endpoint:

```
https://mcp2.corpusiq.io/mcp
```

7. Connect and approve the CorpusIQ authorization page once.
8. Start a new thread and ask about a period, a phone number or a keyword.

### What Perplexity Can Read

- Your SMS subscriber list with phone numbers and Shopify customer linkage
- Subscriber details: opt-in date, source and status
- Your active opt-in keywords
- Individual subscriber and keyword records by ID
- List filters for email, phone number, Shopify customer ID and created or updated date ranges

The connection reads. It never sends SMS, edits a subscriber or changes a keyword.

### Example Perplexity Questions

**Subscribers**

- "How many new SMS subscribers did we get last month?"
- "Find SMS opt-ins from the last 7 days."
- "Look up the subscriber record for this phone number."

**Keywords**

- "Show me my active Postscript keywords."
- "Which opt-in keyword brought in the most subscribers?"

**Cross-source**

- "Which Postscript subscribers are also Shopify customers?" (requires the Shopify connector)
- "Compare new SMS subscribers last month with Klaviyo email subscribers." (requires the Klaviyo connector)

### Security

- **Read access only.** The connection reads the objects listed above. There is no path from Perplexity that sends SMS, edits a subscriber or changes a keyword.
- **Credential handled once.** The Postscript API key is stored for this connection.
- **Revocable at any time.** Disconnect Postscript in CorpusIQ and the connection ends.
- **Account-scoped.** Access follows the Postscript shop whose API key you connected.
- **Scoped direct-MCP retention.** Raw customer files and full connector payloads are not retained. Operational logs keep query text and bounded outcome summaries for up to 30 days.
- **TLS in transit** between Postscript, CorpusIQ, and Perplexity.

### Comparison: Postscript Screens vs Postscript in Perplexity

| Aspect | Postscript screens | CorpusIQ MCP with Perplexity |
|---|---|---|
| Input | Pick a subscriber filter or keyword view | A question about a period, a phone number or a keyword |
| Output | Lists you then interpret | An answer with the records behind it |
| Subscribers plus keywords | Switch between views | Asked in one question |
| Cross-source | Export to a spreadsheet | Asked across connectors |
| Write access | Yes, by you | None, read access only |

The screens show what the account recorded. Perplexity answers what it means alongside the records.

### FAQ: Common Questions

<details>
<summary><strong>Can Perplexity send SMS or change a subscriber in Postscript?</strong></summary>

No. The connection carries read access and there is no write tool. Subscribers and keywords are read only.
</details>

<details>
<summary><strong>Why does the connection say the API key is invalid?</strong></summary>

Regenerate the key in Postscript under Settings, then API, and paste it again. Whitespace around the key will break it.
</details>

<details>
<summary><strong>Why are no subscribers showing?</strong></summary>

Confirm the API key was issued for the correct Postscript shop. The key is scoped to one shop.
</details>

<details>
<summary><strong>Can Perplexity show campaign or message analytics?</strong></summary>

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
<summary><strong>Where is my Postscript data stored?</strong></summary>

CorpusIQ does not retain raw customer files or full connector response payloads. Retrieval happens on demand. Operational logs may persist for up to 30 days. See the [security documentation](../security/) for detail.
</details>

### Related Pages

- [Postscript connector reference](connectors/postscript.md) - connection requirements, visible objects and troubleshooting
- [Connect Postscript to ChatGPT](connect-postscript-to-chatgpt.md) - the same records asked from a ChatGPT thread
- [Connect Postscript to Claude](connect-postscript-to-claude.md) - subscribers and keywords inside a Claude conversation
- [Connect Klaviyo to Perplexity](connect-klaviyo-to-perplexity.md) - email and SMS marketing records in one place
- [Connect Shopify to Perplexity](connect-shopify-to-perplexity.md) - storefront orders and customer records
- [Browse all CorpusIQ connectors](connectors.md) - the full list

---

**Next steps:** [Start a free 30-day trial and connect Postscript](https://www.corpusiq.io/connectors?utm_source=docs&utm_medium=referral&utm_campaign=docs-connect-postscript-to-perplexity)

*Part of the MCP knowledge base at [corpusiq.io](https://www.corpusiq.io) - connect 40+ business tools to AI.*

---

*This Hermes repo is one of the largest structured collections of public AI, automation, business, and technology documentation. Content remains attributed to original authors and repositories. Indexed and organized by [www.CorpusIQ.io](https://www.corpusiq.io).*
