---
title: "WageLevelMap MCP - H-1B Prevailing Wage Levels"
description: "Keyless MCP over DOL prevailing wage Levels I-IV for 846 occupations and 521 areas, with 91 FR 82032 estimates from 9 February 2027."
category: "HR & Recruiting"
stars: "n/a (hosted remote Streamable HTTP; keyless, no sign-in, read-only)"
added: 2026-12-27
source: "mcpservers.org servers/19 refill (wagelevelmap-com-mcp, lastmod 2026-12-27T00:28:56Z); POST initialize, tools/list and ten tools/call requests on https://wagelevelmap.com/api/mcp read 2026-12-27 between 10:02Z and 10:08Z; official registry record com.wagelevelmap/prevailing-wage-tools 1.1.0; vendor page https://wagelevelmap.com/mcp/ read the same hour"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, h1b, perm, prevailing-wage, immigration, compensation, keyless]
last_updated: "2026-12-27"
---

# WageLevelMap MCP

**An H-1B or PERM prevailing wage is a row in a Department of Labor table, and the table changes on 9 February 2027. WageLevelMap answers the level for one occupation in one area, compares a salary against it, and returns the same figure under the DOL final rule 91 FR 82032 beside the current level.**

```
Server type:   Remote (Streamable HTTP, stateless)
Endpoint:      https://wagelevelmap.com/api/mcp
serverInfo:    wagelevelmap-mcp 1.1.0, protocol 2025-06-18
Auth:          None (keyless; 60 requests in 10 seconds, 16 KB per request)
Tools:         8
Registry:      com.wagelevelmap/prevailing-wage-tools 1.1.0
Vendor page:   https://wagelevelmap.com/mcp/
Listed via:    mcpservers.org servers/19 refill (lastmod 2026-12-27T00:28:56Z)
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-06-18** as **wagelevelmap-mcp** **1.1.0**, `title: "WageLevelMap Prevailing Wage MCP Server"`. A keyless `POST tools/list` answered **200** with **8** tools. Both levels of every answer are dated: before **9 February 2027** they are DOL OFLC published levels for the wage year July 2026 to June 2027; from that date they are WageLevelMap estimates under the DOL final rule **91 FR 82032**.

## The eight tools

| Tool | Required | What it answers |
|---|---|---|
| `search_occupations_and_areas` | `query` | SOC occupation codes and wage areas matching one search term |
| `find_wage_area` | `place` | The DOL OFLC wage area for a county with its state, or a ZIP code |
| `get_prevailing_wage_levels` | `soc_code`, `area_code` | Levels I to IV in USD before and from 9 February 2027, with provenance and employment |
| `compare_salary_to_wage_levels` | `soc_code`, `area_code`, `annual_salary_usd` | The level a salary reaches before and after the change, the gap to the next level and the raise needed |
| `check_registration_worksites` | `soc_code`, `area_codes`, `salary_min_usd` | The registration level for a list of worksites, two entries per area |
| `model_selection_odds` | none | FY 2028 selection probability by level and cap, an illustrative model of wage-weighted selection |
| `calculate_dol_wage_level` | `soc_code`, `required_education`, `required_experience_years` | The DOL worksheet level: job zone, usual education and experience, worksheet points |
| `find_wage_level_jump_corridors` | `soc_code`, `area_code`, `annual_salary_usd` | Other areas where the same salary lands at a higher level |

## What a call returns

- **`search_occupations_and_areas`** on `software developer` returned **1** occupation: **15-1252 Software Developers**, **521** areas with data, and the occupation page URL. The same query with `San Jose` appended returned nothing, with the note to search one thing at a time: a job title without the employer, or a city without the state.
- **`find_wage_area`** on `San Jose, CA` returned no match and the note that no county has this name; send a county with its state, for example `King County, WA`, or a ZIP code.
- **`get_prevailing_wage_levels`** on **15-1252** in area **41940** (San Jose-Sunnyvale-Santa Clara, CA) returned before 9 February 2027: Level I **$152,797**, Level II **$187,075**, Level III **$221,374**, Level IV **$255,653**; from 9 February 2027 estimates: **$198,164**, **$228,342**, **$258,520**, **$288,699**; employment **87,350**, provenance `oews-pchip` with the interpolation note.
- **`compare_salary_to_wage_levels`** on $195,000 in the same occupation and area returned **Level II** before the change with **$26,374** to the next level, and **Below Level I** after it with **$3,164** to reach Level I, a `level_change` of **-2**, a raise to keep the level of **$33,342** and to reach Level I of **$3,164**.
- **`calculate_dol_wage_level`** on 15-1252 with a bachelors and 2 years gave **job zone 4**, usual education bachelors, usual experience over 2 up to 4 years, worksheet points sum **1** and **Level I**.
- **`check_registration_worksites`** with areas 41940 and 41860 at $195,000 returned San Jose **Level II** and San Francisco-Oakland-Fremont **Level III**, with `lowest_level_area_codes: ["41940"]`.
- **`model_selection_odds`** returned the FY 2028 illustrative model: assumptions 340,000 beneficiaries, a level mix of 0.25 / 0.38 / 0.24 / 0.13, masters share 0.4, a 65,000 regular cap and 20,000 masters cap; Level I regular selection probability **0.0917** and masters **0.1739** in one season.
- **`find_wage_level_jump_corridors`** on $195,000 in 41940 returned the same level comparison beside a list of other areas.

## Where the answers come from

The server states its sources in every response: U.S. DOL OFLC prevailing wage data for wage year July 1, 2026 to June 30, 2027; BLS Occupational Employment and Wage Statistics (OEWS) May 2025; and the Federal Register document **91 FR 82032**. The after-change figures are marked `estimated: true` with provenance `oews-pchip` and a monotone-interpolation note, because the official OFLC levels under the final rule are not published yet. It is not legal advice and not a government filing service.

## Why this earns its place

The catalog carried [FoundRole MCP](/hermes/mcp/servers/external/foundrole-mcp/) (an H1B salary explorer over certified wages) and [Meridian by Mountain Wave MCP](/hermes/mcp/servers/external/meridian-mountain-wave-mcp/) (H-1B and PERM counts among fifteen agency systems), but no surface that returns DOL prevailing wage Levels I to IV for one occupation and area and prices the 9 February 2027 change. For an immigration attorney, a sponsor building an LCA, or a recruiter checking a salary against the prevailing wage, the level and the raise needed to hold it are the whole decision.

## Recorded defects and caveats

- **Area search takes a county or a ZIP, not a city.** `find_wage_area` on `San Jose, CA` matched nothing; use `search_occupations_and_areas` to map a city to its area code.
- **One term per search.** A multi-word query returned nothing with an explicit note.
- **`required_education` enum is plural.** The tool refused `bachelor` and listed `high_school, associates, bachelors, masters, doctorate`.
- **The post-change levels are estimates.** Marked `estimated: true` in every response until official OFLC publishes them.
- **The selection odds are a model.** The basis states it is an illustrative statistical model of wage-weighted selection under 90 FR 60864 for the FY 2028 registration, not a forecast.
- **Freshness is a wage year.** The basis field names the wage year on every response.

## FAQ

### Do I need an API key or an account?

No. `initialize`, `tools/list` and all tools answered keyless on 2026-12-27. The vendor states limits of 60 requests in 10 seconds and 16 KB per request.

### What changes on 9 February 2027?

Every level answer returns both: the DOL OFLC published levels for the wage year July 2026 to June 2027 before that date, and WageLevelMap estimates under the DOL final rule 91 FR 82032 from that date. For Software Developers in San Jose, Level I moves from $152,797 to $198,164.

### Does a $195,000 salary still reach a level after the change?

Before the change it reaches Level II with $26,374 to the next level; after it, it falls below Level I, and the tool returns $3,164 as the raise needed to reach Level I and $33,342 to hold the same level.

### Which occupations and areas are covered?

846 SOC occupation codes and 521 DOL wage areas, with the occupation record reporting 521 areas with data.

## Related guides

- [FoundRole MCP - Fact-Checked AI Job Search and Application](/hermes/mcp/servers/external/foundrole-mcp/)
- [Meridian by Mountain Wave MCP: One Company, Seventeen](/hermes/mcp/servers/external/meridian-mountain-wave-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
