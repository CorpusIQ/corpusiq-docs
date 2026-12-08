---
title: "DataMask MCP - Postgres PII Masking Plan for Agents"
description: "A keyless MCP that reads a Postgres schema and returns a per-column masking plan plus runnable mask.sql and check.sql for a safe staging copy."
category: "Compliance"
stars: "n/a (hosted vendor endpoint, no key needed)"
added: 2026-12-08
source: "chatmcp/mcpso issue #9186 (December 8, 2026 night sweep); POST initialize, tools/list, plan_masking on a 17 column schema and list_masking_methods on https://getdatamask.site/mcp read 2026-12-08 at 10:05Z; registry record site.getdatamask/schema-masking; vendor page https://getdatamask.site/mcp-server/"
relevance: "★★★"
tags: [mcp, discovery, sweep, night, postgres, pii, masking, anonymisation, gdpr, staging, compliance, keyless, remote-mcp]
last_updated: "2026-12-08"
---

# DataMask

**The step between "copy production to staging" and "we just copied every customer record into a test box": a per column masking plan, the SQL that applies it, and the SQL that proves it worked.** Keyless, two tools, and it decides each column from the schema alone, so no row of customer data leaves the building to plan the mask.

```text
Server type:   Remote, Streamable HTTP (stateless, no session id issued)
Endpoint:      https://getdatamask.site/mcp
Auth:          none
Tools:         2 (plan_masking, list_masking_methods), read-only
Protocol:      2025-06-18, capabilities: tools
Registry:      site.getdatamask/schema-masking
Publisher:     DataMask (getdatamask.site)
```

## The handshake, measured

`initialize` with no credential answered **200** as `datamask` version **1.0.0** on protocol **2025-06-18**, no session id, `tools` as the only capability. `tools/list` answered **200** with exactly **two** tools. The server's own instructions are explicit about the input: send the schema only, the output of `pg_dump --schema-only` or the `CREATE TABLE` statements, never rows.

| Tool | Arguments | What it returns |
|---|---|---|
| `plan_masking` | `schema_sql` | a method per column with a reason, plus `mask.sql` and `check.sql` |
| `list_masking_methods` | none | the 16 methods with what each does and the column types it fits |

## One schema, seventeen columns, ten decisions

`plan_masking` was given a two table schema (`customers`, `payments`) with email, name, phone, date of birth, address, postal code, IP address, card last four, card holder and an external payment id. It returned "Masking plan: 10 of 17 columns get a masking method; 2 table(s), 17 column(s) planned" and a row per column with the reason:

| Column | Type | Method | Reason given |
|---|---|---|---|
| `customers.email` | text | `email` | customer email address |
| `customers.full_name` | text | `full_name` | customer full name |
| `customers.date_of_birth` | date | `year_only` | date of birth |
| `customers.address_line1` | text | `street` | street address line |
| `customers.city` | text | `keep` | city alone is not identifying |
| `customers.ip_address` | inet | `ip_network` | customer IP address |
| `payments.card_last4` | char(4) | `null` | partial card number, safer to mask |
| `payments.stripe_customer_id` | text | `identifier` | external payment account id identifying a person |
| `payments.amount_cents` | integer | `keep` | payment amount, not identifying |

The `card_last4` row is the interesting one. The reason text reads "The AI chose redact, but its values need 10 characters and the column holds 4", so the plan keeps the model's choice on the record, rejects it on a type argument and falls back to `null`. A masking tool that quietly disagrees with its own classifier is a tool you can audit; one that silently applies either option is not.

The other seven columns stayed as they are for stated reasons: primary keys and the foreign key that keeps joins working, `created_at`, the amount and the currency code.

## The two SQL files it hands back

`mask.sql` is not a sketch. It opens a transaction, creates a temp table holding one random salt for the run, and derives every fake value from `md5(salt || original)` so the same input maps to the same fake output within that run, which keeps joins intact, and to a different output on the next run, which stops the fakes being reversible from a stored copy. Emails become `u<16 hex>@example.invalid`, and the file starts with the run order it expects: create the copy, dump and restore into it, run `mask.sql` with `ON_ERROR_STOP=1`, then run `check.sql` where every count must be **0**.

`check.sql` is the part most masking plans omit: a set of counts you run after the mask, designed to come back at zero. A plan you cannot verify is a hope.

`list_masking_methods` returned **16** methods with the type each fits: `keep`, `null`, `email`, `full_name`, `first_name`, `last_name`, `phone`, `street`, `postal_code`, `identifier` (hashed, stays unique), `redact`, `year_only`, `ip_network` (first two bytes of an IPv4 address, the /16), `secret` (32 random hex characters, for hashes and tokens), `noise` (within 10 percent, for salaries and amounts) and `empty_json`.

## Why this matters for operators

A staging copy of production is the most common place customer data leaks from, because it is made by an engineer in a hurry and shared with a team and a CI runner.

- **The plan is derived from the schema, not from the data.** You can hand this tool a `pg_dump --schema-only` and get a defensible plan without moving a single row.
- **Column level reasons are reviewable.** "City alone is not identifying" and "payment amount, not identifying" are the kind of statements a reviewer can accept or overrule, and each one is written down.
- **The verification file is included.** Masking without a post condition check is how a copy ships with one forgotten column.

## Limits recorded

- PostgreSQL only, and it plans rather than executes: the SQL is yours to run on the copy, and nothing was executed here.
- Schema in, no rows in, so nothing knows the distribution of a column, a nullable percentage or a free text field that happens to hold names.
- The plan is a starting point for review, not a compliance decision: a DPIA, a retention policy and access control are outside this surface.
- Two tools, read only, no account and no key. Nothing was written anywhere.
- The free, keyless posture of a tool like this can change; the served version recorded above is **1.0.0**.

## FAQ

### Does DataMask need the production data to plan the mask?

No, and it asks for the opposite. The instructions string says to send the schema only, `pg_dump --schema-only` output or `CREATE TABLE` statements, and the plan was produced from a schema with no rows in it.

### What does it actually produce?

Three things per call: a per column table with the method and the reason, `mask.sql` with a per run salt so fake values are stable within a run and different across runs, and `check.sql` whose counts must all come back at zero.

### Is the generated SQL safe to run on production?

It is written to run on a copy and says so in its own header. Run it against the restored staging database inside the transaction it opens, with `ON_ERROR_STOP=1`, and treat a non zero `check.sql` count as a failed mask.

### Which columns does it leave alone?

Primary keys, foreign keys that must keep joining, timestamps, amounts and low cardinality geography, each with a stated reason. The seventeen column sample left seven untouched, one of them a city column with the reason "city alone is not identifying".
