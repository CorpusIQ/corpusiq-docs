---
title: "Connect Postscript to Claude via MCP - SMS Subscribers"
description: "Connect Postscript to Claude through CorpusIQ MCP. Ask about SMS subscribers, opt-ins and keywords in plain English, read-only."
category: Claude Integrations
tags: ["connect Postscript to Claude", "Postscript Claude integration", "MCP Postscript connector", "Postscript subscribers in Claude", "Postscript SMS keywords", "CorpusIQ MCP"]
last_updated: "2026-12-16"
canonical: "https://www.corpusiq.io/docs/connect-postscript-to-claude"
robots: "index,follow"
---

# How to Connect Postscript to Claude with CorpusIQ MCP

Subscribers, opt-in keywords and the Shopify customer behind each opt-in are recorded in Postscript. The questions about that list get asked somewhere else, usually after someone exports a list and rebuilds what the account already knows. Connecting Postscript to Claude through CorpusIQ MCP puts those records in the conversation, so the answer arrives with the subscriber or the keyword behind it.

### Why Connect Postscript to Claude?

- **Subscriber growth in one question.** How many new SMS subscribers arrived last month or in the last 7 days.
- **Active opt-in keywords.** Which keywords the shop uses and which one brings people in.
- **Shopify linkage.** Which Postscript subscribers are also Shopify customers.
- **Subscriber records on demand.** Opt-in date, source and status for one phone number or email.
- **Filters built in.** Search by email, phone number, Shopify customer ID or a created or updated date range.
- **Read path only.** Claude can read subscribers and keywords. It cannot send SMS, edit a subscriber or change a keyword.

### How It Works

1. **Create a Postscript API key.** Open Settings, then API, in Postscript and copy the key.
2. **Connect Postscript to CorpusIQ** by pasting the key on the Postscript connector form.
3. **Connect CorpusIQ to Claude** as an MCP server, using the config block from your CorpusIQ account settings.
4. **Claude answers** from the retrieved subscribers and keywords, naming the records it used.

CorpusIQ uses read-only access for direct MCP live retrieval. It does not retain raw customer files or full connector response payloads; operational logs retain query text, per-user tool-call metadata, and bounded outcome summaries for up to 30 days.

### Setup Steps

**In Postscript**

1. Open **Settings**, then **API**, and create a new API key (or copy an existing one).

**In CorpusIQ**

2. Log in and open **Connectors**.
3. Find **Postscript**, click **Connect**, paste the API key and save.
4. Copy the MCP config block shown under **Settings, Integrations, Claude Desktop**.

**In Claude Desktop**

5. Open **Settings, Developer, Edit Config**. This opens `claude_desktop_config.json`.
6. Add the CorpusIQ entry:

```json
{
  "mcpServers": {
    "corpusiq": {
      "command": "npx",
      "args": [
        "-y",
        "mcp-remote",
        "https://mcp2.corpusiq.io/mcp"
      ]
    }
  }
}
```

7. Save the file and fully quit Claude Desktop. Not just the window: quit the application.
8. Reopen Claude, complete the device login when prompted, and the tools indicator appears next to the message box.

If the tools indicator does not appear, work through [Claude can't see CorpusIQ](troubleshooting/claude-cant-see-corpusiq.md) before changing anything else.

### What Claude Can Read

- Your SMS subscriber list with phone numbers and Shopify customer linkage
- Subscriber details: opt-in date, source and status
- Your active opt-in keywords
- Individual subscriber and keyword records by ID

The connection issues read calls only. Your Postscript subscribers, keywords and shop settings are not modified.

### Example Claude Questions

**Subscribers**

- "How many new SMS subscribers did we get last month?"
- "Find SMS opt-ins from the last 7 days."
- "Show me the subscriber record for this phone number."

**Keywords**

- "Show me my active Postscript keywords."
- "Which opt-in keyword brought in the most subscribers?"

**Cross-source**

- "Which Postscript subscribers are also Shopify customers?" (requires the Shopify connector)
- "Compare new SMS subscribers last month with Klaviyo email subscribers." (requires the Klaviyo connector)

### Security

- **Read access only.** The connection issues read calls for subscribers and opt-in keywords. Claude cannot send SMS, edit a subscriber or change a keyword.
- **Credential handled once.** The Postscript API key is stored for this connection.
- **Revocable at any time.** Disconnect Postscript in CorpusIQ to end the connection.
- **Account-scoped.** Access follows the Postscript shop whose API key you connected.
- **Scoped direct-MCP retention.** Direct MCP retrieval is read-only. Raw customer files and full connector payloads are not retained. Operational logs keep query text, per-user tool-call metadata, and bounded outcome summaries for up to 30 days.
- **TLS in transit** between Postscript, CorpusIQ, and Claude.

### Comparison: Postscript Screens vs Postscript Through Claude

| Aspect | Postscript screens | CorpusIQ MCP with Claude |
|---|---|---|
| Input | Pick a subscriber filter or keyword view | A question about a period, a phone number or a keyword |
| Output | Lists you then read | An answer with the records behind it |
| Subscribers plus keywords | Switch between views | Asked in one question |
| Cross-source | Export to a spreadsheet | Asked across connectors |
| Write access | Yes, by you | None, read access only |

The screens show what the shop recorded. Claude answers the question that crosses views.

### FAQ: Common Questions

<details>
<summary><strong>Can Claude send SMS or change a subscriber in Postscript?</strong></summary>

No. The connection reads the SMS subscriber list, subscriber records and active opt-in keywords. Sending SMS, editing a subscriber and changing a keyword stay in Postscript, done by a person.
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
<summary><strong>Can Claude show campaign or message analytics?</strong></summary>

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

CorpusIQ does not retain raw customer files or full connector response payloads. Retrieval happens on demand. Operational logs may persist for up to 30 days. See our [security documentation](../security/) for detail.
</details>

### Related Pages

- [Postscript connector reference](connectors/postscript.md) - what is visible and what to check when it is not
- [Connect Postscript to ChatGPT](connect-postscript-to-chatgpt.md) - the same records asked from a ChatGPT thread
- [Connect Postscript to Perplexity](connect-postscript-to-perplexity.md) - SMS subscriber data beside Perplexity's public answer
- [Connect Klaviyo to Claude](connectors/connect-klaviyo-to-claude.md) - email and SMS marketing records in one place
- [Connect Shopify to Claude](connect-shopify-to-claude.md) - storefront orders and customer records
- [Browse all CorpusIQ connectors](connectors.md) - the full list

---

**Next steps:** [Start a free 30-day trial and connect Postscript](https://www.corpusiq.io/connectors?utm_source=docs&utm_medium=referral&utm_campaign=docs-connect-postscript-to-claude)

*Part of the MCP knowledge base at [corpusiq.io](https://www.corpusiq.io) - connect 40+ business tools to AI.*

---

*This Hermes repo is one of the largest structured collections of public AI, automation, business, and technology documentation. Content remains attributed to original authors and repositories. Indexed and organized by [www.CorpusIQ.io](https://www.corpusiq.io).*
