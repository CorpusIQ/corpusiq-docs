---
title: "Caloroo MCP - A Food Diary an Assistant Can Read and Write"
description: "Thirty-four documented tools over a personal calorie tracker: diary reads capped at 31 days, ninety-day nutrition history, and a write half that must be enabled on the server."
category: "Consumer Health and Wellness"
stars: "n/a (closed product; official registry record app.caloroo/caloroo 0.1.0)"
added: 2026-11-28
source: "mcp.so listing createdAt 2026-11-29T01:06:25Z, last sync 01:56:48Z; official registry record app.caloroo/caloroo 0.1.0 published 2026-11-29T01:12:00Z; the OAuth chain walked on 2026-11-28: keyless initialize 401 with RFC 9728 metadata, authorization-server metadata 200, dynamic registration 201 with a client_id, an unregistered client refused at the authorize endpoint with 401 invalid_client; the 34 tools are read from the vendor's public tools reference because no token exists without an account"
relevance: "★★☆"
tags: [nutrition, health, personal-data, oauth, remote-mcp, food-diary, write-scopes]
last_updated: "2026-11-28"
---

# Caloroo MCP

**A food diary is the most tedious record a person keeps, and it is the one place where a chat assistant could legitimately help: read what was eaten, notice the pattern, plan tomorrow, save the recipe that was cooked from a video. Caloroo ships that as a remote MCP server with a scope model that separates reading a diary from writing to it, and a limit that most health connectors avoid stating: the tool surface covers your own account only, and group and client data are not shared. For a nutrition coach whose clients use the app, that sentence decides whether the connector is useful or a data-protection problem, and it is on the vendor's own page rather than in a policy PDF.**

```
Server type:  Remote (Streamable HTTP)
Endpoint:     https://my.caloroo.app/mcp
Registry:     app.caloroo/caloroo 0.1.0, published 2026-11-29T01:12:00Z
Auth:         OAuth 2.1 with PKCE S256, authorization code, dynamic client registration
Scopes:       profile:read, nutrition:read, wellness:read, workouts:read,
              nutrition:write, workouts:write, offline_access
Tools:        34 named on the vendor tools reference (20 read, 14 write)
Plan:         Personal Premium
```

## The chain, walked without an account

- **Keyless `initialize`** answered **401** with `WWW-Authenticate: Bearer resource_metadata="https://my.caloroo.app/.well-known/oauth-protected-resource/mcp"` and the full seven-scope string.
- **`/.well-known/oauth-protected-resource/mcp`** answered **200** naming the resource `https://my.caloroo.app/mcp`, the same host as the authorization server, bearer in a header, and the seven scopes.
- **`/.well-known/oauth-authorization-server`** answered **200** with `authorization_endpoint`, `token_endpoint`, `registration_endpoint` and `revocation_endpoint` on the same host, code-only response types, **S256** as the only challenge method, and two properties that matter to a client: `authorization_response_iss_parameter_supported: true` and `client_id_metadata_document_supported: true`. Revocation accepts `none` as an authentication method, and `offline_access` is offered, so a refresh token is available.
- **A dynamic registration POST** to `/oauth/register` answered **201** and issued a `client_id` (`caloroo_DXNfxzSx5mXnMQBJX95WX0iaRYtQXo_8MAtMrqYle7s`) with the registration fields echoed back.
- **An authorize request with an unregistered client id** answered **401** `invalid_client`. That is the correct behaviour and it is recorded because it distinguishes this host from servers whose authorize page opens for any string.

No account was created, so the tools below are read from the vendor's published reference rather than driven. That is the honest tier for this entry, and it is stated in the same place every entry in this catalog states it.

## The 34 tools, by what they touch

| Group | Tools | Scope | Writes |
|---|---|---|---|
| Account | `get_profile`, `get_connection_status` | `profile:read` | 0 |
| Food diary | `search_foods`, `get_food_log`, `get_food_meals`, `record_food`, `plan_food`, `update_food_entry`, `create_food_meal`, `update_food_meal`, `delete_food_meal` | `nutrition:read` / `nutrition:write` | 6 |
| Foods and recipes | `list_recipes`, `list_favorites`, `get_frequent_foods`, `list_recipe_books`, `get_recipe_book`, `create_manual_food`, `edit_food`, `create_recipe`, `open_recipe_image_upload`, `add_recipe_to_book`, `save_recipe` | `nutrition:read` / `nutrition:write` | 6 |
| Nutrition and targets | `get_nutrition_balance`, `get_nutrition_targets`, `get_nutrition_history`, `evaluate_nutrition`, `get_expenditure` | `nutrition:read` (expenditure also lists `wellness:read`) | 0 |
| Weight and body | `get_wellness_snapshot` | `wellness:read` | 0 |
| Workouts | `search_exercises`, `find_exercise_alternatives`, `get_workout_programs`, `get_workout_history`, `create_workout_program`, `update_workout_program` | `workouts:read` / `workouts:write` | 2 |

**Twenty reads, fourteen writes.** The write half is not a formality: `record_food` logs what was eaten, `plan_food` schedules food without counting it as eaten, `update_food_entry` can mark planned food as eaten, `delete_food_meal` removes a meal and the food in it, and `open_recipe_image_upload` opens a photo picker in the conversation. A grant that skips `nutrition:write` and `workouts:write` leaves an assistant that can analyse a diary but not alter it, and that is the grant to approve first.

## Four limits the page states plainly

1. **The write tools must be enabled on the server as well as granted at consent.** The vendor separates the two: a write scope that the account has not switched on does not make `record_food` available. An operator who approves every scope and still cannot log a meal has hit the server-side switch, not the OAuth grant.
2. **Access is per account.** *"Access covers only your own account. Group and client data are not shared."* A coach with twenty clients therefore cannot use one connection to read the group; each account connects itself. That is a defensible choice and it removes the most obvious misuse of a nutrition connector.
3. **The windows are fixed and short.** The food log reads up to **31 days**, nutrition history and evaluation up to **90 days**, wellness up to **90 days**, and workout history up to **90 days**. A year-over-year question cannot be answered from the tool surface, so a long-range claim built on this connector is an extrapolation.
4. **Personal Premium is required.** The server URL is available with the paid plan, which makes this entry a product feature rather than a free integration: no trial path exists to drive it.

## One metadata defect

**`/.well-known/openid-configuration` returns the web application, not a JSON document.** The request answers **200** with the Caloroo single-page app HTML rather than an OpenID provider configuration. A client that probes the OpenID path before the OAuth authorization-server metadata will read HTML where it expects JSON; the correct document is at `/.well-known/oauth-authorization-server` and it is complete. The smaller mismatch is the tool count: this catalog counted **34** named tools on the vendor's own reference while the directory listing advertises **35**, so the list is one short of the headline and neither figure can be reconciled without a token.

```json
{
  "mcpServers": {
    "caloroo": {
      "type": "http",
      "url": "https://my.caloroo.app/mcp"
    }
  }
}
```

## Where it belongs

Beside the consumer health and personal-record entries in this catalog rather than the business operations shelf, because the record is one person's food and the vendor says so. It earns the place on two things the business-facing entries do not have: a clean read/write scope split over a **personal** record, and an explicit statement that group and client data stay out of reach. For a coach or a nutritionist the honest read is that the connector serves the client's own assistant, not the coach's dashboard, and any workflow that needs twenty diaries at once is a product gap rather than a grant to widen. The vendor documents setup for ChatGPT, Claude, Gemini and Meta Muse, including the recipe-from-video flows that make the write half worth having.
