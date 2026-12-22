---
title: "Connect Podium to Claude via MCP - Reviews & Messaging"
description: "Connect Podium to Claude through CorpusIQ MCP. Ask about reviews, ratings, feedback and customer messages across your Podium locations, read-only."
category: Claude Integrations
tags: ["connect Podium to Claude", "Podium Claude integration", "Podium reviews in Claude", "MCP Podium connector", "reputation management in Claude", "CorpusIQ MCP"]
last_updated: "2026-12-22"
canonical: "https://www.corpusiq.io/docs/connect-podium-to-claude"
robots: "index,follow"
---

# How to Connect Podium to Claude with CorpusIQ MCP

Reviews, feedback, message threads and the contact record behind them all live in Podium. The questions about them - which location is collecting five-star reviews, what customers complained about this month, who is still waiting on a reply - get asked somewhere else, usually after someone exports a list and rebuilds what the account already knows. Connecting Podium to Claude through CorpusIQ MCP puts those records in the conversation, so the answer arrives with the review, the message or the contact behind it.

### Why Connect Podium to Claude?

- **Reviews in one question.** The average rating across Podium locations, and the individual reviews behind it.
- **Feedback across locations.** Customer feedback that never became a public review.
- **Messaging conversations.** The message threads with leads and customers, for the connected user's locations.
- **Contacts on demand.** The contacts that tie reviews and messages back to a customer.
- **Locations and organizations.** Which locations the connection can reach, and the organization they belong to.
- **Read path only.** Claude can read the documented Podium records. It never sends messages or edits a contact.

### How It Works

1. **Connect Podium to CorpusIQ** through its authorization flow.
2. **Connect CorpusIQ to Claude** as an MCP server, using the config block from your CorpusIQ account settings.
3. **Ask about the account** as you would ask a colleague who has the screens open.
4. **Claude answers** from the retrieved records and names the ones it used.

CorpusIQ uses read-only access for direct MCP live retrieval. It does not retain raw customer files or full connector response payloads; operational logs retain query text, per-user tool-call metadata, and bounded outcome summaries for up to 30 days.

### Setup Steps

**In CorpusIQ**

1. Log in and open **Connectors**.
2. Find **Podium**, click **Connect**, and approve the authorization screen.
3. Copy the MCP config block shown under **Settings, Integrations, Claude Desktop**.

**In Claude Desktop**

4. Open **Settings, Developer, Edit Config**. This opens `claude_desktop_config.json`.
5. Add the CorpusIQ entry:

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

6. Save the file and fully quit Claude Desktop. Not just the window: quit the application.
7. Reopen Claude, complete the device login when prompted, and the tools indicator appears next to the message box.

If the tools indicator does not appear, work through [Claude can't see CorpusIQ](troubleshooting/claude-cant-see-corpusiq.md) before changing anything else.

### What Claude Can Read

- The Podium locations the connected user can access, and the organizations the account belongs to
- Reviews for the connected user's Podium locations: rating, author, body and source site
- Customer feedback for the connected user's Podium locations
- Messaging conversations for the connected user's Podium locations
- Contacts for the connected user's Podium locations, to tie reviews and messages back to customers

The connection issues read calls only. Your Podium locations, reviews, feedback, messages and contacts are not modified.

### Example Claude Questions

**Reviews**

- "What is the average review rating across my Podium locations this month?"
- "Show me the reviews for the downtown location this quarter."

**Feedback**

- "Which customers left feedback that never became a review?"

**Messages and contacts**

- "What are the latest Podium message threads telling customers?"
- "Find the Podium contact for this customer."

**Locations**

- "Which Podium locations are collecting the most reviews?"

**Cross-source**

- "Compare this month's review themes with the deals in HubSpot." (requires the HubSpot connector)
- "Which reviewers also exist as contacts in Close?" (requires the Close connector)

### Security

- **Read access only.** The connection issues read calls for the records listed above. Claude cannot send messages or edit a contact.
- **Credential handled once.** Podium authorization happens through the consent flow, and the connection is tied to the account you approved.
- **Revocable at any time.** Disconnect Podium in CorpusIQ to end the connection.
- **Account-scoped.** Access follows the Podium account and locations you authorized.
- **Scoped direct-MCP retention.** Direct MCP retrieval fetches live. Raw customer files and full connector payloads are not retained. Operational logs keep query text, per-user tool-call metadata, and bounded outcome summaries for up to 30 days.
- **TLS in transit** between Podium, CorpusIQ, and Claude.

### Comparison: Podium Screens vs Podium Through Claude

| Aspect | Podium screens | CorpusIQ MCP with Claude |
|---|---|---|
| Input | Open a review, feedback, message or contact view | A question about a period, a location or a customer |
| Output | Lists you then read | An answer with the records behind it |
| Across objects | Switch between tabs | Asked in one question |
| Cross-source | Export to a spreadsheet | Asked across connectors |
| Write access | Yes, by you | None, the reads documented here only |

The screens show what the account recorded. Claude answers the question that crosses views.

### FAQ: Common Questions

<details>
<summary><strong>Can Claude send messages or change records in Podium?</strong></summary>

No. The connection reads the records listed above. Sending messages, requesting reviews and editing contacts stay in Podium, done by a person.
</details>

<details>
<summary><strong>What does the connector expose?</strong></summary>

Six read actions: the locations the connection can reach, the organizations the account belongs to, reviews with rating, author, body and source site, customer feedback, messaging conversations, and the contacts that tie reviews and messages to a customer. Most Podium data is scoped to a location, so the location list is the place to start.
</details>

<details>
<summary><strong>Does it return review invitations or response-rate metrics?</strong></summary>

No. The connector returns the records listed above: the review itself, the feedback, the message thread and the contact. Review invitations and response-rate reporting are computed in Podium's dashboard and are not part of this connector's payload.
</details>

<details>
<summary><strong>How do I ask about one location?</strong></summary>

Start with the location list, then ask the follow-up question naming the location you want. Most Podium data is scoped to a location, so an answer that silently mixes locations is plausible and wrong. Naming the location in the question keeps the answer auditable.
</details>

<details>
<summary><strong>How current is the data?</strong></summary>

Live. Locations, reviews, feedback, messages and contacts are read when you ask, so a review left a minute ago is already visible.
</details>

<details>
<summary><strong>Where is my data stored?</strong></summary>

CorpusIQ does not retain raw customer files or full connector response payloads. Retrieval happens on demand. Operational logs may persist for up to 30 days. See our [security documentation](../security/) for the detail.
</details>

### Related Pages

- [Connect Podium to ChatGPT](connect-podium-to-chatgpt.md) - the same records asked from a ChatGPT thread
- [Connect Podium to Perplexity](connect-podium-to-perplexity.md) - Podium review data beside Perplexity's public answer
- [Connect HubSpot to Claude](connect-hubspot-to-claude.md) - CRM contacts, deals and companies
- [Connect Close to Claude](connect-close-to-claude.md) - leads, opportunities and sales rep activity
- [Browse all CorpusIQ connectors](connectors.md) - the full list

---

**Next steps:** [Start a free 30-day trial and connect Podium](https://www.corpusiq.io/connectors/claude?utm_source=docs&utm_medium=referral&utm_campaign=docs-connect-podium-to-claude)

*Part of the MCP knowledge base at [corpusiq.io](https://www.corpusiq.io) - connect 40+ business tools to AI.*

---

*This Hermes repo is one of the largest structured collections of public AI, automation, business, and technology documentation. Content remains attributed to original authors and repositories. Indexed and organized by [www.CorpusIQ.io](https://www.corpusiq.io).*
