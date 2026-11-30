---
title: "Connect Close to ChatGPT via MCP - Pipeline in Chat"
description: "Connect Close to ChatGPT through CorpusIQ MCP. Ask which deals stalled, what reps logged, and which leads went quiet, from your live CRM."
category: ChatGPT Integrations
tags: ["connect Close to ChatGPT", "Close CRM ChatGPT integration", "MCP Close connector", "Close CRM data to ChatGPT", "outbound pipeline analysis", "CorpusIQ MCP"]
last_updated: "2026-11-30"
canonical: "https://www.corpusiq.io/docs/connect-close-to-chatgpt"
robots: "index,follow"
---

# How to Connect Close to ChatGPT with CorpusIQ MCP

Outbound sales data has a shape reports flatten: a lead, the calls and emails against it, the opportunity it became, and the moment it went quiet. The gap between the last activity and today is usually the answer, and it lives across three screens in Close.

Connecting Close through CorpusIQ MCP lets you ask that question in plain English inside ChatGPT and get an answer with the leads, opportunities and activities behind it.

## What Questions Can You Ask?

**Stalled pipeline**

- "Which opportunities have had no activity in 21 days?"
- "Show me deals closing this month above $10,000."
- "What is open pipeline by stage and by rep?"

**Rep activity**

- "What did each rep log last week, split by calls, emails and meetings?"
- "Which rep carries the most open opportunities and the fewest logged calls?"

**Lead research**

- "Find every lead or contact that mentions this company."
- "Which leads came in from the website form last quarter and never got a call?"

**Cross-source**

- "Which booked demos turned into opportunities?" (requires the Calendly connector)
- "For accounts with an open deal, what is the billing history?" (requires an accounting connector)

## FAQ: Common Questions

<details>
<summary><strong>Can ChatGPT create a lead or move a deal between stages?</strong></summary>

No. The connection reads leads, opportunities and activities only. New leads, stage changes and logged calls stay in Close, done by a person.
</details>

<details>
<summary><strong>Why does ChatGPT see fewer leads than I do in Close?</strong></summary>

Close scopes what an API key can read. A key generated for one user returns that user's records. Generate a key with organization-wide access when the questions need the whole team's pipeline.
</details>

<details>
<summary><strong>Does the API key expire?</strong></summary>

Close keeps a key until it is revoked. If a key is rotated in Close, update it in the CorpusIQ dashboard, or the connector reports an authentication failure.
</details>

<details>
<summary><strong>Can it search custom fields?</strong></summary>

Lead detail includes custom fields, so questions about them work once you name the field. Full-text search covers leads, contacts and opportunities.
</details>

<details>
<summary><strong>How current is the data?</strong></summary>

Live. Each question reads Close at the moment you ask, so a call logged this morning shows up in the afternoon.
</details>

<details>
<summary><strong>What is retained after a query?</strong></summary>

Direct MCP retrieval does not retain raw customer files or full connector response payloads. Operational query logs keep query text and bounded outcome summaries for up to 30 days.
</details>

## How It Works

1. You generate a read access key in Close under Settings, API Keys, and paste it into the CorpusIQ connector form.
2. CorpusIQ exposes leads, opportunities, activities and users as MCP tools.
3. You add the CorpusIQ MCP server to ChatGPT. See the [Quick Start guide](quick-start.md).
4. ChatGPT retrieves the matching records and answers from them.
5. The answer names the records it used, so the figure can be checked against Close.

## Setup Guide

1. **Sign up** at [corpusiq.io](https://www.corpusiq.io). The 30-day trial needs no credit card.
2. **Create the key.** In Close, open Settings, then API Keys, and generate a key, preferably with organization-wide read access.
3. **Connect Close.** Dashboard, then Connectors, then Close, then paste the key and save.
4. **Connect ChatGPT.** Add the CorpusIQ MCP server per the [Quick Start guide](quick-start.md).
5. **Verify.** Ask "which opportunities have had no activity in 21 days". Real deal names mean the connection is live.
6. **Explore.** Then ask what each rep logged last week against what they closed, which no single smart view combines.

## Related Pages

- [Close connector reference](connectors/close.md) - what the connection can see and the key-scoping rules
- [Connect Close to Claude](connect-close-to-claude.md) - the same pipeline questions in Claude Desktop
- [Connect Close to Perplexity](connect-close-to-perplexity.md) - pipeline gaps beside outside benchmarks
- [Connect Calendly to ChatGPT](connect-calendly-to-chatgpt.md) - the bookings that start the outbound motion
- [Connect HubSpot to ChatGPT](connect-hubspot-to-chatgpt.md) - the same pipeline questions against HubSpot
- [Connect Salesforce to ChatGPT](connect-salesforce-to-chatgpt.md) - enterprise CRM read the same way
- [Browse all CorpusIQ connectors](connectors.md) - the full list
- [How to Connect Business Data to ChatGPT](how-to-connect-business-data-to-chatgpt.md) - the general setup

---

**Next steps:** [Start a free 30-day trial and connect Close](https://www.corpusiq.io/connectors/chatgpt)

*Part of the MCP knowledge base at [corpusiq.io](https://www.corpusiq.io) - connect 40+ business tools to AI.*
