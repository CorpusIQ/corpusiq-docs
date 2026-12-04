---
title: "Crismo - BPMN Process Models Your Agent Can Edit"
description: "Fifty-five tools over a BPMN 2.0 process graph: read the model, patch it, and compare milestones, with every write and delete annotated."
category: "Business Operations"
stars: "n/a (hosted or stdio; Optimise plan EUR 99 per modeller a month)"
added: 2026-12-03
source: "Official MCP registry record for io.github.crismo-io/crismo-mcp 0.8.2 on 2026-12-03; https://mcp.crismo.io/mcp probed keylessly with its protected-resource document; the repository github.com/crismo-io/crismo-mcp cloned at depth 1 and its tool-annotation table read; https://www.crismo.io/mcp and https://www.crismo.io/pricing read the same evening; chatmcp/mcpso filing #8790"
relevance: "★★☆"
tags: [mcp, discovery, sweep, evening, business-operations, process, bpmn, workflow, oauth, destructive-tools]
last_updated: "2026-12-03"
---

# Crismo

**Most agent answers about "how work runs here" are guessed from prose. This server hands the agent the process graph itself: BPMN 2.0 diagrams with roles, conditions, sequences and handoffs, plus the value chains, dictionaries and milestones around them.** It is the first business-process-model surface in this catalog. The workflow and project servers already here track tasks; this one holds the model of the process the tasks belong to, and every answer can be traced back to a diagram a person drew.

```
Server type:   stdio via npm, and a hosted Streamable HTTP endpoint
Endpoints:     mcp.crismo.io/mcp (hosted) | npx -y @crismo-io/mcp (local)
Auth:          hosted answers 401 with a protected-resource pointer; local needs CRISMO_API_KEY
Registry:      io.github.crismo-io/crismo-mcp, version 0.8.2
Source:        github.com/crismo-io/crismo-mcp (packages/mcp), MIT
Tools:         55 counted from the repository's annotation table
Split:         23 read, 16 write, 16 destructive
Pricing:       14-day trial, no card; Optimise EUR 99 per modeller a month, billed annually
```

## The handshake, measured

The hosted endpoint answers **401** to a keyless `initialize`, and the header carries the pointer rather than a bare realm:

```
www-authenticate: Bearer error="invalid_token",
  resource_metadata="https://mcp.crismo.io/.well-known/oauth-protected-resource/mcp"
```

