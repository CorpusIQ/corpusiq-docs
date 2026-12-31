---
title: "IC50 Calculator MCP - 4PL Dose-Response Curves"
description: "Keyless MCP that fits a 4PL dose-response curve for IC50/EC50 with a 95% confidence interval, Hill slope, R-squared and ELISA back-calculation."
category: "Science / Research"
stars: "0 (jarbaslabs/ic50-calculator, MIT, created 2026-12-30)"
added: 2026-12-31
source: "chatmcp/mcpso issue #11092 filed 2026-12-31T04:40:40Z; POST https://ic50.jarbaslabs.dev/mcp initialized and driven keylessly 2026-12-31 10:01Z to 10:04Z (initialize, tools/list, five fit_dose_response calls and two interpolate_samples calls plus refusal probes); ic50.jarbaslabs.dev read the same hour; official registry dev.jarbaslabs.ic50/ic50-calculator 0.1.1 isLatest at read; GitHub jarbaslabs/ic50-calculator metadata and description the same hour"
relevance: "★★★☆☆"
tags: [mcp, discovery, sweep, night, science, dose-response, ic50, ec50, curve-fit, elisa, calculator, keyless, remote]
last_updated: "2026-12-31"
---

# IC50 Calculator MCP

**Paste a dose-response plate into the chat and get the number a curve-fit was built to produce: the 4PL fit, IC50 or EC50 in the doses' own unit, a 95% confidence interval, the Hill slope, both plateaus and R-squared, plus the reverse - the concentration behind a signal on an ELISA standard curve.**

```
Server type:   Remote, Streamable HTTP (JSON responses)
Endpoint:      https://ic50.jarbaslabs.dev/mcp
Auth:          none (free, no key; 30 calls per minute per IP)
serverInfo:    ic50-calculator 0.1.1, protocol 2025-06-18
Tools:         2 (fit_dose_response, interpolate_samples)
Registry:      dev.jarbaslabs.ic50/ic50-calculator 0.1.1 (isLatest at read 2026-12-31)
Website:       ic50.jarbaslabs.dev (browser calculator by Jarbas Labs)
Repository:    github.com/jarbaslabs/ic50-calculator (MIT, 0 stars, created 2026-12-30)
```

## The handshake, measured

`POST https://ic50.jarbaslabs.dev/mcp` with a JSON-RPC `initialize` answered **HTTP 200** keylessly with no session id and no `WWW-Authenticate` header, as **ic50-calculator** version **0.1.1** on protocol **2025-06-18**. Its `instructions` string states the contract plainly: "Dose-response math for data analysis agents. fit_dose_response fits one 4PL curve and returns IC50/EC50 with a 95% CI, Hill slope, plateaus, R² and warnings. interpolate_samples back-calculates unknown sample concentrations from a 4PL standard curve (ELISA). One curve per call, 4PL only. Free, no key; 30 tool calls per minute per IP." `tools/list` returned **2** tools with full JSON schemas.

## Two tools

| Tool | What it does |
|---|---|
| `fit_dose_response` | Fits one 4PL (variable slope) curve by least squares on every replicate. Required: `doses` (linear scale, > 0, up to 400 points) and `responses` (one per dose, or replicates per dose). Optional: `fix_bottom`, `fix_top`, `fix_hill` to constrain plateaus or slope, and `label` to name the midpoint (`IC50` for a rising inhibition curve; default follows the slope: falling = IC50, rising = EC50). |
| `interpolate_samples` | Inverse 4PL for ELISA-style standard curves: gives the concentration of each unknown sample from its signal (replicates averaged), times an optional per-sample `dilution`. Accepts `doses` + `responses` to fit the standard curve, or a fitted `curve` object directly. |

## Driven calls, measured

**A rising 8-point curve.** `fit_dose_response` with doses 0.1 to 300 and responses 8, 12, 25, 50, 78, 90, 96, 98 returned `label: "EC50"`, `direction: "increasing"`, **EC50 = 3.267** with a **95% CI of 3.040 to 3.512**, `Hill 1.120`, `bottom 6.046`, `top 98.01`, `R² 0.9999`, `n 8`, `df 4`, `converged: true`, `iterations: 7`, `warnings: []`.

**A falling 8-point curve, labelled IC50.** The same doses with responses 95 down to 2 and `label: "IC50"` returned `direction: "decreasing"`, **IC50 = 3.138** (95% CI 2.644 to 3.724), `Hill -1.290`, `bottom 3.461`, `top 95.61`, `R² 0.9989`, `converged: true`, `warnings: []`.

**A 5-point curve.** Doses 1 to 100 with responses 95, 80, 50, 20, 5 returned EC50 = 9.830 (95% CI 4.722 to 20.46), `Hill 1.146`, `R² 0.9998`, converged.

**Fixed plateaus.** Four points with `fix_bottom: 0` and `fix_top: 100` returned EC50 = **5.477** (95% CI 4.323 to 6.940), `Hill 2.198`, `R² 0.9972`, and the output carries `fixed: {"bottom": 0, "top": 100}`.

**ELISA back-calculation.** `interpolate_samples` on the first standard curve with samples u1 at signal 25 and u2 at signal 50 with dilution 10 returned `counts: {"ok": 2, "extrapolated": 0, "below": 0, "above": 0, "invalid": 0}` and concentrations **0.980** and **30.198** (`concentration = inverse 4PL of the mean signal, times dilution`).

