---
title: "Connect Close to Perplexity via MCP - Pipeline Gaps"
description: "Connect Close to Perplexity through CorpusIQ MCP. Ask which deals went quiet, how reps spend their week, and what the pipeline numbers usually mean."
category: Perplexity Integrations
tags: ["connect Close to Perplexity", "Close CRM Perplexity integration", "MCP Close connector", "Close CRM data to AI", "outbound pipeline analysis", "CorpusIQ MCP"]
last_updated: "2026-11-30"
canonical: "https://www.corpusiq.io/docs/connect-close-to-perplexity"
robots: "index,follow"
---

# How to Connect Close to Perplexity with CorpusIQ MCP

Perplexity can tell you what a healthy stage-conversion rate looks like, how long a mid-market deal usually takes, and what the accepted play is when a deal goes quiet for three weeks.

It cannot tell you which of your opportunities went quiet, what each rep logged, or where your own pipeline actually sits. Those records are in Close, behind a login.

Connecting Close through CorpusIQ MCP puts the two halves in one thread. Perplexity answers from your live leads, opportunities and activities, and names the records it read.

### Why Connect Close to Perplexity?

- **Stalled deals against the norm.** "Nine opportunities have had no activity for 21 days. What is the usual cause at this stage, and what should the next touch be?"
- **Rep activity.** "What did each rep log last week against what they closed, and where would you look for a coaching gap?"
- **Forecast sanity.** "Our quarter is 62 percent covered. How do teams normally cover a quarter at this stage, and what would you do next?"
- **Sequence follow-through.** "Which leads are still in an active sequence and not replying, and when would you stop?"
- **Lead research.** "Find every contact at this company, then tell me what the account is likely to care about."
- **Read-only by key scope.** The retrieval tools documented on this page are read-only, and the key you generate determines what they can reach.

### How It Works

1. **Create a key in Close** under Settings, API Keys, and paste it into the CorpusIQ connector form.
2. **Add CorpusIQ to Perplexity** as a custom remote MCP server, using the endpoint from your CorpusIQ account settings.
3. **Perplexity asks** your pipeline and activity records alongside its public answer.
4. **The answer names the records it used**, so the figure can be checked against Close.

Direct MCP retrieval does not retain raw customer files or full connector response payloads; operational logs keep query text, per-user tool-call metadata and bounded outcome summaries for up to 30 days.

### Setup Steps

**In Close**

1. Open **Settings, API Keys**.
2. Generate a new key, or copy an existing one, preferably with organization-wide read access.

**In CorpusIQ**

3. Log in and open **Connectors**.
4. Find **Close**, click **Connect**, paste the key and save.

**In Perplexity**

5. Open **Settings** and find the **MCP servers** section.
6. Add a custom MCP server and paste the endpoint:

```
https://mcp2.corpusiq.io/mcp
```

7. Connect and approve the CorpusIQ authorization page once.
8. Start a new thread and ask about a period, a rep or a stage.

### What Perplexity Can Read

- Leads with status, contacts and addresses
- Full lead detail, including custom fields
- Opportunities with value, status and expected close date
- Activities: calls, emails, notes and meetings with timestamps
- Full-text search across leads, contacts and opportunities
- Organization users, so activity can be attributed to a rep

The connection issues read calls only. Your Close leads, opportunities and activity log are not modified.

### Example Perplexity Questions

**Pipeline health**

- "Show me opportunities closing this month above $10,000, then tell me what usually blocks a deal at this stage."
- "Nine deals have had no activity in 21 days. What is the standard recovery play, and who should own it?"

**Rep activity**

- "What did the team log last week, split by calls, emails and meetings, and what does a normal week look like for an outbound rep?"
- "Which rep has the most open opportunities and the fewest logged calls, and how would a sales manager read that?"

**Lead research**

- "Search Close for every contact at this company, then summarise what the business does and likely buying centre."
- "Which leads came in from the website form last quarter and never got a call, and what is the usual conversion loss from that?"

**Cross-source**

- "Which booked demos turned into opportunities, and is that rate normal?" (requires the Calendly connector)
- "For accounts with an open deal, what is the billing history, and does payment behaviour predict churn?" (requires an accounting connector)

### Security

- **Read-only retrieval tools.** The tools documented on this page are read-only. The key you generate in Close defines what they can reach.
- **Key-scoped access.** What the connection sees is what the key can see. A user-scoped key returns that user's view; an organization-wide key returns the whole team's.
- **Revocable at any time.** Revoke the key in Close, or disconnect the connector in CorpusIQ. Either ends the connection.
- **Scoped direct-MCP retention.** Raw customer files and full connector payloads are not retained. Operational logs keep query text, tool-call metadata and bounded outcome summaries for up to 30 days.
- **TLS in transit** between Close, CorpusIQ and Perplexity.

### Comparison: Close Smart Views vs Close in Perplexity

| Aspect | Close reports and smart views | CorpusIQ MCP with Perplexity |
|---|---|---|
| Input | Saved views and filters you maintain | A question about a period, a rep or a stage |
| Output | Lists and counts | An answer with the records behind it, plus the outside view |
| Benchmarks | Not available | Asked in the same thread |
| Activity gaps | Built one view at a time | Asked across every open opportunity |
| Cross-source | Manual comparison | Asked across connectors |
| Write access | Yes, by you | None through the retrieval tools |

The smart view shows the pipeline you asked for. Perplexity tells you whether that pipeline looks like the ones that close.

### FAQ: Common Questions

<details>
<summary><strong>Can Perplexity update a lead or move a deal?</strong></summary>

No. The connection reads leads, opportunities and activities only. Stage changes, edits, new leads and logged calls all stay in Close, done by a person.
</details>

<details>
<summary><strong>Why does Perplexity see fewer leads than I do in Close?</strong></summary>

Close scopes what an API key can read. A key generated for one user returns that user's records. Generate a key with organization-wide access if the questions need the whole team's pipeline.
</details>

<details>
<summary><strong>Does the key expire?</strong></summary>

Close keeps a key until it is revoked. If a key is rotated in Close, update it in CorpusIQ Connectors, or the connector reports an authentication failure.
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
<summary><strong>Does this work only in Perplexity?</strong></summary>

No. Close is exposed to ChatGPT, Claude and Perplexity through the same endpoint on the same subscription.
</details>

<details>
<summary><strong>Where is my CRM data stored?</strong></summary>

CorpusIQ does not retain raw customer files or full connector response payloads. Retrieval happens on demand. Operational logs may persist for up to 30 days. See the [security documentation](../security/) for detail.
</details>

### Related Pages

- [Close connector reference](connectors/close.md) - what the connection can see and the key-scoping rules
- [Connect Close to Claude](connect-close-to-claude.md) - the same pipeline questions in Claude Desktop
- [Connect Close to ChatGPT](connect-close-to-chatgpt.md) - pipeline questions inside a ChatGPT thread
- [Connect Calendly to Perplexity](connect-calendly-to-perplexity.md) - the bookings that start the outbound motion
- [Connect HubSpot to Perplexity](connect-hubspot-to-perplexity.md) - the same pipeline questions against HubSpot
- [Connect Salesforce to Perplexity](connect-salesforce-to-perplexity.md) - enterprise CRM read the same way
- [Browse all CorpusIQ connectors](connectors.md) - the full list

---

**Next steps:** [Connect Close to Perplexity now](https://www.corpusiq.io/connectors/perplexity)

*Part of the MCP knowledge base at [corpusiq.io](https://www.corpusiq.io) - connect 40+ business tools to AI.*
