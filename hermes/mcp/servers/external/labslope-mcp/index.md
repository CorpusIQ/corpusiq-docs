---
title: "LabSlope MCP - Blood Lab Calculators and Panels"
description: "Nine keyless tools that convert blood-test units and compute HOMA-IR, lipid ratios, PhenoAge and eGFR."
category: "Health Data"
stars: "listing via chatmcp/mcpso issue #9948 (December 15, 2026)"
added: 2026-12-15
source: "chatmcp/mcpso issue #9948 (LabSlope, December 15, 2026 evening sweep); https://labslope.com/mcp initialized and driven keylessly on 2026-12-15 with tools/list and eight tools/call requests"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, evening, health, lab, biomarkers, calculator, keyless]
last_updated: "2026-12-15"
---

# LabSlope MCP

**A blood-test result is written in two unit systems and read against two different ranges, standard and optimal. LabSlope answers the arithmetic questions in the chat: convert a marker between US and SI units, compute HOMA-IR, lipid ratios, PhenoAge and eGFR, and look up a preventive optimal range, with no key and no account.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://labslope.com/mcp
Auth:          none (public, read-only, rate-limited per IP)
Tools:         9 keyless (list_calculators, get_optimal_ranges, get_pricing, convert_lab_unit,
               calculate_homa_ir, calculate_lipid_ratios, calculate_phenoage, calculate_egfr,
               analyze_lab_trends)
Protocol:      2025-06-18 at initialize
Server:        labslope 0.2.0
Category:      Health Data
```

## The handshake, measured

`initialize` answered **200** as **LabSlope 0.2.0** on protocol **2025-06-18**, and `tools/list` returned **9** tools with JSON schemas. The instructions describe a privacy-first blood biomarker workbench and its free browser calculators, and every tool result carries the same disclaimer: *Educational health-record organization only; not medical advice, diagnosis, or treatment guidance.*

## Nine tools, all keyless

| Tool | What it answers |
|---|---|
| `list_calculators` | The free browser calculators, their formulas, price and URL |
| `get_optimal_ranges` | Preventive optimal range, US and SI unit and clinical note per biomarker |
| `get_pricing` | Calculator tiers: $0 calculators, free 2-visit workbench, $29 Deep Review Pass, $59/yr Family Vault |
| `convert_lab_unit` | Convert one marker between US and SI units using analyte-specific molecular weights |
| `calculate_homa_ir` | HOMA-IR and QUICKI from fasting glucose and fasting insulin |
| `calculate_lipid_ratios` | Non-HDL-C, Total/HDL, LDL/HDL, TG/HDL, remnant cholesterol, ApoB/ApoA1, optional TyG |
| `calculate_phenoage` | Levine et al. (2018) Phenotypic Age, age delta and 10-year mortality score |
| `calculate_egfr` | CKD-EPI 2021 race-free eGFR, with optional Cystatin C |
| `analyze_lab_trends` | 1-10 multi-visit panels, Silent Drift and Ceiling Watch (not driven here) |

## What it returned, driven

**Unit conversion.** `convert_lab_unit` on marker `glucose`, **100** `mg/dL`, to system `si` returned **5.55 mmol/L** and the optimal range **3.88 to 4.99**.

**Insulin resistance.** `calculate_homa_ir` on **95 mg/dL** glucose and **8.5 µU/mL** insulin returned HOMA-IR **1.99**, QUICKI **0.344**, tier **watch**, *Borderline watch zone (1.5-2.4).*

**Lipid panel.** `calculate_lipid_ratios` on TC **200**, HDL **55**, LDL **120**, TG **110**, ApoB **75** and ApoA1 **145** (all mg/dL) returned non-HDL-C **145**, remnant **25**, Total/HDL **3.64**, LDL/HDL **2.18**, TG/HDL **2.0** and ApoB/ApoA1 **0.52**, with tier **watch**.

**Biological age.** `calculate_phenoage` on a 40-year-old male panel returned Phenotypic Age **31.7**, a delta of **-8.3** years and a 10-year mortality score of **0.9%**.

**Kidney function.** `calculate_egfr` on creatinine **1.0 mg/dL**, age **45**, sex **male** returned **94.6 mL/min/1.73m²** on the CKD-EPI 2021 race-free formula.

**Optimal ranges.** `get_optimal_ranges` on `apob` returned one marker with a US optimal ceiling of **80 mg/dL** and SI ceiling **0.80 g/L**; `lipids` returned **11** markers; `get_optimal_ranges` with no filter enumerates the catalog.

**The calculator list.** `list_calculators` returned **11** free calculators, all `priceUsd` **0**: HOMA-IR, TG/HDL and TyG, PhenoAge, cholesterol ratios, unit converter, optimal ranges, Lp(a) converter, longevity, statin tracker, ApoB estimator and eGFR.

## Limits, measured

- **One disagreement in the vendor's own counts.** The instructions string says **six** free calculators, `get_pricing` says **seven**, and `list_calculators` returns **eleven**; the returned list is the measured figure.
- **Strict argument schemas.** The tool names and argument names differ (`marker`/`fromUnit`/`toSystem` on the converter, `glucoseUnit` and `insulinUnit` on HOMA-IR, `ageYears` on eGFR); a wrong name is refused with the expected field and enum, for example `toSystem: Invalid option: expected one of "us"|"si"`.
- **No lab storage through this endpoint.** The tools take numbers and return numbers; `analyze_lab_trends` asks the caller to pass anonymised panels and states it is stateless.
- **Not medical advice.** Every response carries the educational-use disclaimer; the ranges are preventive targets, not clinical thresholds.
- **`analyze_lab_trends` was not driven.** Its array-of-visits schema was read from `tools/list` but no visit payload was sent this pass.
- **Paywall exists in the product, not behind the MCP tools.** The nine tools are free; the $29 and $59 plans cover the hosted multi-visit workbench.

## Where this earns its place

No guide in the external catalog answered a blood-test calculation before this pass. LabSlope covers the routine markers a personal-health or benefits question turns on: unit normalization across US and SI panels, insulin-resistance and lipid ratios, a PhenoAge from nine standard markers, and a race-free eGFR with an optional Cystatin C path.

## Frequently asked

### Do I need an API key or an account?

No. The endpoint is keyless and the nine tools answer read-only; rate limiting is stated per IP.

### Which unit systems does it accept?

Both. Converters take `mg/dL`, `mmol/L` and `µmol/L` / `umol/L` where appropriate, HOMA-IR takes `mg/dL` or `mmol/L` for glucose and `µU/mL` or `pmol/L` for insulin, and results carry both the normalized US value and the SI value.

### Does it store my lab data?

The MCP tools take numeric values and return calculations; `analyze_lab_trends` states it is stateless and asks for anonymised panels with no names, dates of birth or record numbers.

### Can it replace a doctor's interpretation?

No. Every response says it is for education and not medical advice, diagnosis or treatment; the optimal ranges are preventive targets beside standard ranges.

### How do I connect it?

```json
{
  "mcpServers": {
    "labslope": {
      "url": "https://labslope.com/mcp"
    }
  }
}
```

No header, key or OAuth step is required.
