---
title: "Connect GoHighLevel to Claude via MCP - Agency CRM"
description: "Connect GoHighLevel to Claude through CorpusIQ MCP. Ask about contacts, pipeline opportunities, appointments and payments in plain English, read-only."
category: Claude Integrations
tags: ["connect GoHighLevel to Claude", "GoHighLevel Claude integration", "LeadConnector Claude integration", "MCP GoHighLevel connector", "GoHighLevel pipeline in Claude", "CorpusIQ MCP"]
last_updated: "2026-12-19"
canonical: "https://www.corpusiq.io/docs/connect-gohighlevel-to-claude"
robots: "index,follow"
---

# How to Connect GoHighLevel to Claude with CorpusIQ MCP

Contacts, pipeline opportunities, appointments, conversations and payment orders for an agency sub-account all live in GoHighLevel. The questions about them get asked somewhere else, usually after someone exports a list and rebuilds what the account already knows. Connecting GoHighLevel to Claude through CorpusIQ MCP puts those records in the conversation, so the answer arrives with the contact or the opportunity behind it.

### Why Connect GoHighLevel to Claude?

- **Pipeline health in one question.** How many opportunities are open, and which stage they sit in.
- **Appointments without a calendar click.** Appointments booked this week, or within a date range.
- **Conversation history.** Find a thread and read the full message history across SMS, email and calls.
- **Payments and forms.** What was collected in a period, and which forms the location runs.
- **Contacts on demand.** Search by name, email or phone, with custom fields and tags.
- **Read path only.** Claude can read CRM records. It never sends messages, books appointments or charges customers.

### How It Works

1. **Connect GoHighLevel to CorpusIQ** through its OAuth flow, picking the sub-account (location) you want read.
2. **Connect CorpusIQ to Claude** as an MCP server, using the config block from your CorpusIQ account settings.
3. **Ask about the account** as you would ask a colleague who has the screens open.
4. **Claude answers** from the retrieved records and names the ones it used.

CorpusIQ uses read-only access for direct MCP live retrieval. It does not retain raw customer files or full connector response payloads; operational logs retain query text, per-user tool-call metadata, and bounded outcome summaries for up to 30 days.

### Setup Steps

**In CorpusIQ**

1. Log in and open **Connectors**.
2. Find **GoHighLevel (LeadConnector)**, click **Connect**, sign in, and choose the sub-account (location) you want CorpusIQ to read.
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

- Location details: name, address, phone, timezone and plan
- Contacts with their custom fields and tags, plus search by name, email or phone
- Opportunities (pipeline deals) and individual opportunity details
- Calendars and appointments, with optional date-range filters
- Conversation threads across SMS, email and calls, including full message history
- Payment orders and the forms configured in the location

The connection issues read calls only. Your GoHighLevel contacts, opportunities, calendars, conversations, payments and forms are not modified.

### Example Claude Questions

**Pipeline**

- "How many opportunities are in my pipeline?"
- "Show me the open opportunities by stage."

**Appointments**

- "Show me appointments booked this week."

**Conversations and contacts**

- "Find the conversation thread with Jane Doe."
- "Look up the contacts tagged as a new lead."
- "Find the GoHighLevel contact for this phone number."

**Payments and forms**

- "List payments collected in the last 30 days."
- "What forms do I have set up?"

**Cross-source**

- "Compare this month's payments with the invoices in QuickBooks." (requires the QuickBooks connector)
- "Which new leads from last week also exist as contacts in HubSpot?" (requires the HubSpot connector)

### Security

- **Read access only.** The connection issues read calls for the records listed above. Claude cannot send messages, book appointments or charge customers.
- **Credential handled once.** GoHighLevel sign-in happens through the OAuth flow, and the connection is tied to the sub-account you picked.
- **Revocable at any time.** Disconnect GoHighLevel in CorpusIQ to end the connection.
- **Account-scoped.** Access follows the GoHighLevel sub-account (location) you authorized.
- **Scoped direct-MCP retention.** Direct MCP retrieval is read-only. Raw customer files and full connector payloads are not retained. Operational logs keep query text, per-user tool-call metadata, and bounded outcome summaries for up to 30 days.
- **TLS in transit** between GoHighLevel, CorpusIQ, and Claude.

### Comparison: GoHighLevel Screens vs GoHighLevel Through Claude

| Aspect | GoHighLevel screens | CorpusIQ MCP with Claude |
|---|---|---|
| Input | Open a contact, pipeline, calendar or conversation view | A question about a period, a contact or a stage |
| Output | Lists you then read | An answer with the records behind it |
| Across objects | Switch between tabs | Asked in one question |
| Cross-source | Export to a spreadsheet | Asked across connectors |
| Write access | Yes, by you | None, the reads documented here only |

The screens show what the sub-account recorded. Claude answers the question that crosses views.

### FAQ: Common Questions

<details>
<summary><strong>Can Claude send messages or change records in GoHighLevel?</strong></summary>

No. The connection reads the records listed above. Sending messages, booking appointments, editing contacts and charging customers stay in GoHighLevel, done by a person.
</details>

<details>
<summary><strong>Why does the connection say "Location not authorized"?</strong></summary>

During OAuth you may have picked the wrong sub-account. Disconnect and reconnect to choose the right one.
</details>

<details>
<summary><strong>Why are conversations missing?</strong></summary>

The conversations API requires the `conversations.readonly` scope. If you connected before that scope was added, reconnect to refresh the connection.
</details>

<details>
<summary><strong>Why is my pipeline empty?</strong></summary>

Make sure your opportunities live in the location you authorized, not a sibling sub-account.
</details>

<details>
<summary><strong>How current is the data?</strong></summary>

Live. Contacts, opportunities, appointments and payments are read when you ask, so a record created a minute ago is already visible.
</details>

<details>
<summary><strong>Where is my data stored?</strong></summary>

CorpusIQ does not retain raw customer files or full connector response payloads. Retrieval happens on demand. Operational logs may persist for up to 30 days. See our [security documentation](../security/) for the detail.
</details>

### Related Pages

- [GoHighLevel connector reference](connectors/gohighlevel.md) - what is visible and what to check when it is not
- [Connect GoHighLevel to ChatGPT](connect-gohighlevel-to-chatgpt.md) - the same records asked from a ChatGPT thread
- [Connect GoHighLevel to Perplexity](connect-gohighlevel-to-perplexity.md) - agency CRM data beside Perplexity's public answer
- [Connect HubSpot to Claude](connect-hubspot-to-claude.md) - CRM contacts, deals and companies
- [Connect Close to Claude](connect-close-to-claude.md) - leads, opportunities and sales rep activity
- [Browse all CorpusIQ connectors](connectors.md) - the full list

---

**Next steps:** [Start a free 30-day trial and connect GoHighLevel](https://www.corpusiq.io/connectors/claude?utm_source=docs&utm_medium=referral&utm_campaign=docs-connect-gohighlevel-to-claude)

*Part of the MCP knowledge base at [corpusiq.io](https://www.corpusiq.io) - connect 40+ business tools to AI.*

---

*This Hermes repo is one of the largest structured collections of public AI, automation, business, and technology documentation. Content remains attributed to original authors and repositories. Indexed and organized by [www.CorpusIQ.io](https://www.corpusiq.io).*
