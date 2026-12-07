---
title: "Connect Close to Claude via MCP - Pipeline in Chat"
description: "Connect Close to Claude through CorpusIQ MCP. Ask which deals are stalled, what reps logged, and which leads went quiet, read from your live CRM."
category: Claude Integrations
tags: ["connect Close to Claude", "Close CRM Claude integration", "MCP Close connector", "Close CRM data to Claude", "outbound pipeline analysis", "CorpusIQ MCP"]
last_updated: "2026-12-07"
canonical: "https://www.corpusiq.io/docs/connect-close-to-claude"
robots: "index,follow"
---

# How to Connect Close to Claude with CorpusIQ MCP

Outbound sales data has a shape that reports flatten: a lead, the calls and emails against it, the opportunity it became, and the moment it went quiet. The gap between the last activity and today is usually the answer, and it lives between three screens.

Connecting Close through CorpusIQ MCP lets you ask that question directly, and get an answer with the leads and activities behind it.

### Why Connect Close to Claude?

- **Stalled pipeline.** "Which opportunities have had no activity in 21 days?"
- **Rep activity.** "What did each rep log last week, split by calls, emails and meetings?"
- **Lead search.** "Find every lead or contact that mentions this domain."
- **Forecast sanity.** "What is the total value of opportunities expected to close this quarter?"
- **Sequence follow-through.** "Which leads are in an active sequence and not replying?"
- **Read-only by key scope.** The connection reads leads, opportunities and activities. It cannot create leads, move stages, or log activity.

### How It Works

1. **Create an API key in Close** under Settings, API Keys.
2. **Connect Close to CorpusIQ** by pasting the key into the connector form.
3. **Connect CorpusIQ to Claude** as an MCP server, using the config block from your CorpusIQ account settings.
4. **Claude answers** from the retrieved leads, opportunities and activities, naming the records it used.

CorpusIQ uses read-only access for direct MCP live retrieval. It does not retain raw customer files or full connector response payloads; operational logs retain query text, per-user tool-call metadata, and bounded outcome summaries for up to 30 days.

### Setup Steps

**In Close**

1. Open **Settings, API Keys**.
2. Generate a new key, or copy an existing one, preferably one with organization-wide read access.

**In CorpusIQ**

3. Log in and open **Connections**.
4. Find **Close**, click **Connect**, paste the key and save.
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

- Leads with status, contacts and addresses
- Full lead detail, including custom fields
- Opportunities with value, status and expected close date
- Activities: calls, emails, notes and meetings with timestamps
- Full-text search across leads, contacts and opportunities
- Organization users, so activity can be attributed to a rep

The connection issues read calls only. Your Close leads, opportunities and activity log are not modified.

### Example Claude Questions

**Pipeline health**

- "Show me opportunities closing this month with a value above $10,000."
- "Which deals have had no activity in the last 21 days?"
- "What is open pipeline by stage and by rep?"

**Rep activity**

- "What did the team log last week, split by calls, emails and meetings?"
- "Which rep has the most open opportunities, and the fewest logged calls?"

**Lead research**

- "Search Close for every lead and contact mentioning this company."
- "Which leads came in from the website form last quarter and never got a call?"

**Cross-source**

- "For accounts with an open deal, what is the billing history?" (requires an accounting connector)
- "Which booked demos turned into opportunities?" (requires Calendly connected)

### Security

- **Read access only.** The API key is used to read leads, opportunities and activities. Claude cannot create, update, or delete records.
- **Key-scoped access.** What the connection sees is what the key can see. A user-scoped key returns that user's view; an organization-wide key returns the whole team's.
- **Revocable at any time.** Revoke the key in Close, or disconnect the connector in CorpusIQ. Either ends the connection.
- **Scoped direct-MCP retention.** Direct MCP retrieval is read-only. Raw customer files and full connector payloads are not retained. Operational logs keep query text, per-user tool-call metadata, and bounded outcome summaries for up to 30 days.
- **TLS in transit** between Close, CorpusIQ, and Claude.

### Comparison: Close Reports vs Close Through Claude

| Aspect | Close reports and smart views | CorpusIQ MCP with Claude |
|---|---|---|
| Input | Saved views and filters you maintain | A question about a period or a segment |
| Output | Lists and counts | An answer with the records behind it |
| Activity gaps | Built one view at a time | Asked across every open opportunity |
| Cross-source | Manual comparison | Asked across connectors |
| Write access | Yes, by you | None, read access only |

The smart view shows the pipeline you asked for. Claude answers the question you did not think to build a view for.

### FAQ: Common Questions

<details>
<summary><strong>Can Claude update a lead or move a deal?</strong></summary>

No. The connection reads leads, opportunities and activities only. Stage changes, edits, new leads and logged calls all stay in Close, done by a person.
</details>

<details>
<summary><strong>Why does Claude see fewer leads than I do in Close?</strong></summary>

Close scopes what an API key can read. A key generated for one user returns that user's records. Generate a key with organization-wide access if the questions need the whole team's pipeline.
</details>

<details>
<summary><strong>Does the key expire?</strong></summary>

Close keeps a key until it is revoked. If a key is rotated in Close, update it in CorpusIQ Connections, or the connector reports an authentication failure.
</details>

<details>
<summary><strong>Can it search across custom fields?</strong></summary>

Lead detail includes custom fields, so questions about them work once you name the field. Full-text search covers leads, contacts and opportunities.
</details>

<details>
<summary><strong>How current is the data?</strong></summary>

Live. Each question reads Close at the moment you ask, so a call logged this morning shows up in the afternoon.
</details>

<details>
<summary><strong>Where is my CRM data stored?</strong></summary>

CorpusIQ does not retain raw customer files or full connector response payloads. Retrieval happens on demand. Operational logs may persist for up to 30 days. See the [security documentation](../security/) for detail.
</details>

### Related Pages

- [Connect HubSpot to Claude](connect-hubspot-to-claude.md) - the same pipeline questions against HubSpot
- [Connect Salesforce to Claude](connect-salesforce-to-claude.md) - enterprise CRM read the same way
- [Connect Calendly to Claude](connect-calendly-to-claude.md) - the bookings that start the outbound motion
- [Connect Close to ChatGPT](connect-close-to-chatgpt.md) - the same pipeline questions inside a ChatGPT thread
- [Connect Close to Perplexity](connect-close-to-perplexity.md) - pipeline gaps beside the outside view of normal conversion
- [Connect Stripe to Claude](connect-stripe-to-claude.md) - what closed deals actually paid

---

**Next steps:** [Start a free 30-day trial and connect Close](https://www.corpusiq.io/pricing?utm_source=docs&utm_medium=referral&utm_campaign=docs-connect-close-to-claude)

*Part of the MCP knowledge base at [corpusiq.io](https://www.corpusiq.io) - connect 40+ business tools to AI.*

---

*This Hermes repo is one of the largest structured collections of public AI, automation, business, and technology documentation. Content remains attributed to original authors and repositories. Indexed and organized by [www.CorpusIQ.io](https://www.corpusiq.io).*
