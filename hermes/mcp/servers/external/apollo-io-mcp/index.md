---
title: "Apollo.io MCP - Integration Guide"
description: "MCP server for Apollo.io - 45+ tools for lead search, contact enrichment, sequence management, and CRM. 275M+ contacts, 30M+ companies."
category: "Sales & Outreach"
stars: "★★★"
source: mcpservers.org
github: https://github.com/Inferensys/apollo-io-mcp
date_added: 2026-07-28
canonical: "https://www.corpusiq.io/docs/hermes/mcp/servers/external/apollo-io-mcp/"
robots: "index,follow"
last_updated: "2026-12-30"
tags: ["mcp server", "model context protocol", "hermes mcp"]

---

# Apollo.io MCP

MCP server wrapping Apollo.io's API - 50 tools giving AI agents access to Apollo's B2B contact database (240M+ contacts and 30M+ accounts, the figures Apollo publishes). Combined with the LinkedIn MCP by GTM API, this forms an end-to-end AI-driven outbound pipeline.

## What It Does

- **Lead Search:** Query Apollo's people and organization database by title, company domain, location, seniority, headcount range, technologies used and funding stage
- **Contact Enrichment:** Get verified emails, direct dials and firmographic data for any person or company
- **Sequence Management:** Search email sequences and add contacts to a sequence from your AI agent
- **CRM Records:** Create, update and search contacts, accounts, opportunities, tasks, notes and labels
- **Job Postings:** Read the current job postings of an organization (a hiring signal)

## Why It Matters for Operators

Apollo.io is the dominant B2B data platform. Before this MCP:
1. Human logs into Apollo, runs searches, exports CSVs
2. Human uploads CSVs to CRM or outreach tool
3. Human writes sequences and triggers them manually

Now: AI agent searches Apollo → qualifies leads → enriches with direct contact data → creates the CRM records → adds contacts to a sequence - in one conversation.

Paired with LinkedIn MCP, the workflow becomes:
1. AI agent searches LinkedIn for target personas
2. AI agent enriches those profiles with Apollo (email, phone, company data)
3. AI agent sends LinkedIn connection request
4. AI agent adds the contact to an email sequence in Apollo
5. AI agent logs everything to the CRM

## Setup

