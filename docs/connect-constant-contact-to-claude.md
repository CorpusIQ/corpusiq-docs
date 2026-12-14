---
title: "Connect Constant Contact to Claude via MCP - Email Campaigns"
description: "Connect Constant Contact to Claude through CorpusIQ MCP. Ask which campaigns went out, who is on each list and what is scheduled, read-only."
category: Claude Integrations
tags: ["connect Constant Contact to Claude", "Constant Contact Claude integration", "MCP Constant Contact connector", "Constant Contact email campaigns", "email list size", "CorpusIQ MCP"]
last_updated: "2026-12-14"
canonical: "https://www.corpusiq.io/docs/connect-constant-contact-to-claude"
robots: "index,follow"
---

# How to Connect Constant Contact to Claude with CorpusIQ MCP

The Constant Contact dashboard knows what you sent and who received it. It does not know what happened next: whether the send week shows up in site sessions, whether the orders landed, whether the list is holding. Those answers sit in other systems. Connecting Constant Contact to Claude through CorpusIQ MCP puts the campaign record in the same conversation as the store and the analytics, so one question can span the send and its effect.

### Why Connect Constant Contact to Claude?

- **Campaign inventory.** Your last ten campaigns, their status and what is still scheduled, in one answer.
- **List shape.** How big each list is and which one grew the most this quarter.
- **The week ahead.** What is queued to send before Friday.
- **Contact search.** Find contacts on a domain or with a given tag and count them by list.
- **Send days beside site sessions.** Compare a send date with site traffic on the same day, when the analytics connector is connected.
- **Read path only.** The connection reads campaigns, contacts and lists. It cannot send mail, schedule a campaign, edit a contact or move anybody between lists.

### How It Works

1. **Connect Constant Contact to CorpusIQ** from the Connectors screen and approve read access on the Constant Contact consent page.
2. **Connect CorpusIQ to Claude** as an MCP server, using the config block from your CorpusIQ account settings.
3. **CorpusIQ translates** your question into Constant Contact API calls, retrieves the matching campaigns, contacts and lists, and assembles the records.
4. **Claude answers** from that retrieved content, naming the campaigns and lists behind each figure.

CorpusIQ uses read-only access for direct MCP live retrieval. It does not retain raw customer files or full connector response payloads; operational logs retain query text, per-user tool-call metadata, and bounded outcome summaries for up to 30 days.

### Setup Steps

**In CorpusIQ**

1. Log in and open **Connectors**.
2. Find **Constant Contact** and click **Connect**.
3. Sign in to Constant Contact when the consent screen appears and approve read access.
4. Constant Contact turns from gray to green.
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

- Email campaigns and their status: sent, scheduled and draft
- Contacts, with search and filtering
- Contact lists and their membership

The connection issues read calls only. The connector returns send-level data rather than deep engagement reporting, so opens and clicks in detail remain a Constant Contact dashboard question.

### Example Claude Questions

**Campaigns**

- "Show me my last 10 campaigns and which of them are still scheduled."
- "What is scheduled to send this week?"
- "Which campaigns are sitting in draft?"
- "List every campaign that went out last quarter, with send dates."

**Lists and contacts**

- "How big is each of my email lists, and which one grew the most this quarter?"
- "Find the contacts whose address ends in gmail.com and count them by list."
- "How many contacts joined a list in the last 30 days?"

**Cross-source**

- "Compare my send days to site sessions on the same days and tell me where they line up." (requires Google Analytics connected)
- "Did last week's newsletter move sales?" (requires Shopify connected)

### Security

- **Read access only.** The connection reads campaigns, contacts and lists. No send, schedule or contact-edit path is exposed to the assistant.
- **Revocable at any time.** Disconnect the connector in CorpusIQ; Constant Contact OAuth tokens refresh automatically, and a disconnect ends access.
- **Account-scoped.** The connection sees the Constant Contact account you authorized. Lists and campaigns in a different login stay out of reach.
- **Scoped direct-MCP retention.** Direct MCP retrieval is read-only. Raw customer files and full connector payloads are not retained. Operational logs keep query text, per-user tool-call metadata, and bounded outcome summaries for up to 30 days.
- **TLS in transit** between Constant Contact, CorpusIQ, and Claude.

### Comparison: Constant Contact Reports vs Constant Contact Through Claude

| Aspect | Constant Contact reporting | CorpusIQ MCP with Claude |
|---|---|---|
| Input | Pick a campaign or a list report | A question about a period or a segment |
| Campaign plus list | Two screens | One answer |
| Send effect on revenue | Separate store report | Same conversation as the campaign |
| Ad-hoc questions | Build the view first | Just ask |
| Write access | Full, by you | None, read access only |

Constant Contact reporting tells you what was sent. Claude answers what it was worth.

### FAQ: Common Questions

<details>
<summary><strong>Can Claude send or schedule an email campaign?</strong></summary>

No. The connector has no send, schedule or draft path. Campaigns are read as records; sending stays in Constant Contact, done by a person.
</details>

<details>
<summary><strong>Can Claude edit a contact or move it between lists?</strong></summary>

No. Contacts and list membership are read-only. Edits stay in Constant Contact.
</details>

<details>
<summary><strong>Why is a campaign missing?</strong></summary>

Check that it exists in the account you authorized. Accounts with more than one login can have lists and campaigns split across them, and the connector can only see what the authorized account owns.
</details>

<details>
<summary><strong>Why do opens and clicks not match the dashboard?</strong></summary>

The connector returns send-level data rather than deep engagement reporting. For opens, clicks and bounce detail, check the Constant Contact dashboard itself.
</details>

<details>
<summary><strong>How current is the data?</strong></summary>

Live. Campaigns, contacts and lists are read when you ask. A send made minutes ago can still read as in progress, which is a timing fact, not a connector fault.
</details>

<details>
<summary><strong>Where is my data stored?</strong></summary>

CorpusIQ does not retain raw customer files or full connector response payloads. Retrieval happens on demand. Operational logs may persist for up to 30 days. See our [security documentation](../security/) for detail.
</details>

### Related Pages

- [Constant Contact connector reference](connectors/constantcontact.md) - what is visible and what to check when it is not
- [Connect Constant Contact to ChatGPT](connect-constant-contact-to-chatgpt.md) - the same campaign questions inside a ChatGPT thread
- [Connect Constant Contact to Perplexity](connect-constant-contact-to-perplexity.md) - send days beside Perplexity's public answer
- [Connect Mailchimp to Claude](connect-mailchimp-to-claude.md) - the other email platform, read the same way
- [Connect Klaviyo to Claude](connectors/connect-klaviyo-to-claude.md) - email and SMS beside the store
- [Connect ActiveCampaign to Claude](connect-activecampaign-to-claude.md) - automation and lifecycle campaigns
- [Connect Shopify to Claude](connect-shopify-to-claude.md) - the revenue side of the comparison

---

**Next steps:** [Start a free 30-day trial and connect Constant Contact](https://www.corpusiq.io/pricing?utm_source=docs&utm_medium=referral&utm_campaign=docs-connect-constant-contact-to-claude)

*Part of the MCP knowledge base at [corpusiq.io](https://www.corpusiq.io) - connect 40+ business tools to AI.*

---

*This Hermes repo is one of the largest structured collections of public AI, automation, business, and technology documentation. Content remains attributed to original authors and repositories. Indexed and organized by [www.CorpusIQ.io](https://www.corpusiq.io).*
