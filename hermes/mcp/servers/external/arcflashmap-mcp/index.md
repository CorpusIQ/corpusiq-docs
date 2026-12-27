---
title: "ArcFlashMap MCP - IEEE 1584 Arc Flash Screening"
description: "Keyless MCP with nine read-only arc flash and shock calculators built on IEEE 1584-2018 and NFPA 70E-2027 tables."
category: "Manufacturing & Industrial"
stars: "n/a (hosted remote Streamable HTTP; keyless, no sign-in, read-only)"
added: 2026-12-27
source: "mcpservers.org servers/19 refill (arcflashmap-com-mcp, lastmod 2026-12-27T00:29:37Z); POST initialize, tools/list and eleven tools/call requests on https://arcflashmap.com/api/mcp read 2026-12-27 between 10:02Z and 10:08Z; official registry record com.arcflashmap/arc-flash-tools 1.5.0"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, electrical, safety, ieee-1584, nfpa-70e, engineering, keyless]
last_updated: "2026-12-27"
---

# ArcFlashMap MCP

**An arc flash number is a calculation with a standard behind it, not a judgement a model should make. ArcFlashMap puts nine read-only screening calculators behind one keyless endpoint: incident energy, arc flash boundary, shock approach distances, PPE category limits and rubber glove class, each answer returned with its assumptions and its limits.**

```
Server type:   Remote (Streamable HTTP, hosted)
Endpoint:      https://arcflashmap.com/api/mcp
serverInfo:    arcflashmap 1.5.0, protocol 2025-06-18
Auth:          None (no sign-in, no key)
Tools:         9
Registry:      com.arcflashmap/arc-flash-tools 1.5.0
Vendor page:   https://arcflashmap.com/mcp/
Listed via:    mcpservers.org servers/19 refill (lastmod 2026-12-27T00:29:37Z)
```

## The handshake, measured

A keyless `POST initialize` answered **200** on protocol **2025-06-18** as **arcflashmap** **1.5.0**, `title: "ArcFlashMap"`. A keyless `POST tools/list` answered **200** with **9** tools. All nine were called the same hour on 2026-12-27.

The initialize `instructions` string is itself the product brief: ask the user for missing inputs instead of guessing them, give the notes and the disclaimer with every result, and treat the output as a preliminary screening estimate only.

## The nine tools

| Tool | Required | What it answers |
|---|---|---|
| `screen_ac_arc_flash` | `voltage_v`, `bolted_fault_ka`, `equipment_class`, `clearing_time_ms` | IEEE 1584-2018 incident energy, arc flash boundary, and both the full and the reduced arcing current |
| `screen_dc_arc_flash` | `voltage_v`, `bolted_fault_a`, `arc_duration_s`, `working_distance_mm`, `gap_mm`, `enclosure` | DC arc flash energy by two methods side by side, Doan maximum power and Stokes-Oppenlander |
| `nfpa70e_shock_boundaries` | `system`, `voltage_v` | NFPA 70E-2027 Table 130.4(E) limited and restricted approach boundaries, with altitude factor |
| `check_ppe_category_table` | `system`, `voltage_v`, `fault_ka`, `clearing_time_s`, `working_distance_mm` | Whether the PPE category table method is permitted for this row, or the limit that fails |
| `compare_maintenance_mode` | none (or one of five facility presets) | Incident energy before and after a faster clearing time, for example an ERMS or a changed trip setting |
| `check_label_basis_and_review` | `label_basis`, `study_date`, `as_of` | Whether a label shows one basis only under Sec. 130.5(H) and whether the assessment review is overdue |
| `estimate_transformer_fault_current` | `transformer_kva`, `secondary_voltage_v`, `percent_z`, `utility_source` | Three-phase bolted fault current at a transformer secondary from kVA, voltage and %Z |
| `check_task_arc_flash_likelihood` | `task_id` (plus `normal_operating_condition` or seven criteria) | Yes or no under NFPA 70E-2027 Table 130.5(C)(3): is an arc flash likely for this task |
| `lookup_voltage_rated_glove_and_ppe` | `system`, `voltage_v` | Lowest rubber insulating glove class, cuff colour, proof test voltages, and clothing by incident energy |

## What a call returns