The protected-resource document at that address answers **200** with the resource named **Crismo**, its own authorization server, one scope, **`mcp`**, and `resource_documentation` pointing at `https://www.crismo.io/mcp`. The bare host is not the endpoint: `POST https://mcp.crismo.io/` returns **404 Cannot POST /**, so a client pointed at the root fails before OAuth even starts.

The local path is an npm package on stdio with one required secret, `CRISMO_API_KEY` (format `crismo_XXXX_...`, created under Settings, then API keys), and one optional switch, `CRISMO_TELEMETRY=0` to turn error reporting off.

## The tool set, counted from the source

The repository keeps a mandatory annotation table: every tool must be listed there or the server throws at startup, and a test checks the full set. Reading it gives the tool inventory without a credential, and the split that matters to an operator:

| Kind | Tools | What it means for an agent |
|---|---|---|
| Read | 23 | Nothing changes; safe to auto-approve |
| Write | 16 | Adds or changes data without losing any |
| Destructive | 16 | Deletes data, or **replaces** it |

The destructive count is the headline. Four of those sixteen are replacements rather than deletions: `crismo_patch_diagram` replaces **the whole diagram XML**, and `crismo_milestone_restore` replaces the current model with an older milestone. A cascading delete is flagged in the source as such: `crismo_delete_diagram` removes its links, values, shares and milestones with it, and `crismo_delete_dictionary` takes the entries with it.

The inventory groups cleanly:

| Group | Read | Write | Destructive |
|---|---|---|---|
| Diagrams | `crismo_list_diagrams`, `crismo_get_diagram`, `crismo_get_diagram_with_attributes` | `crismo_create_diagram` | `crismo_patch_diagram`, `crismo_delete_diagram` |
| Process links | `crismo_list_links` | `crismo_link_diagram` | `crismo_unlink_diagram` |
| Value chains | `crismo_vc_list`, `crismo_vc_get`, `crismo_vc_templates`, `crismo_vc_segments`, `crismo_vc_context` | `crismo_vc_create`, `crismo_vc_update`, `crismo_vc_duplicate`, `crismo_vc_add_segment`, `crismo_vc_link_diagram` | `crismo_vc_delete`, `crismo_vc_delete_segment`, `crismo_vc_unlink_diagram` |
| Dictionaries | `crismo_dict_list`, `crismo_dict_get`, `crismo_dict_entries`, `crismo_dict_search`, `crismo_dict_entry_usages` | `crismo_dict_create`, `crismo_dict_add_entry`, `crismo_dict_update_entry`, `crismo_dict_link_element` | `crismo_dict_delete`, `crismo_dict_delete_entry`, `crismo_dict_unlink_element` |
| Attributes | `crismo_attr_list`, `crismo_attr_get_element`, `crismo_attr_get_entry` | `crismo_attr_create`, `crismo_attr_set_element`, `crismo_attr_set_entry` | `crismo_attr_delete`, `crismo_attr_unset_element`, `crismo_attr_unset_entry` |
| Share links | `crismo_share_list`, `crismo_share_get` | `crismo_share_create` | `crismo_share_deactivate`, `crismo_share_delete` |
| Milestones | `crismo_milestone_list`, `crismo_milestone_get`, `crismo_milestone_compare` | `crismo_milestone_create` | `crismo_milestone_restore`, `crismo_milestone_delete` |

Two read tools sit outside the groups: `crismo_auth_status`, and `crismo_list_workspaces`, which is registered only for staff multi-workspace deployments, which is why the published count is **55** tools and the table carries 56 entries.

## The reads that make it worth connecting

- `crismo_get_diagram` returns the diagram as **BPMN XML or a compact DSL**, which is the difference between an agent reasoning over a graph and an agent narrating a picture.
- `crismo_get_diagram_with_attributes` folds the metadata onto the elements in one call, so "who approves a refund over 500" is answered from the model rather than from a search over documents.
- `crismo_dict_entry_usages` finds where a term is used across diagrams, which is the one query a glossary cannot answer.
- `crismo_milestone_compare` diffs two versions of a process, so a change review is a comparison rather than a re-read.

## What it costs

A **14-day free trial** with no card. The paid plan that applies to modellers is **Optimise at EUR 99 per modeller a month, EUR 1,188 billed annually**, with collaborators at **EUR 19 per 10 seats a month**; the vendor's own example for 5 modellers and 50 collaborators reads **EUR 590 a month, EUR 7,080 billed annually**. A free BPMN tool and free draw.io and Visio to BPMN converters need no account, which is enough to see the file format before paying for anything.

## Limits recorded

- **Nothing was driven.** The hosted endpoint needs OAuth and the local server needs an API key, so the tool inventory comes from the repository's own annotation table and the vendor's documentation, not from a `tools/list`.
- **Version drift.** The registry publishes **0.8.2** while `packages/mcp/package.json` on the default branch reads **0.7.1**; both are recorded rather than reconciled.
- **Two documents, one of which is not the endpoint.** Pointing a client at `https://mcp.crismo.io/` fails with a 404; the endpoint is `/mcp`.
- **Sixteen destructive tools on a business-continuity asset.** `patch` and `restore` replace the model rather than editing it, so a client that auto-approves writes should keep those behind a confirmation.

## Connect it

Hosted, in a client that supports remote OAuth:

```
claude mcp add --transport http crismo https://mcp.crismo.io/mcp
```

Local, with a key from Crismo:

```json
{
  "mcpServers": {
    "crismo": {
      "command": "npx",
      "args": ["-y", "@crismo-io/mcp"],
      "env": { "CRISMO_API_KEY": "crismo_XXXX_your_api_key" }
    }
  }
}
```

**See also:** [Runbook V1 Governance](/hermes/mcp/runbook-governance/), [Basis MCP](/hermes/mcp/servers/external/basis-mcp/)