**Refusals are named.** Two doses returned `isError: true` "need at least 4 different doses (got 2)"; four points for four parameters returned "need more data points than fitted parameters (4 points, 4 parameters)"; a non-numeric `doses` returned "doses and responses must be arrays of numbers"; `interpolate_samples` with no `samples` returned "samples must be a non-empty array of {name, y}".

## What the model and the numbers are

The model is the 4PL (variable slope) equation printed in every response: `y = bottom + (top - bottom) / (1 + 10^((logIC50 - log10(dose)) * hill))`. The confidence interval comes from the asymptotic standard error of logIC50 times t(0.975, df), and each response carries the standard errors for bottom, top, logIC50 and hill plus `sy_x`, `n`, `df`, `n_doses` and the iteration count. Every fit in this drive reported `converged: true` and an empty `warnings` list.

The vendor page is a free browser calculator billed as a GraphPad Prism alternative, stating that the fit is validated against the R package drc and that the data never leaves the page; related pages cover an EC50 calculator and a 4PL calculator. The MCP endpoint is the same math for an agent.

## Defects and limits measured

- **One curve per call.** The instructions and schema say so; there is no batch fit and no multi-dataset compare.
- **4PL only.** No 3PL, 5PL or biphasic models.
- **Minimum data.** At least 4 different doses, and more data points than fitted parameters - 4 points with 4 free parameters is refused by name.
- **Asymptotic CI, not profile.** The note in every response says the CI is computed from the asymptotic SE of logIC50, not a profile-likelihood interval; with `n = 5` (df 1) the interval is wide (4.72 to 20.46 on the five-point curve).
- **Label defaults to the slope.** A rising curve defaults to `EC50`; a rising percentage-inhibition curve wants `label: "IC50"` passed explicitly.
- **Rate limit.** 30 tool calls per minute per IP per the instructions; the schema caps 400 points per fit and 2,000 samples.
- **Version drift.** `serverInfo` and the registry are both 0.1.1 (registry 0.1.1 published 2026-12-31T05:55Z, isLatest); the repository is the browser calculator (MIT, 0 stars, created 2026-12-30), not the server code.

## Why This Matters for Operators

A lab lead or a life-sciences operator still has the plate in Excel and the answer in a scripting notebook. This puts the fit and its confidence interval in the chat with the numbers stated in the doses' own units.

- **R&D and bio labs:** fit a dose-response curve and read the IC50/EC50 with its CI and Hill slope without leaving the assistant.
- **ELISA workflows:** back-calculate unknown sample concentrations from a standard curve, with dilution applied per sample.
- **QA and reproducibility:** fixed plateaus (`fix_bottom`, `fix_top`) and a fixed slope (`fix_hill`) for normalized assays, and the iteration count and R-squared carried in the response.
- **Procurement and CRO review:** reproduce a vendor's reported IC50 from its raw table against the same 4PL model.

## Integration with CorpusIQ

CorpusIQ connects an operator's own systems - Stripe, QuickBooks, GA4, the CRM - and returns the answer with its source cited. The IC50 Calculator supplies the reference layer beside that: an operator can combine a lab result or an assay record with the fitted curve for that plate, and keep the source cited in the same answer. CorpusIQ's direct MCP requests fetch live and do not retain raw customer files or full connector response payloads; operational logs can retain query text, per-user tool-call metadata and bounded outcome summaries for up to 30 days, while optional indexed search and compliance receipts carry their own separate lifecycles.

## Limitations

- **Free and rate limited.** 30 calls per minute per IP, no account, no SLA.
- **One curve per call.** No batch fitting, no multi-curve comparison.
- **4PL only.** No 3PL, 5PL or other models.
- **Young repository.** Created 2026-12-30, 0 stars at read; the repository holds the browser calculator, not the server implementation.
- **Statistical model in the note.** The CI is asymptotic, as the response itself states.

## FAQ

### Does the IC50 Calculator MCP need an API key?

No. `initialize`, `tools/list` and every driven call answered 200 with no credential and no `WWW-Authenticate` header; the server states "Free, no key; 30 tool calls per minute per IP".

### Which models does it fit?

One 4PL (variable slope) curve per call. The equation is printed in every response, and the service says 4PL only.

### How do I get IC50 instead of EC50?

Pass `label: "IC50"`. The default follows the slope: a falling curve is labelled IC50 and a rising curve EC50 unless `label` is given.

### What does the confidence interval mean?

It is the asymptotic standard error of logIC50 times t(0.975, df). The response carries the logIC50 CI and the per-parameter standard errors, and a five-point fit has df 1, so its interval is wide.

### Can it back-calculate ELISA samples?

Yes. `interpolate_samples` takes `samples` as a list of `{name, y}` with optional per-sample `dilution` and returns one concentration per sample plus status counts for ok, extrapolated, below, above and invalid.

### What data does it refuse?

Fewer than 4 different doses, no more data points than fitted parameters, and non-numeric arrays, each with a named message.

## Related guides

- [LabSlope MCP - Blood Lab Calculators and Panels](/hermes/mcp/servers/external/labslope-mcp)
- [effectsize MCP - A Product Analytics Case Archive](/hermes/mcp/servers/external/effectsize-mcp)
- [PubBias MCP - Unpublished Clinical Trial Denominator Audit](/hermes/mcp/servers/external/pubbias-mcp)
- [External MCP Server Catalog](/hermes/mcp/servers/external/)
