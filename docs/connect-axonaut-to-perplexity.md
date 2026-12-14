---
title: "Connect Axonaut to Perplexity via MCP - Quotes and Invoices"
description: "Connect Axonaut to Perplexity through CorpusIQ MCP. Ask about unpaid invoices, open quotes and the CRM pipeline against Perplexity's answer."
category: Perplexity Integrations
tags: ["connect Axonaut to Perplexity", "Axonaut Perplexity integration", "MCP Axonaut connector", "Axonaut invoices in Perplexity", "Axonaut CRM pipeline", "CorpusIQ MCP"]
last_updated: "2026-12-14"
canonical: "https://www.corpusiq.io/docs/connect-axonaut-to-perplexity"
robots: "index,follow"
---

# How to Connect Axonaut to Perplexity with CorpusIQ MCP

Perplexity can tell you what a normal quote-to-cash cycle looks like and how businesses usually chase a late invoice. It cannot tell you which of your own invoices are still unpaid or which quotations have not come back.

Those records live in Axonaut. Connecting Axonaut through CorpusIQ MCP puts the two halves in one thread: Perplexity answers from your live quotations, invoices, payments and pipeline, and names the records it read.

### Why Connect Axonaut to Perplexity?

- **Late invoices against the norm.** "Nine invoices are past due. What is the usual collection sequence at this point, and which of these are the oldest?"
- **Quotes without a signature.** "Which quotations have been out more than two weeks, and what follow-up is normal by then?"
- **Pipeline by stage.** "Show me open opportunities by stage, with their values."
- **Supplier spend.** "What did we spend with each supplier last quarter?"
- **Renewals ahead.** "Which contracts renew in the next 60 days?"
- **Read-only by key scope.** The retrieval tools documented on this page are read-only, and the key you paste determines what they can reach.

### How It Works

1. **Create an API key in Axonaut** under Paramètres, then API, and paste it into the CorpusIQ Axonaut connector form.
2. **Add CorpusIQ to Perplexity** as a custom remote MCP server, using the endpoint from your CorpusIQ account settings.
3. **Perplexity asks** your invoicing, quoting and pipeline records alongside its public answer.
4. **The answer names the records it used**, so a figure can be checked against Axonaut itself.

Direct MCP retrieval does not retain raw customer files or full connector response payloads; operational logs keep query text, per-user tool-call metadata and bounded outcome summaries for up to 30 days.

### Setup Steps

**In Axonaut**

1. Open **Paramètres**, then **API**.
2. Copy your API key. The key belongs to an Axonaut user, and that user's permissions decide which records it can read.

**In CorpusIQ**

3. Log in and open **Connectors**.
4. Find **Axonaut**, click **Connect**, paste the key and save.

**In Perplexity**

5. Open **Settings** and find the **MCP servers** section.
6. Add a custom MCP server and paste the endpoint:

```
https://mcp2.corpusiq.io/mcp
```

7. Connect and approve the CorpusIQ authorization page once.
8. Start a new thread and ask about a customer, a period or a stage.

### What Perplexity Can Read

- Companies, contacts and suppliers
- Quotations and invoices, with line items and status
- Payments recorded against invoices
- CRM opportunities and events
- Expenses and accounting entries
- Products, contracts, employees and users
- Custom fields configured in your Axonaut account

The connection reads. It never creates or edits a quotation, an invoice or a payment, never changes a company or an opportunity, never records an expense and never posts an accounting entry.

### Example Perplexity Questions

**Receivables and collections**

- "Which invoices are still unpaid this month, and what is the usual reminder cadence for accounts this age?"
- "Show me the oldest unpaid invoices and tell me what action usually gets them paid."

**Quotes and pipeline**

- "What quotations are waiting on a customer signature?"
- "Show me open opportunities by stage and explain what a healthy mix looks like at this point in the quarter."

**Spend and contracts**

- "What did we spend with each supplier last quarter?"
- "Which contracts renew in the next 60 days?"

**Cross-source**