### Prerequisites
- Apollo.io account ([apollo.io](https://www.apollo.io))
- Apollo.io API key (Settings → Integrations → API Keys)
- Node.js 18+

### Install
The repo is not published on npm, so build it from source:
```bash
git clone https://github.com/Inferensys/apollo-io-mcp
cd apollo-io-mcp
npm install
npm run build
```

### Claude Desktop
```json
{
  "mcpServers": {
    "apollo-io": {
      "command": "node",
      "args": ["/path/to/apollo-io-mcp/dist/index.js"],
      "env": {
        "APOLLO_API_KEY": "your-apollo-api-key"
      }
    }
  }
}
```

### Cursor / VS Code
```json
{
  "mcpServers": {
    "apollo-io": {
      "command": "node",
      "args": ["/path/to/apollo-io-mcp/dist/index.js"],
      "env": {
        "APOLLO_API_KEY": "${APOLLO_API_KEY}"
      }
    }
  }
}
```

### Hermes Agent
```yaml
# ~/.hermes/config.yaml
mcp_servers:
  apollo-io:
    command: node
    args: ["/path/to/apollo-io-mcp/dist/index.js"]
    env:
      APOLLO_API_KEY: "${APOLLO_API_KEY}"
```

## Tools (50 total)

### People search & enrichment
| Tool | Description |
|------|-------------|
| `search_people` | Search Apollo's contact database by title, company domain, location, seniority, headcount, technologies and funding; FREE |
| `enrich_person` | Verified email, phone and full profile for one person; 1 credit per match |
| `bulk_enrich_people` | Enrich multiple people in one request; 1 credit per person matched |

### Company / organization data
| Tool | Description |
|------|-------------|
| `search_organizations` | Search companies by name, industry, employee count, revenue; 1 credit per page |
| `enrich_organization` | Company details by domain: size, industry, funding, tech stack; 1 credit |
| `get_organization` | Organization details by Apollo ID; FREE |
| `get_organization_job_postings` | Current job postings for an organization; 1 credit |

### CRM - contacts
| Tool | Description |
|------|-------------|
| `create_contact` | Create a contact with automatic deduplication |
| `update_contact` | Update an existing contact |
| `get_contact` | Retrieve a contact by ID |
| `search_contacts` | Search your saved contacts (not the global database - use `search_people` for prospecting) |
| `delete_contact` | Permanently delete a contact |
| `bulk_create_contacts` | Create up to 100 contacts at once |
| `bulk_update_contacts` | Update up to 100 contacts at once |

### CRM - accounts
| Tool | Description |
|------|-------------|
| `create_account` | Create a company record in your CRM |
| `update_account` | Update an existing account |
| `search_accounts` | Search your saved accounts |

### CRM - opportunities / deals
| Tool | Description |
|------|-------------|
| `search_opportunities` | Search deals by keyword, stage or owner |
| `get_opportunity` | Get a single deal by ID |
| `create_opportunity` | Create a deal with name, amount, stage and contacts |
| `update_opportunity` | Update deal details, stage or amount |

### CRM - tasks
| Tool | Description |
|------|-------------|
| `search_tasks` | Search manual, call and sequence-triggered tasks |
| `get_task` | Get a single task by ID |
| `create_task` | Create a task and assign it with a `user_id` |
| `update_task` | Update a task or mark it completed |

### CRM - notes
| Tool | Description |
|------|-------------|
| `search_notes` | Search notes in your workspace |
| `create_note` | Create a note, optionally attached to a contact |
| `delete_note` | Delete a note |

### Sequences & outreach
| Tool | Description |
|------|-------------|
| `search_sequences` | Search email sequences with status, stats and IDs |
| `add_contacts_to_sequence` | Add contacts to an email sequence |
| `update_sequence_status` | Remove or stop contacts in a sequence |
| `search_outreach_emails` | Search sent outreach emails with open/click tracking |
| `get_email_activities` | Opens, clicks and replies for one outreach email |
| `list_email_accounts` | List connected sending email accounts |

### Labels & pipeline stages
| Tool | Description |
|------|-------------|
| `list_labels` | List labels (tags/lists) in your workspace |
| `create_label` | Create a label for contacts or accounts |
| `update_label` | Rename an existing label |
| `delete_label` | Delete a label |
| `list_contact_stages` | Contact pipeline stages (Cold, Approaching, Replied) |
| `list_account_stages` | Account pipeline stages |
| `list_opportunity_stages` | Deal pipeline stages (Lead, Qualified, Won) |

### Team, activity & custom fields
| Tool | Description |
|------|-------------|
| `search_users` | Search team members by name or email |
| `search_activities` | Search activity logs: email sends, opens, clicks, replies, calls |
| `search_phone_calls` | Search phone call records and outcomes |
| `list_fields` | List available fields for contacts and accounts |
| `create_custom_field` | Create a custom field for contacts or accounts |
| `list_custom_fields_deprecated` | List custom fields via the legacy endpoint (prefer `list_fields`) |

### News, usage & health
| Tool | Description |
|------|-------------|
| `search_news_articles` | Search recent news about companies; costs credits |
| `get_api_usage_stats` | Credit usage, remaining credits and rate limit info |
| `health_check` | Verify the API key and check Apollo API health |

## Pricing

Apollo.io plans (required):
- **Free:** $0 - 900 credits per seat per year, granted monthly
- **Basic:** $49/user/month billed annually - 30,000 credits per seat per year
- **Professional:** $79/user/month billed annually - 48,000 credits per seat per year
- **Organization:** custom pricing

Credit costs from Apollo's pricing page: an email costs 1 credit, a phone number 8 credits, enrichment 1-8 credits, AI research 1 credit per run, and the US dialer 1 credit per 30 seconds.

The MCP server itself is free and open source (MIT).

## Use Cases

### Automated Lead Qualification
```
Agent: "Find companies using Snowflake that raised Series B in the last 12 months and have 50-200 employees"
→ search_organizations(filters) → enrich_organization for each → qualify by tech stack + funding
```

### Contact Discovery Pipeline
```
Agent: "Find the Head of Data at every company in our target account list and get their email and phone"
→ search_people(q_organization_domains, person_titles) → enrich_person or bulk_enrich_people → create_contact
```

### Job Change Monitoring
```
Agent: "Check our target accounts for job postings this month and flag anyone hiring a data team"
→ get_organization_job_postings(organization_id) → filter by target accounts → alert for outreach
```

### Sequence Automation
```
Agent: "Add these 50 qualified leads to our 'Enterprise Outbound' sequence and start tomorrow at 8 AM"
→ search_sequences → add_contacts_to_sequence(sequence_id, contact_ids)
```

## Limitations

- **Apollo.io plan required:** The MCP server needs an Apollo API key, which requires at minimum a Free plan.
- **Credits:** Enrichment and some searches consume Apollo credits (email 1, phone 8, organization search 1 per page). Bulk operations can exhaust credits quickly.
- **Job change data:** Apollo lists Job Change Enrichment under its data-enrichment features; check your plan for availability.
- **Not a LinkedIn replacement:** Apollo provides contact data, not LinkedIn engagement. Pair with LinkedIn MCP for full coverage.

## See Also

- [LinkedIn MCP (GTM API)](/hermes/mcp/servers/external/linkedin-mcp-gtm) - LinkedIn automation (complementary)
- [Atlassian MCP](/hermes/mcp/servers/external/atlassian-mcp) - Jira/Confluence for product teams
- [Stripe MCP](/hermes/mcp/servers/external/stripe-mcp) - Billing and payments
