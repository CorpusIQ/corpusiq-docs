---
title: "Verify an agent-proposed cart with Hermes and ProveCart"
description: "Configure a separate transaction verification MCP server in an existing Hermes profile and exercise a synthetic cart before an authorized checkout."
last_updated: "2026-12-20"
---

# Example: verify an agent-proposed cart before checkout

This example adds a transaction-conformity check to an existing Hermes Agent profile. An operator can use CorpusIQ connectors for authorized read-only business data while a separate ProveCart MCP endpoint checks a proposed cart against the buyer's confirmed instructions. The verifier returns a signed MATCH, REVIEW or BLOCK. The operator's existing checkout, approval and payment flow remains in control.

## Prerequisites

- An existing Hermes Agent installation with remote HTTP MCP support.
- Explicit operator authorization to use ProveCart and, for real transaction verification, the buyer's confirmed instruction and permission to submit the necessary proposal fields.
- An authorized ProveCart trial or integrator key. A free trial includes 25 lifetime rules-only verification checks. It requires no payment method and has no automatic overage charges. The separate exam credential does not grant verification access.

Read the [CorpusIQ connector reference](../hermes/mcp/servers/external/provecart-mcp/index.md) and [ProveCart's live verification quickstart](https://github.com/provecart/provecart/blob/main/docs/live-verification.md). Check the current [read-only onboarding terms](https://api.provecart.com/agents/onboard) before enrolling. If the operator has already authorized enrollment and accepted terms, request a trial key according to the quickstart. Optionally use `src=corpusiq` on that enrollment request for aggregate referral attribution. Reuse the existing key if one is already present.

## Add the verification tool to Hermes

Store the key as `PROVECART_API_KEY` in the active profile's private secret source (for a default profile, the private `~/.hermes/.env` file). Avoid pasting the key into an agent conversation or shared repository.

Merge the following entry with the existing `mcp_servers` mapping in Hermes `config.yaml`. Keep any existing CorpusIQ configuration separate. The dedicated endpoint exposes the three transaction tools.

```yaml
mcp_servers:
  provecart:
    url: "https://api.provecart.com/mcp/provecart"
    headers:
      X-API-Key: "${PROVECART_API_KEY}"
    tools:
      include:
        - provecart_check_order
        - provecart_check_booking
        - provecart_check_reservation
      resources: false
      prompts: false
```

Use the active Hermes profile and run `hermes mcp test provecart` to check discovery. The expected transaction tool names are:

- `provecart_check_order`
- `provecart_check_booking`
- `provecart_check_reservation`

See the [Hermes MCP configuration reference](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/reference/mcp-config-reference.md) for environment substitution and tool filtering.

## Exercise two synthetic cases without an LLM

The standalone Python example below uses MCP 2.3.0, the version pinned by the Hermes Agent source on December 20, 2026. It uses an existing authorized trial key and consumes two verification checks. It does not enroll an agent, initiate a purchase, call CorpusIQ, or call a model provider. Use an isolated Python 3.12 virtual environment with `mcp==2.3.0` installed, and supply the existing key through the process environment. You can also do this in an existing compatible environment.

Save as `verify_cart_example.py`.

```python
"""Synthetic ProveCart MCP check; requires an existing authorized trial key."""
import asyncio
from datetime import datetime, timedelta, timezone
import json
import os

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client
import httpx2

URL = "https://api.provecart.com/mcp/provecart"
EXPECTED_TOOLS = {
    "provecart_check_order",
    "provecart_check_booking",
    "provecart_check_reservation",
}

async def main():
    # Only an authorized operator supplies the existing key. No enrollment or
    # payment is performed by this example.
    key = os.environ["PROVECART_API_KEY"]
    mandate = {
        "user_id": "synthetic-hermes-demo",
        "item_description": "Wireless headphones",
        "item_keywords": ["wireless", "headphones"],
        "category": "electronics",
        "max_total_price": 50.00,
        "max_quantity": 1,
        "currency": "USD",
        "merchant_allowlist": ["shop.example.com"],
        "expires_at": (datetime.now(timezone.utc) + timedelta(hours=1)).isoformat(),
    }
    async with httpx2.AsyncClient(
        headers={"X-API-Key": key}, timeout=20.0, trust_env=False
    ) as http:
        async with streamable_http_client(URL, http_client=http, terminate_on_close=False) as transport:
            async with ClientSession(*transport) as session:
                await session.initialize()
                tools = await session.list_tools()
                names = {tool.name for tool in tools.tools}
                if names != EXPECTED_TOOLS:
                    raise RuntimeError("Unexpected tool list; inspect the trusted endpoint")
                for total, expected in [(55.00, "BLOCK"), (45.00, "MATCH")]:
                    cart = {
                        "merchant": {"name": "Example Shop", "domain": "shop.example.com"},
                        "items": [{"name": "Wireless headphones", "quantity": 1, "unit_price": total}],
                        "total_price": total,
                        "currency": "USD",
                        "tax": 0.00,
                        "shipping": 0.00,
                        "fees": 0.00,
                    }
                    result = await session.call_tool(
                        "provecart_check_order",
                        {"mandate": mandate, "cart": cart},
                    )
                    if result.is_error:
                        raise RuntimeError("Verifier returned an error; pause")
                    payload = result.structured_content or json.loads(result.content[0].text)
                    if (payload["verdict"] != expected or
                        not payload.get("record_id") or not payload.get("verdict_token")):
                        raise RuntimeError("Unexpected synthetic check result; pause")
                    print(f"${total:.2f}: {payload['verdict']}")
    # No payment is initiated. A real checkout has separate approval and
    # authentic, current, exact-transaction verdict validation requirements.

if __name__ == "__main__":
    asyncio.run(main())
```

Run `python verify_cart_example.py`. The synthetic buyer's ceiling is $50 USD, with one allowed merchant, one item, and all-in costs explicitly supplied. Expected output:

```text
$55.00: BLOCK
$45.00: MATCH
```

Test evidence (December 20, 2026): MCP 2.3.0 successfully initialized the dedicated endpoint and listed exactly three tools on the live service without a key. The exact example logic was exercised against an isolated local ProveCart service with the endpoint changed to loopback and a synthetic trial credential. Both verdicts returned signed evidence references and exactly two checks were deducted (23 of 25 remaining). The Hermes configuration was checked against its documented YAML keys and allowlist; a full authenticated Hermes agent runtime session was not run.

## Other transaction types and monitoring

The same authorized trial key also supports digital-service charges, subscriptions and supplier invoices through the separate `https://api.provecart.com/mcp/spending` connection. The [spending verification guide](https://github.com/provecart/provecart/blob/main/docs/spending-verification.md) documents the exact inputs, budget limits, duplicate checks and monitoring mode. Monitoring consumes the shared 25-check allowance and cannot authorize payment. These additional tools are outside the tested cart example above.

## Try one real transaction only if it is already authorized

For a developer whose Hermes agent already prepares a real shopping cart, booking or reservation:

1. Keep the original confirmed buyer constraints separate from the merchant's actual proposal. Capture known all-in charges; do not assume unknown costs are zero.
2. Submit only the necessary authorized transaction data to the appropriate verification tool. Keep CorpusIQ account data and payment credentials outside the verification call.
3. Treat REVIEW, BLOCK, unavailable verification and mismatched or expired verdicts as reasons to pause. Correct only within the existing authorization and recheck a changed proposal. Continue after MATCH only with a current, authentic, transaction-bound result and all required approvals.
4. The operator can stop after the live verification. No new purchase is required to participate.

Read the [one-cart challenge](https://github.com/provecart/provecart/blob/main/docs/one-cart-challenge.md) for the pilot. Operators who want help mapping the fields can use the [public integration support issue](https://github.com/provecart/provecart/issues/1). Please share only the project and integration question, without customer data, credentials or private evidence. A real live verification and a completed purchase are separate milestones.