- "Compare invoiced revenue this month with what Stripe actually collected." (requires the Stripe connector)
- "Which unpaid invoices belong to customers whose email campaign went out last week?" (requires an email connector)

### Security

- **Read access only.** The API key reads the objects listed above. There is no path from Perplexity that creates or edits a quotation, invoice, payment or opportunity.
- **Key-scoped access.** The key inherits the permissions of the Axonaut user who created it.
- **Revocable at any time.** Regenerate or delete the key in Axonaut and the connection ends immediately.
- **Account-scoped.** Access follows the key. An Axonaut account you have not connected stays out of reach.
- **Scoped direct-MCP retention.** Raw customer files and full connector payloads are not retained. Operational logs keep query text and bounded outcome summaries for up to 30 days.
- **TLS in transit** between Axonaut, CorpusIQ, and Perplexity.

### Comparison: Axonaut Screens vs Axonaut in Perplexity

| Aspect | Axonaut screens | CorpusIQ MCP with Perplexity |
|---|---|---|
| Input | Pick a module and a filter | A question about a customer or a period |
| Output | Lists you then interpret | An answer with the records behind it |
| Quotes plus invoices plus pipeline | Switch between modules | Asked in one question |
| Cross-source | Export to a spreadsheet | Asked across connectors |
| Write access | Yes, by you | None, read access only |

The screens show what the account recorded. Perplexity answers what it means alongside the records.

### FAQ: Common Questions

<details>
<summary><strong>Can Perplexity create or change a record in Axonaut?</strong></summary>

No. The key carries read access and the connector has no write tool. Quotations, invoices, payments, opportunities, expenses and accounting entries are read-only.
</details>

<details>
<summary><strong>Why does the connection refuse my API key?</strong></summary>

Copy the key again from Paramètres, then API. A trailing space in the pasted key is the usual cause, and the key must belong to a user who can see the records you want.
</details>

<details>
<summary><strong>Why does a list stop at a round number?</strong></summary>

Axonaut returns a whole collection per resource. CorpusIQ pages it and returns the total record count and a `has_more` flag with each window, so the assistant can ask for the next page instead of showing a truncated list.
</details>

<details>
<summary><strong>How current is the data?</strong></summary>

Live. Records are read at the moment you ask. An accounting period that has not been closed can still move, which is a bookkeeping fact, not a connector fault.
</details>

<details>
<summary><strong>Where is my Axonaut data stored?</strong></summary>

CorpusIQ does not retain raw customer files or full connector response payloads. Operational logs may persist for up to 30 days. See the [security documentation](../security/) for detail.
</details>

### Related Pages

- [Axonaut connector reference](connectors/axonaut.md) - connection requirements, visible objects and troubleshooting
- [Connect Axonaut to ChatGPT](connect-axonaut-to-chatgpt.md) - the same records asked from a ChatGPT thread
- [Connect Axonaut to Claude](connect-axonaut-to-claude.md) - quotations and pipeline inside a Claude conversation
- [Connect QuickBooks to Perplexity](connect-quickbooks-to-perplexity.md) - accounting questions against your books
- [Connect Odoo to Perplexity](connect-odoo-to-perplexity.md) - ERP records across modules
- [Connect HubSpot to Perplexity](connect-hubspot-to-perplexity.md) - CRM pipeline and deal reporting
- [Connect Stripe to Perplexity](connect-stripe-to-perplexity.md) - what was actually collected

---

**Next steps:** [Start a free 30-day trial and connect Axonaut](https://www.corpusiq.io/pricing?utm_source=docs&utm_medium=referral&utm_campaign=docs-connect-axonaut-to-perplexity)

*Part of the MCP knowledge base at [corpusiq.io](https://www.corpusiq.io) - connect 40+ business tools to AI.*

---

*This Hermes repo is one of the largest structured collections of public AI, automation, business, and technology documentation. Content remains attributed to original authors and repositories. Indexed and organized by [www.CorpusIQ.io](https://www.corpusiq.io).*
