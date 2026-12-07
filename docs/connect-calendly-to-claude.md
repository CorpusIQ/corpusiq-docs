---
title: "Connect Calendly to Claude via MCP - Booked Meetings"
description: "Connect Calendly to Claude through CorpusIQ MCP. Ask which prospects booked, who showed up, and which event types fill the week, read from live Calendly."
category: Claude Integrations
tags: ["connect Calendly to Claude", "Calendly Claude integration", "MCP Calendly connector", "Calendly data to Claude", "meeting booking analysis", "CorpusIQ MCP"]
last_updated: "2026-12-07"
canonical: "https://www.corpusiq.io/docs/connect-calendly-to-claude"
robots: "index,follow"
---

# How to Connect Calendly to Claude with CorpusIQ MCP

A booking link is a record of intent. Someone chose a slot, answered the intake questions, and either showed up or did not. Most teams never read that record as data, because it lives in a tool nobody reports from.

Connecting Calendly through CorpusIQ MCP turns the booking history into something you can question in plain language, next to the CRM and revenue data that explains what the meetings were worth.

### Why Connect Calendly to Claude?

- **Booked versus held.** "How many demos were booked last month, and how many actually happened?"
- **Intent quality.** "Which event types bring in the highest-value prospects?" (with CRM connected)
- **Intake answers.** "What do prospects say their budget is when they book a discovery call?"
- **No-show patterns.** "Which day of the week has the most cancellations?"
- **Source attribution.** "Which campaigns send people to the demo link, and how many convert?" (with ads connected)
- **Read-only by scope.** The connection reads booking data. It cannot create, reschedule, or cancel anything.

### How It Works

1. **Connect Calendly to CorpusIQ** through the Calendly consent screen and approve read access.
2. **Connect CorpusIQ to Claude** as an MCP server, using the config block from your CorpusIQ account settings.
3. **CorpusIQ translates** the question into Calendly queries, retrieves the matching events, invitees and answers, and returns them.
4. **Claude answers** from that retrieved content, naming the events it used.

CorpusIQ uses read-only access for direct MCP live retrieval. It does not retain raw customer files or full connector response payloads; operational logs retain query text, per-user tool-call metadata, and bounded outcome summaries for up to 30 days.

### Setup Steps

**In CorpusIQ**

1. Log in and open **Connectors**.
2. Select **Calendly**.
3. Sign in to Calendly when the consent screen appears and approve the read access it asks for.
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
        "-y", "mcp-remote",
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

- Scheduled events and their full details
- Event types, meaning the booking links you publish
- Invitees on any event, including answers to your intake questions
- Organization members
- Availability schedules
- Your Calendly profile

The connection issues read calls only. Your Calendly events and booking links are not modified.

### Example Claude Questions

**Booking volume**

- "How many events were booked through each of my event types this quarter?"
- "Show me every discovery call booked in the last 30 days with the invitee name."

**Show rate**

- "How many bookings last month were cancelled, and by whom?"
- "Which event type has the worst attended-to-booked ratio?"

**Intake quality**

- "Summarise the intake answers on the demo calls booked this month."
- "Which prospects gave a team size above 50 when they booked?"

**Cross-source**

- "For meetings with accounts that have an open deal, how did the deal stage change afterwards?" (requires the CRM connector)
- "Which ad campaign drove the most demo bookings last quarter?" (requires an ads connector)

### Security

- **Read access only.** Calendly grants the connection read access to events, invitees and event types. Claude cannot change your calendar or your booking links.
- **Account-scoped.** Access follows the Calendly account you approve. A second account, personal or work, is authorized separately.
- **Revocable at any time.** Disconnect in CorpusIQ, or revoke the grant from your Calendly account settings. Either ends the connection.
- **Scoped direct-MCP retention.** Direct MCP retrieval is read-only. Raw customer files and full connector payloads are not retained. Operational logs keep query text, per-user tool-call metadata, and bounded outcome summaries for up to 30 days.
- **TLS in transit** between Calendly, CorpusIQ, and Claude.

### Comparison: Calendly Reports vs Calendly Through Claude

| Aspect | Calendly analytics | CorpusIQ MCP with Claude |
|---|---|---|
| Input | Fixed report views and date filters | A question about a period or a segment |
| Output | Charts and counts | An answer with the events behind it |
| Invitee answers | Export and inspect by hand | Asked directly, summarised across bookings |
| Cross-source | Manual comparison | Asked across connectors |
| Write access | Yes, by you | None, read access only |

Calendly analytics tells you how many booked. Claude answers why the bookings converted.

### FAQ: Common Questions

<details>
<summary><strong>Can Claude book or cancel meetings through this connection?</strong></summary>

No. The connection reads events, invitees, event types and availability. Creating, rescheduling, cancelling and inviting are not available, and no write permission is requested.
</details>

<details>
<summary><strong>Does it work with a free Calendly account?</strong></summary>

Yes. Any Calendly tier can be connected. The amount of history available depends on what the account holds.
</details>

<details>
<summary><strong>Why are invitee answers missing on some events?</strong></summary>

Calendly exposes intake answers only for event types where you enabled custom questions. Events booked through a link without questions return the invitee record and nothing more.
</details>

<details>
<summary><strong>Can it see a second Calendly account?</strong></summary>

Each account is authorized on its own. Connect the work account and the personal account independently, and ask questions against whichever one holds the bookings you need.
</details>

<details>
<summary><strong>How current is the data?</strong></summary>

Live. Events are read at the moment you ask, so a booking made an hour ago is visible to the next question.
</details>

<details>
<summary><strong>Where is my booking data stored?</strong></summary>

CorpusIQ does not retain raw customer files or full connector response payloads. Retrieval happens on demand. Operational logs may persist for up to 30 days. See the [security documentation](../security/) for detail.
</details>

### Related Pages

- [Connect Google Calendar to Claude](connect-google-calendar-to-claude.md) - the calendar itself, read the same way
- [Connect Calendly to ChatGPT](connect-calendly-to-chatgpt.md) - the same booking questions inside a ChatGPT thread
- [Connect Calendly to Perplexity](connect-calendly-to-perplexity.md) - bookings beside the outside view of what a normal show rate is
- [Connect Close to Claude](connect-close-to-claude.md) - the pipeline the booked calls feed
- [Connect HubSpot to Claude](connect-hubspot-to-claude.md) - deals and contacts behind each meeting
- [Connect Google Analytics to Claude](connect-google-analytics-to-claude.md) - the campaigns that send people to the booking link

---

**Next steps:** [Start a free 30-day trial and connect Calendly](https://www.corpusiq.io/pricing?utm_source=docs&utm_medium=referral&utm_campaign=docs-connect-calendly-to-claude)

*Part of the MCP knowledge base at [corpusiq.io](https://www.corpusiq.io) - connect 40+ business tools to AI.*

---

*This Hermes repo is one of the largest structured collections of public AI, automation, business, and technology documentation. Content remains attributed to original authors and repositories. Indexed and organized by [www.CorpusIQ.io](https://www.corpusiq.io).*
