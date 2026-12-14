---
title: "Connect Axonaut to Claude via MCP - Quotes and Invoices"
description: "Connect Axonaut to Claude through CorpusIQ MCP. Ask about quotations, invoices, payments and the CRM pipeline in plain English, read-only."
category: Claude Integrations
tags: ["connect Axonaut to Claude", "Axonaut Claude integration", "MCP Axonaut connector", "Axonaut invoices in Claude", "Axonaut CRM pipeline", "CorpusIQ MCP"]
last_updated: "2026-12-14"
canonical: "https://www.corpusiq.io/docs/connect-axonaut-to-claude"
robots: "index,follow"
---

# How to Connect Axonaut to Claude with CorpusIQ MCP

Invoicing, quoting, expenses and the sales pipeline are recorded in Axonaut. The questions about them get asked somewhere else, usually after someone opens three screens and exports two lists to rebuild what the business already knows. Connecting Axonaut to Claude through CorpusIQ MCP puts those records in the conversation, so the answer arrives with the invoice or the quotation behind it.

### Why Connect Axonaut to Claude?

- **Receivables in one question.** Which invoices are still unpaid this month, and who owes what, without filtering an export first.
- **Quotations waiting on a signature.** See which quotes went out and which ones have not come back.
- **Pipeline by stage.** Open opportunities read as a list, with the amounts and the stage each one sits in.
- **Supplier spend.** What the business spent with each supplier last quarter, read from the expense and accounting records.
- **Renewals ahead.** Contracts renewing in the next 60 days, answered before the date passes.
- **Read path only.** The API key reads records. Claude cannot create or edit a quotation, an invoice or a payment.

### How It Works

1. **Create an API key in Axonaut** under Paramètres, then API.
2. **Connect Axonaut to CorpusIQ** by pasting the key into the Axonaut connector form.
3. **Connect CorpusIQ to Claude** as an MCP server, using the config block from your CorpusIQ account settings.
4. **Claude answers** from the retrieved companies, quotations, invoices and opportunities, naming the records it used.

CorpusIQ uses read-only access for direct MCP live retrieval. It does not retain raw customer files or full connector response payloads; operational logs retain query text, per-user tool-call metadata, and bounded outcome summaries for up to 30 days.

### Setup Steps

**In Axonaut**

1. Open **Paramètres**, then **API**.
2. Copy your API key. The key belongs to an Axonaut user, and that user's permissions decide which records it can read.

**In CorpusIQ**

3. Log in and open **Connectors**.
4. Find **Axonaut**, click **Connect**, paste the key and save.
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

- Companies, contacts and suppliers
- Quotations and invoices, with line items and status
- Payments recorded against invoices
- CRM opportunities and events
- Expenses and accounting entries
- Products, contracts, employees and users
- Custom fields configured in your Axonaut account

The connection issues read calls only. Your Axonaut quotations, invoices, payments and pipeline are not modified.

### Example Claude Questions

**Invoicing and receivables**

- "Which invoices are still unpaid this month, and who owes what?"
- "Show me invoices over 1,000 EUR that fell due in the last 30 days."
- "What did we invoice last month, compared with the month before?"

**Quotes and pipeline**

- "What quotations are waiting on a customer signature?"
- "Show me open opportunities by stage."
- "Which opportunities have had no new event in the last 14 days?"

**Spend and contracts**

- "What did we spend with each supplier last quarter?"
- "Which contracts renew in the next 60 days?"

**Cross-source**

- "For customers with an unpaid invoice, what is the billing history in Stripe?" (requires the Stripe connector)
- "Which open opportunities belong to companies that came through the website form?" (requires the CRM or forms connector)

### Security

- **Read access only.** The API key is used to read companies, quotations, invoices, payments, expenses and pipeline records. Claude cannot create, update, or delete a record.
- **Key-scoped access.** The key inherits the permissions of the Axonaut user who created it. A key from a user who can only see part of the account sees only that part.
- **Revocable at any time.** Revoke or regenerate the key in Axonaut, or disconnect the connector in CorpusIQ. Either ends the connection.
- **Scoped direct-MCP retention.** Direct MCP retrieval is read-only. Raw customer files and full connector payloads are not retained. Operational logs keep query text, per-user tool-call metadata, and bounded outcome summaries for up to 30 days.
- **TLS in transit** between Axonaut, CorpusIQ, and Claude.

### Comparison: Axonaut Screens vs Axonaut Through Claude

| Aspect | Axonaut screens | CorpusIQ MCP with Claude |
|---|---|---|
| Input | Pick a module and a filter | A question about a period or a customer |
| Output | Lists you then read | An answer with the records behind it |
| Invoice plus quote plus pipeline | Switch between modules | Asked in one question |
| Cross-source | Export to a spreadsheet | Asked across connectors |
| Write access | Yes, by you | None, read access only |

The screens show one module at a time. Claude answers the question that crosses modules.

### FAQ: Common Questions

<details>
<summary><strong>Can Claude create an invoice or change a quotation?</strong></summary>

No. The connection reads companies, contacts, quotations, invoices, payments, opportunities, expenses, accounting entries, products, contracts, employees, users and custom fields. Creating or editing a record stays in Axonaut, done by a person.
</details>

<details>
<summary><strong>Why does a section look empty?</strong></summary>

The API key belongs to an Axonaut user, and that user's permissions decide which records the key can read. Issue the key from a user who can already see the records you want to ask about.
</details>

<details>
<summary><strong>Why does a list stop at a round number?</strong></summary>

Axonaut returns a whole collection per resource. CorpusIQ pages that collection and hands the assistant one window at a time together with the total record count and a `has_more` flag, so it can tell you that more records exist and ask for the next page rather than quietly showing a truncated list.
</details>

<details>
<summary><strong>How current is the data?</strong></summary>

Live. Records are read when you ask, so an invoice recorded a minute ago is already visible. An accounting period that has not been closed can still move, which is a bookkeeping fact, not a connector fault.
</details>

<details>
<summary><strong>Where is my data stored?</strong></summary>

CorpusIQ does not retain raw customer files or full connector response payloads. Retrieval happens on demand. Operational logs may persist for up to 30 days. See our [security documentation](../security/) for detail.
</details>

### Related Pages

- [Axonaut connector reference](connectors/axonaut.md) - what is visible and what to check when it is not
- [Connect Axonaut to ChatGPT](connect-axonaut-to-chatgpt.md) - the same records asked from a ChatGPT thread
- [Connect Axonaut to Perplexity](connect-axonaut-to-perplexity.md) - quotations and pipeline beside Perplexity's public answer
- [Connect QuickBooks to Claude](connect-quickbooks-to-claude.md) - accounting and invoicing questions for your books
- [Connect Odoo to Claude](connect-odoo-to-claude.md) - ERP records across modules in one query
- [Connect HubSpot to Claude](connect-hubspot-to-claude.md) - CRM pipeline and deal reporting
- [Connect Stripe to Claude](connect-stripe-to-claude.md) - payments beside the invoice record

---

**Next steps:** [Start a free 30-day trial and connect Axonaut](https://www.corpusiq.io/pricing?utm_source=docs&utm_medium=referral&utm_campaign=docs-connect-axonaut-to-claude)

*Part of the MCP knowledge base at [corpusiq.io](https://www.corpusiq.io) - connect 40+ business tools to AI.*

---

*This Hermes repo is one of the largest structured collections of public AI, automation, business, and technology documentation. Content remains attributed to original authors and repositories. Indexed and organized by [www.CorpusIQ.io](https://www.corpusiq.io).*
