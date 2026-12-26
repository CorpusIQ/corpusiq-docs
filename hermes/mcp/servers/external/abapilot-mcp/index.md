---
title: abapilot - SAP ECC / S4HANA MCP Server
subtitle: In-system ABAP for SAP ECC and on-premise S/4HANA
source: abapilot-mcp
github: https://github.com/NicoHern/abapilot-mcp
created: 2026-07-22
category: Enterprise / SAP
stars: 8
tags: [sap, abap, ecc, s4hana, enterprise, erp]
canonical: "https://www.corpusiq.io/docs/hermes/mcp/servers/external/abapilot-mcp/"
robots: "index,follow"
last_updated: "2026-11-01"
description: "In-system ABAP MCP server for SAP ECC and on-premise S/4HANA. No BTP, no ADT, no RISE required. Runs directly inside the SAP system, giving AI agents nativ."

---

# abapilot - SAP ECC / S4HANA MCP Server

**In-system ABAP** MCP server for SAP ECC 6.0, S/4HANA on-premise and S/4HANA Cloud Private Edition (RISE). No BTP, no ADT, no Cloud Connector.

ABAPilot is two parts: a commercial ABAP backend (ABAP objects in the `/ABAPILOT/` namespace, imported as a standard transport) and the MIT-licensed MCP connector in this repository, run with `npx -y abapilot`. Every call runs inside SAP as the named SAP user, under that user's own SAP authorizations, and is written to an audit table in the system. Public Edition is not supported. Vendor: Crimson Consulting SL (Valencia, Spain), an SAP PartnerEdge partner listed on the SAP Store.

## What It Does

SAP ECC runs 70%+ of global enterprise transactions. abapilot puts MCP directly inside SAP:

- **In-system execution** - the backend runs as ABAP code inside SAP, not an external wrapper
- **No middleware** - no BTP, no Integration Suite, no ADT (ABAP Development Tools), no Cloud Connector; one transport import
- **ECC + S/4HANA** - ECC 6.0 (SAP_BASIS 700 and up), S/4HANA on-premise and S/4HANA Cloud Private Edition (RISE)
- **Native ABAP access** - SAP tables, Data Dictionary metadata, source code, dumps, jobs, change documents and function modules, under the user's own authorizations
- **Governed** - standard SAP authorization checks plus a dedicated authorization object (`ZABPLT_EP`) for capability groups; write endpoints ship switched off and every call, denied ones included, is logged in `/ABAPILOT/AUDIT`

## Business Operator Use Cases

| Use Case | Value |
|----------|-------|
| **SAP Query Agent** | "Show me all open purchase orders for vendor 10042" - direct table query |
| **Master Data Management** | "Update material master descriptions for these 50 SKUs" |
| **Financial Close** | "Run FBL3N for GL account 400000, export to CSV" |
| **SAP Monitoring** | "Check SM37 for any failed batch jobs this morning" |

## Installation

Two parts: the commercial ABAP backend is imported into your SAP system as a transport and stays in your own namespace; the MIT-licensed MCP connector runs on the client side with `npx -y abapilot`.

1. Import the ABAPilot transport into your SAP system. The objects land in the `/ABAPILOT/` namespace; no SAP Note, modification or repair key is needed
2. Activate the HTTP service (`/sap/bc/abapilot`) in SICF
3. Make sure the connector can reach the SAP HTTPS endpoint. On RISE that means your existing private connection (VNet peering or VPN)
4. Assign the delivered template roles, or build roles from the `ZABPLT_EP` capability groups

```json
{
  "mcpServers": {
    "abapilot": {
      "command": "npx",
      "args": ["-y", "abapilot"],
      "env": {
        "ABAPILOT_URL": "https://<sap-host>:<port>/sap/bc/abapilot",
        "ABAPILOT_USER": "<your-sap-user>",
        "ABAPILOT_PASSWORD": "<your-sap-password>",
        "ABAPILOT_CLIENT": "100"
      }
    }
  }
}
```

`ABAPILOT_TOKEN` replaces the user and password for centrally hosted deployments; `ABAPILOT_TOOLS` hides tools this client does not need; `ABAPILOT_TLS_INSECURE=1` skips TLS verification on development systems only. A trial is requested from the vendor, installation on a development system takes about two hours, and the price is €800 per SAP system per month plus €5,000 one-time setup, with a free 30-day trial on a development system.

## Tools Provided

The connector publishes 49 tools; which ones work in a given system is decided by the endpoints active in `/ABAPILOT/CONFIG` and by the user's roles. Grouped by area:

- **Business data** - `sap_read_table_data`, `sap_read_table_paginated`, `sap_multi_table_query`, `sap_count_rows`, `sap_analyze_query`, `sap_search_tables` and related table readers
- **Data Dictionary and metadata** - `sap_read_table_structure`, `sap_read_object_details`, `sap_read_domain_values`, `sap_read_foreign_keys`, `sap_infer_joins`, `sap_get_field_metadata`
- **ABAP code** - `sap_read_code`, `sap_read_includes`, `sap_read_where_used`, `sap_syntax_check`, `sap_write_code`, `sap_write_code_safe`, `sap_patch_code`
- **Operations and troubleshooting** - `sap_read_dumps`, `sap_read_syslog`, `sap_read_jobs`, `sap_run_program`, `sap_run_transaction`, `sap_lookup_t100`, `sap_diagnose_message`
- **Audit and compliance** - `sap_read_change_docs`, `sap_scan_security_notes`, `sap_check_notes_relevancy`
- **Translation and knowledge** - `sap_read_translations`, `sap_translate`, `sap_search_knowledge`

Write tools (`sap_write_code`, `sap_write_code_safe`, `sap_patch_code`, `sap_write_translations`, `sap_save_variant`) are delivered switched off and need S_DEVELOP change authorization.

## Limitations

- **Commercial backend** - the connector is MIT but the ABAP backend is licensed: €800 per SAP system per month plus €5,000 one-time setup, with a free 30-day trial on a development system. The repository had 8 stars when checked on 2026-12-25; created July 22, 2026.
- **SAP Basis transport required** - installing ABAP objects in SAP requires Basis team coordination. Not self-service.
- **Not SAP-certified** - the vendor states ABAPilot is not an SAP-certified integration and does not replace SAP security: it works inside it, as customer-namespace ABAP, acting as the named user.
- **Write surface is real** - write endpoints ship switched off; code changes need S_DEVELOP change authorization. Run the read-only profile on a development system first.
- **S/4HANA Cloud Public Edition is not supported** - its extensibility model does not allow custom ABAP backends of this kind.

## Operator Verdict

★★★ **The most complete in-system SAP route in the catalog.** Most SAP integration requires middleware (SAP PI/PO, BTP); ABAPilot puts the endpoint inside your own SAP system as customer-namespace ABAP, so no middleware or Cloud Connector is needed. The costs are a Basis transport import and a commercial licence (€800 per system per month plus €5,000 setup). The vendor documents reads and syntax checks on four installations (two ECC, two S/4HANA) as of September 2026 and a recorded end-to-end code-change workflow on a sandbox; start with the read-only trial profile on DEV and expand per role.
