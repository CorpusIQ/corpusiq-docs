---
title: "TYRETEST.eu MCP - Tyre Catalogue, Tests and EU Labels"
description: "Keyless MCP over 42 tyre manufacturers: EU labels, TYRETEST scores, test rankings, shop prices, driver reviews and vehicle-fit lookup."
category: "Automotive / Tyres"
stars: "n/a (hosted remote Streamable HTTP, keyless, 14 read-only tools plus a review submission and a correction report)"
added: 2027-01-02
source: "mcpservers.org sitemap shard servers/21 addition read 2027-01-02T10:01Z (slug www-tyretest-eu-mcp-server); POST https://www.tyretest.eu/mcp initialize 200 as TYRETEST.eu 1.4.0 and tools/list 14 tools; eight tools/call driven the same hour"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, tyres, automotive, eu-label, tyre-tests, prices, catalogue, keyless]
last_updated: "2027-01-02"
---

# TYRETEST.eu MCP

**The TYRETEST.eu tyre catalogue behind one keyless endpoint: 42 manufacturers, EU labels (fuel, wet grip, noise), the TYRETEST.eu Score, published test rankings, driver reviews, shop prices, and a vehicle-fit lookup that starts from a car make and model. Answers are in EUR and every price carries the shop that offered it.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://www.tyretest.eu/mcp
Auth:          none
Tools:         14 (12 read-only lookups, submit_tyre_review and suggest_correction behind an email sign-in)
serverInfo:    TYRETEST.eu 1.4.0
Registry:      no record found on registry.modelcontextprotocol.io
Vendor:        tyretest.eu (EU tyre catalogue and test database)
```

## The handshake, measured

`POST https://www.tyretest.eu/mcp` with a JSON-RPC `initialize` and no credential answered **HTTP 200** as **TYRETEST.eu 1.4.0**, advertising the description "The TYRETEST.eu tyre catalogue: tyres, EU labels, TYRETEST.eu Scores, tyre tests, comparisons, driver reviews and current shop prices with links to the shops."

The initialize `instructions` set a scope limit: use these tools **only for questions about tyres** for cars, SUVs, vans and campers - models, sizes, EU labels, tests, ratings, reviews, tread, prices, news - and not for weather, general knowledge or other products.

`tools/list` answered **HTTP 200** with **14** tools:

| Tool | What it returns |
|---|---|
| `search_tyres` | Concrete tyres (model + size + load/speed index) by size, season, manufacturer, character, label values, score and price |
| `get_tyre` | Full properties of one tyre: size, load/speed index, EU label with EPREL link, features, TYRETEST.eu Score parts, price |
| `compare_tyres` | 2 to 8 tyres side by side, with the cheapest shop offers and which tyre is best per criterion |
| `compare_price_segments` | Premium, midrange and budget segments for one size: counts, median and lowest price, average score, typical label |
| `get_test_ranking` | Best summer, winter or all-season tyres of a year across published tests (ADAC, AUTO BILD and others) |
| `search_tyre_models` | Product lines by name, manufacturer, season or character, with size counts and score range |
| `get_tyre_model` | Full model dossier: description, characters, launch year, lifecycle, sizes |
| `get_tyre_reviews` | Driver reviews with per-criterion stars (handling, wet, snow, comfort, wear) |
| `get_tyre_tread` | Tread picture and design note |
| `find_vehicle_tyres` | Factory tyre sizes for a car make, model, year and engine, then best rated tyres in a size |
| `recommend_tyre_type` | Summer/winter, summer-only or all-season advice from snow exposure, annual km and driving style |
| `list_manufacturers` | 42 manufacturers with price segment, country, website and model count |
| `submit_tyre_review` | Sends a driver review (needs the user's email sign-in confirmation) |
| `suggest_correction` | Reports a wrong or missing data point (needs `confirmed: true`) |

## Driven: eight calls on 2027-01-02

- **`search_tyres` `{"width": 205, "aspectRatio": 55, "rimDiameter": 16, "season": "SUMMER", "limit": 6}` returned `total` 294.** Top rows: **Nokian Tyres Powerproof E 205/55 R16 94V XL** rating 9.9 (no shop offer), **Michelin Primacy 5 Energy 205/55 R16 91V** 9.8 at **EUR 93.62** with 3 offers, **Continental UltraContact NXT 205/55 R16 94W XL** 9.7 at **EUR 117.26** with 2 offers, **Bridgestone Turanza T005** 9.7 (0 offers), **GoodYear EfficientGrip Performance 2** 9.7 at **EUR 89.79** with 3 offers, **Michelin e.Primacy** 9.6 (0 offers). Each row carries the EU label (fuel, wet grip, noise dB, noise class), characters such as SPORT and ECO, and `scoreParts` that show which inputs were populated (manufacturer specs 9.9, tests, reviews and wear null).
- **`list_manufacturers` returned 42** with price segment and country: BFGoodrich (MIDRANGE, US, 9 models), Barum (MIDRANGE, CZ, 12), Bridgestone (PREMIUM, JP, 29), Ceat (BUDGET, IN, 4), Continental (PREMIUM, DE, 43), Debica (BUDGET), Dunlop, Falken, Firestone, Fulda, GT Radial, Giti and more.
- **`get_test_ranking` `{"season": "SUMMER", "year": 2026}` returned 18 tests and 59 ranked models.** Place 1 **Continental PremiumContact 7** score **83.7** (10 tests, 7 wins, 8 podiums), 2 Pirelli Cinturato C3 78.2, 3 Hankook Ventus evo 76.1, 4 Continental SportContact 7 72.1, 5 GoodYear Eagle F1 Asymmetric 6 71.6. The answer explains the ranking: each place counts 0 to 100 by field size and the score is averaged with a pull toward 50 when a tyre appeared in few tests. Test names carry the source and date, e.g. ADAC 02/2026 Sommer (1 of 16), AUTO BILD 03/2026 (7 of 20), Auto Express 08/2026 (2 of 8).
- **`compare_price_segments` for 205/55 R16 SUMMER** read, in EUR: **PREMIUM** 121 tyres over 43 models, typical 83.23, lowest 56.29, highest 177.87, average score 8.7, 79% wet grip A, 70 dB, typical label C/A/B; **MIDRANGE** 125 tyres over 36 models, typical 65.40, lowest 43.44, highest 105.35, score 8.2, 54% wet grip A, 71 dB; **BUDGET** 48 tyres over 23 models, typical 56.00, lowest 41.90, highest 124.65, score 7.9, 33% wet grip A, 71 dB, typical label C/B/B. Only 68 of 121 premium tyres, 77 of 125 midrange and 20 of 48 budget tyres carried a shop price (`tyresWithPrice`).
- **`find_vehicle_tyres` `{"make": "Volkswagen", "model": "Golf", "year": 2020}` returned step `model`** with 8 matching generations to pick from: GOLF VIII (2019-2024, modelId 94), GOLF VII (2012-2021, modelId 1334), GOLF ALLTRACK VIII, GOLF VIII Variant, GOLF SPORTSVAN VII, GOLF VII Variant, GOLF VII Van, GOLF ALLTRACK VII Variant. The lookup is a conversation, not a lookup-by-value: it gives back the choices first.
- **`get_tyre_model` for Michelin Primacy 5 returned a 91,833-character dossier**: market launch year 2025, lifecycle CURRENT, season SUMMER, characters COMFORT and MILEAGE, rating range 8.6 to 9.1 (average 9), and the vendor's note of more than 150 variants from 16 to 22 inches.

## Limits, caveats and defects

- **Season is an uppercase enum.** `season: "summer"` or `"summer"` in lower case is refused with `MCP error -32602: Input validation error: Invalid option: expected one of "SUMMER"|"WINTER"|"ALL_SEASON"`. Pass `SUMMER`, `WINTER` or `ALL_SEASON`.
- **Prices are affiliate shop links.** Every `productUrl` in a price row is an `awin1.com/pclick.php` link; the price object names the webshop (`Reifen.de`, `reifentiefpreis.de`), currency and `inStock`.
- **Half the catalogue has no shop price.** `tyresWithPrice` was 68 of 121 premium, 77 of 125 midrange and 20 of 48 budget in the measured size; rows can read `lowestPrice: null`, `offerCount: 0`.
- `submit_tyre_review` and `suggest_correction` are the only write paths and both need explicit user confirmation (the vendor sends an email sign-in code); nothing was submitted.
- Review scores are from drivers and the vendor says a review is **not** the TYRETEST.eu Score and not a tyre test.

## FAQ

### Is TYRETEST.eu MCP free to use?

Yes. `initialize` and `tools/list` answered **HTTP 200 without a credential**; there is no registry entry and no auth scheme advertised.

### Does it cover trucks and motorcycles?

The instructions name **cars, SUVs, vans and campers**. The results include a `vehicleType` field (`PCR` on the passenger tyres returned here); no commercial-truck or motorcycle classes were measured.

### Where do the test rankings come from?

`get_test_ranking` aggregates published tyre tests and names each one with its date and the tyre's place in the field (ADAC 02/2026 Sommer, AUTO BILD 03/2026, Auto Express 08/2026, GTU/ARBO/AUTO ZEITUNG 02/2026 and more). The score is computed by place within each test, not copied from the magazine.

## See also

- [TYRETEST.eu](https://www.tyretest.eu/) - the catalogue site behind the server
