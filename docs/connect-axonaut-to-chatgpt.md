---
title: "Connect Axonaut to ChatGPT via MCP"
description: "Connect Axonaut to ChatGPT through CorpusIQ MCP. Ask about quotations, invoices, payments and the CRM pipeline in plain English, read-only."
category: ChatGPT Integrations
tags: ["connect Axonaut to ChatGPT", "Axonaut ChatGPT integration", "MCP Axonaut connector", "Axonaut invoices in ChatGPT", "Axonaut CRM pipeline", "CorpusIQ MCP"]
last_updated: "2026-12-13"
canonical: "https://www.corpusiq.io/docs/connect-axonaut-to-chatgpt"
robots: "index,follow"
---

# How to Connect Axonaut to ChatGPT with CorpusIQ MCP

Invoicing, quoting, expenses and the pipeline usually live in one place for a small business, and the questions about them get answered in another. Someone exports three lists, opens a spreadsheet and rebuilds what the business already recorded. **Connecting Axonaut to ChatGPT through CorpusIQ MCP** lets the assistant read those records directly, so the answer arrives with the invoice or the quote cited instead of a rebuilt total.

Direct MCP retrieval is read-only and does not retain raw customer files or full connector response payloads; operational query logs are retained for up to 30 days.

## What Questions Can You Ask?

- "Which invoices are still unpaid this month, and who owes what?"
- "What quotations are waiting on a customer signature?"
- "Show me open opportunities by stage."
- "What did we spend with each supplier last quarter?"
- "Which contracts renew in the next 60 days?"
- "How does invoiced revenue this month compare to last month?"

## FAQ: Common Questions

<details>
<summary><strong>Is this read-only?</strong></summary>

Yes. The connector reads companies, contacts, suppliers, quotations, invoices, payments, opportunities, expenses, accounting entries, products, contracts, employees, users and your custom fields. It never creates or edits a quotation, an invoice or a payment, never changes a company or an opportunity, never records an expense and never posts an accounting entry.
</details>

<details>
<summary><strong>How does the connection authenticate?</strong></summary>

With an Axonaut API key. Copy it in Axonaut under Paramètres then API, and paste it on the Axonaut connector in CorpusIQ. The key belongs to an Axonaut user, and that user's permissions decide which records the key can read, so pick a user who can already see the records you want to ask about.
</details>

<details>
<summary><strong>What does ChatGPT actually receive?</strong></summary>

The records that answer the question: companies and contacts, quotations and invoices with their line items and status, payments recorded against invoices, CRM opportunities and events, expenses and accounting entries, and the products and contracts behind them. Custom fields configured in your Axonaut account come through with the record.
</details>

<details>
<summary><strong>Why does a list stop at a round number?</strong></summary>

Axonaut returns a whole collection per resource. CorpusIQ pages that collection and hands the assistant one window at a time together with the total record count and a `has_more` flag, so it can tell you more records exist and ask for the next page rather than quietly showing a truncated list. If an answer reads like a partial list, ask for the next page.
</details>

<details>
<summary><strong>How current is the data?</strong></summary>

Live. Records are read when you ask, so an invoice recorded a minute ago is already visible. An accounting period that has not been closed can still move, which is a bookkeeping fact, not a connector fault.
</details>

<details>
<summary><strong>Where is my data stored?</strong></summary>

CorpusIQ does not retain raw customer files or full connector response payloads. Retrieval happens on demand. Operational query logs may persist for up to 30 days. See our [security documentation](../security/) for the detail.
</details>

## How It Works

1. You create an API key in Axonaut and paste it on the Axonaut connector in CorpusIQ.
2. You add the CorpusIQ MCP server to ChatGPT. See the [Quick Start guide](quick-start.md).
3. ChatGPT discovers the Axonaut tools and calls them when a question needs invoice, quote or pipeline data.
4. Answers name the record and the period they came from, so a figure can be checked against Axonaut itself.

## Setup Guide

1. **Sign up** at [corpusiq.io](https://www.corpusiq.io). The 30-day trial needs no credit card.
2. **Copy the API key.** In Axonaut, open Paramètres, then API, and copy the key.
3. **Connect Axonaut.** In the CorpusIQ dashboard, open Connectors, find Axonaut, click Connect, paste the key and save. The tile turns from gray to green once the connection is verified.
4. **Connect ChatGPT.** Add the CorpusIQ MCP server per the [Quick Start guide](quick-start.md).
5. **Verify.** Ask "which invoices are still unpaid this month" and check one of them against Axonaut.
6. **Explore.** Then ask the question that used to take three exports: what the quarter actually earned.

## Related Pages

- [Axonaut connector reference](connectors/axonaut.md) - what is visible and what to check when it is not
- [Connect Axonaut to Claude](connect-axonaut-to-claude.md) - quotations, invoices and pipeline inside a Claude conversation
- [Connect Axonaut to Perplexity](connect-axonaut-to-perplexity.md) - invoices and pipeline beside Perplexity's public answer
- [Connect QuickBooks to ChatGPT](connect-quickbooks-to-chatgpt.md) - accounting and invoicing questions for your books
- [Connect Odoo to ChatGPT](connect-odoo-to-chatgpt.md) - ERP records across modules in one query
- [Connect HubSpot to ChatGPT](connect-hubspot-to-chatgpt.md) - CRM pipeline and deal reporting
- [Connect Stripe to ChatGPT](connect-stripe-to-chatgpt.md) - payments beside the invoice record
- [Browse all CorpusIQ connectors](connectors.md) - the full list
- [How to Connect Business Data to ChatGPT](how-to-connect-business-data-to-chatgpt.md) - the general setup
- [Benefits of MCP for Business](benefits-of-mcp-for-business.md) - the operating argument

*Part of the MCP knowledge base at [corpusiq.io](https://www.corpusiq.io) - connect 40+ business tools to AI.*
