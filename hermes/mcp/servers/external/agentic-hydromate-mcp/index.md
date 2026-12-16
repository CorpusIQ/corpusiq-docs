---
title: "AgenticHydroMate MCP - Hydrology Basins and Streamflow"
description: "Ninety-two OAuth-gated tools over nine hydrological datasets, with basin attributes, timeseries, model comparisons and Australian water data."
category: "Science / Research"
stars: "listing via chatmcp/mcpso issue #10001 (December 16, 2026)"
added: 2026-12-16
source: "chatmcp/mcpso issue #10001 (AgenticHydroMate, December 16, 2026 midday sweep); https://hydro.ai4wa.com/api/mcp probed on 2026-12-16 returning HTTP 401 with its OAuth discovery documents; https://hydro.ai4wa.com/developers, https://docs.hydrocast.dev/ and https://hydro.ai4wa.com/llms.txt read the same day"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, midday, hydrology, water, research, oauth]
last_updated: "2026-12-16"
---

# AgenticHydroMate MCP

**A hydrology question is a basin question: what the catchment's attributes are, what the gauges recorded, and which model run predicts the flow at that point. AgenticHydroMate puts nine hydrological datasets behind one MCP server - basin attributes, timeseries, flow-duration curves, model-run metric comparisons and a streamflow estimate at any river point in China, the US and Australia - and gates every tool behind a sign-in that carries the user's own account.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://hydro.ai4wa.com/api/mcp
Auth:          OAuth 2.1 with dynamic client registration, or a bearer API token;
               initialize answers HTTP 401 without a token
Tools:         92 listed by the vendor (not enumerable without a token)
Protocol:      not negotiated in this pass (401 at initialize)
Server:        hydro.ai4wa.com (AI4WA), product AgenticHydroMate
Docs:          https://docs.hydrocast.dev/ and https://hydro.ai4wa.com/developers
Category:      Science / Research
```

## The handshake, measured

A keyless `initialize` POST to `https://hydro.ai4wa.com/api/mcp` answered **HTTP 401** with the body `{"error": "unauthorized", "error_description": "Missing or invalid authentication"}` and the header `WWW-Authenticate: Bearer realm="AgenticHydroMate MCP"`. No tool was called and no token was issued.

The discovery layer is complete and sits at the bare route:

- `https://hydro.ai4wa.com/.well-known/oauth-protected-resource` answered **200**: `resource` is `https://hydro.ai4wa.com/api/mcp`, `authorization_servers` is `["https://hydro.ai4wa.com"]`, `scopes_supported` is `openid`, `profile`, `email`, and `bearer_methods_supported` is `header`.
- `https://hydro.ai4wa.com/.well-known/oauth-protected-resource/api/mcp` answered **404**; the document is on the bare path only.
- `https://hydro.ai4wa.com/.well-known/oauth-authorization-server` answered **200**: issuer `https://hydro.ai4wa.com`, `authorization_endpoint` `/api/mcp/oauth/authorize`, `token_endpoint` `/api/mcp/oauth/token`, `registration_endpoint` `/api/mcp/oauth/register`, `grant_types_supported: ["authorization_code"]`, `response_types_supported: ["code"]`, `token_endpoint_auth_methods_supported: ["client_secret_post"]`, scopes `openid`, `profile`, `email`.

So a client can register itself through the `registration_endpoint`, or a user can paste an API token as a bearer header; the developer page says the first OAuth sign-in opens a page of the site in the browser where the user signs in with email.

## What the vendor says it serves

The developer page and `llms.txt`, read on 2026-12-16, state:

- **92 MCP tools** and **172 REST endpoints**, in ten categories: data and places, surface water, groundwater, water balance, ecohydrology, remote sensing, climate, water quality, models, projects and agents.
- **Nine datasets**: CAMELS-US, LamaH-CE and seven Caravan subsets (CAMELS-GB, HYSETS, CAMELS-BR, CAMELS, CAMELS-AUS, CAMELS-CL, LamaH).
- `search_basins`, `get_basin_attributes`, `get_basin_timeseries`, `get_flow_duration_curve` and `get_run_metric` are the named basin tools; the listing body adds per-basin model-run metric comparison, a streamflow estimate at any river point in China, the US and Australia, live Australian state gauges, reservoir inflow outlooks, bores, water-quality sites, flux towers, recharge and evapotranspiration, and says **85 of the 92 tools are read-only**.
- An **OGC API - Features** endpoint at `/api/ogc` (WGS 84) exposes the same layers to QGIS, ArcGIS Pro and GDAL, and a QGIS plugin is offered.
- Browsing needs no account; submitting runs, configs and reports needs one.

## What was not verified

- `tools/list` and every `tools/call` require a token, so the **92 tools** and the **85 read-only** count are the vendor's own published figures, not an enumeration over the wire.
- No tool output, basin count or dataset count was reproduced.
- The 401 carries `realm` only and no `resource_metadata` parameter; a client that needs the pointer in the header must read the well-known route instead, where the document is served.
- The server is at `/api/mcp`; the repository named in the listing is `AI4WA/agentichydromate-mcp`, and `https://docs.hydrocast.dev/` is the vendor's documentation site.

## Where this earns its place

No hydrology or streamflow entry existed in the tree (a search for USGS, streamflow, reservoir and watershed returns only [Wattlas](/hermes/mcp/servers/external/wattlas-mcp/) on US data-centre power and water, [LiveDataLink](/hermes/mcp/servers/external/livedatalink-mcp/) among its 284 public-data tools, and layer catalogues). AgenticHydroMate is the catalog's first hydrology entry: the first guide that puts basin attributes, gauged timeseries, model-run metrics and Australian water data behind one MCP endpoint. It sits on the Science and Research shelf at **★★★☆☆** while the tools are behind an account; the discovery documents are complete enough to register a client without support.

## Frequently asked

### Does AgenticHydroMate need an account or a key?

Yes. `initialize` answers **401** without a token. OAuth 2.1 with dynamic client registration or a bearer API token both work; browsing the datasets on the site needs no account.

### What datasets does it cover?

Nine: CAMELS-US, LamaH-CE and seven Caravan subsets (CAMELS-GB, HYSETS, CAMELS-BR, CAMELS, CAMELS-AUS, CAMELS-CL, LamaH), plus Australian state gauges and water-quality data on the live side.

### Is it read-only?

The listing states **85 of 92 tools** only read, and browsing needs no account; submitting runs, configs and reports needs a signed-in account. The tool list was not enumerated over the wire.

### How do I connect it?

```json
{
  "mcpServers": {
    "agentichydromate": {
      "type": "http",
      "url": "https://hydro.ai4wa.com/api/mcp"
    }
  }
}
```

The client discovers the authorization server from `https://hydro.ai4wa.com/.well-known/oauth-authorization-server` and registers itself; a bearer API token works for clients without OAuth.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
- [Wattlas MCP - US Data Center Pipeline, Power and Water](/hermes/mcp/servers/external/wattlas-mcp/)
- [LiveDataLink MCP - Live Public Data for AI Agents](/hermes/mcp/servers/external/livedatalink-mcp/)
- [MCP Server Discovery - December 16, 2026 (Midday)](/hermes/mcp/sweeps/sweep-december16-2026-midday)