- **`screen_ac_arc_flash`** on 480 V, 42 kA, `lv-switchboard`, 200 ms returned incident energy **9.3297** cal/cm2 in band **<= 25 CAL**, minimum arc rating **9.4**, working distance **609.6 mm**, arc flash boundary **2200 mm (7 ft 3 in)**, arcing current **27.5678 kA** and reduced arcing current **24.17 kA**, with `governing_case: full`. The response states the gap (32 mm) and enclosure (508 mm cube) were IEEE 1584-2018 Table 8 typical values for the class.
- **`screen_dc_arc_flash`** on 480 V, 12,000 A, 0.2 s, 455 mm, 25 mm gap, `open-air` returned the governing **1.7468** cal/cm2 by Stokes-Oppenlander (arc current 9497.6 A, arc voltage 100.09 V, arc sustained true) and **2.6459** by Doan, with a higher-energy figure **2.6459** and boundary **549 mm** against Doan's **675.6 mm**.
- **`nfpa70e_shock_boundaries`** on AC 480 V returned the **151 V - 750 V** row: limited approach **1000 mm (1.0 m / 3 ft 6 in)**, restricted approach **310 mm (0.31 m / 1 ft 0 in)**, altitude factor **1**. The standby person distance is null until an arc flash boundary is supplied.
- **`check_ppe_category_table`** on 480 V, 42 kA, 0.2 s, 455 mm returned `outcome: incident_energy_analysis_required` with the reason **42 kA exceeds 35 kA**, so the Table 130.7(C)(15)(a) method is not permitted and an incident energy analysis is required.
- **`compare_maintenance_mode`** on preset `datacenter-480v-dual-tx` returned as-found **44.7693** cal/cm2 (band EXTREME >40 CAL, boundary 4507.4 mm, 550 ms) against mitigated **4.0699** cal/cm2 (<= 8 CAL, 1197.4 mm, 50 ms): energy reduction **90.91%**, valid only when maintenance switching is confirmed on six named devices.
- **`check_label_basis_and_review`** with `label_basis: energy`, study 2019-06-01, as of 2026-12-27 returned `label_basis_ok: true`, review status **overdue**, due **2024-06-01**, **-939** days remaining. Dates are compared as sent.
- **`estimate_transformer_fault_current`** on 1000 kVA, 480 V, 5.75% Z, infinite source returned bolted fault **20.9185 kA** at the secondary terminals, full load **1202.8 A**, asymmetry factor **1.3473**, asymmetrical first-cycle **28.1825 kA**.
- **`check_task_arc_flash_likelihood`** on `rack_breaker_or_starter` in normal condition returned **yes**: "The main contacts join or leave a live bus, and a misaligned one can start an arc". Shock PPE is still required.
- **`lookup_voltage_rated_glove_and_ppe`** on AC 480 V with 8.5 cal/cm2 returned glove **Class 00** (cuff label Beige, max use 500 V AC / 750 V DC, proof test 2500 V AC / 10000 V DC, leather protector required true) and the matching clothing, head and hand protection.

## Where the answers come from

The vendor states the calculations run in the browser on the inputs sent, using IEEE 1584-2018 and NFPA 70E-2027 table values, Doan and Stokes-Oppenlander for DC, and Ralph Lee methods. Every response carries `screening_only: true` and a disclaimer that it is not a substitute for an arc flash risk assessment performed by a qualified person, carries no professional engineer's seal, and is not reviewed by OSHA, NFPA or any authority having jurisdiction. The site publishes a methodology page, a changelog and an llms.txt.

## Why this earns its place

The catalog carried [uniwire MCP](/hermes/mcp/servers/external/uniwire-mcp/) for electrical diagrams and installation checks and [TiaLink MCP](/hermes/mcp/servers/external/tialink-mcp/) for Siemens TIA Portal engineering, but no surface that performs an arc flash or shock calculation. For an electrical contractor, a facility engineer or an EHS lead, the two facts that change a work order are the incident energy at the working distance and whether the table method is still permitted; this server answers both from the standard's own equations and returns the boundary beside them.

## Recorded defects and caveats

- **Enum values are strict.** `screen_dc_arc_flash` refused `enclosure: "open"` with the valid list `open-air, panel, lv-switchgear`. `check_task_arc_flash_likelihood` refused a bare `task_id` with "Missing required argument: normal_operating_condition, or all seven criteria one by one".
- **The reduced-current case is skipped silently unless asked.** `screen_ac_arc_flash` returned `reduced_current_trap: not_evaluated` when `reduced_clearing_time_ms` was not sent.
- **Infinite source overstates the fault current.** The transformer tool notes the real current is lower and to ask the utility for its short-circuit power before a study.
- **Equipment dimensions are table defaults.** Gap and enclosure size are IEEE 1584-2018 Table 8 typical values by equipment class; the notes say to measure the real equipment.
- **Dates are not clock-checked.** `check_label_basis_and_review` compares the dates as sent and does not use the server's own clock.
- **No tool result is a safety guarantee.** Every response says de-energize equipment whenever possible.

## FAQ

### Do I need an API key or an account?

No. `initialize`, `tools/list` and all nine `tools/call` requests answered keyless on 2026-12-27; the endpoint requires no sign-in and no header.

### Which standards does it follow?

IEEE 1584-2018 for AC arc flash, Doan and Stokes-Oppenlander for DC, NFPA 70E-2027 for shock boundaries, the PPE category table and task likelihood, and NFPA 70E clothing and glove tables.

### Can I use the result as an arc flash study?

No. Every response is marked `screening_only` and carries a disclaimer that it is a preliminary estimate, not a professional engineering study, with no PE seal and no OSHA or NFPA review.

### What happens when the table method is not permitted?

`check_ppe_category_table` returns `outcome: incident_energy_analysis_required` and names the limit that failed, for example an available fault current of 42 kA exceeding the 35 kA limit for 600 V switchgear.

## Related guides

- [uniwire MCP - Electrical Diagrams and Installation Checks](/hermes/mcp/servers/external/uniwire-mcp/)
- [TiaLink MCP - Siemens TIA Portal Engineering](/hermes/mcp/servers/external/tialink-mcp/)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
