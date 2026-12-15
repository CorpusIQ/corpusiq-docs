---
title: "FAIR-EO MCP: Earth Observation Benchmarks"
description: "Nine keyless tools over 278 Earth-observation datasets, 150 models, 1,240 experiments and static test-split leaderboards."
category: "Research"
stars: "n/a (hosted; keyless, read-only, no account)"
added: 2026-12-15
source: "chatmcp/mcpso issue #9884 (FAIR-EO Hub, December 15, 2026 night sweep); POST initialize, tools/list and seven tools/call requests on https://eodata.bvlabs.ai/mcp read 2026-12-15 between 10:10Z and 10:30Z; every figure quoted from a returned payload"
relevance: "★★★★☆"
tags: [mcp, discovery, sweep, night, earth-observation, remote-sensing, datasets, benchmarks, keyless]
last_updated: "2026-12-15"
---

# FAIR-EO MCP

**Which model has actually been benchmarked on a satellite-imagery dataset, at what IoU, on which split and on which GPU: the catalogue behind the FAIR-EO Semantic Data Catalog answers over nine keyless read-only tools. 278 datasets, 150 models and 1,240 logged experiments, each with licences, splits and metrics as published.**

```
Server type:   Remote, Streamable HTTP
Endpoint:      https://eodata.bvlabs.ai/mcp
Auth:          none (keyless, read-only)
Tools:         9 (all read-only)
Protocol:      2025-06-18
Server:        fair-eo-mcp 1.0.0
Category:      Research
```

## The handshake, measured

`initialize` answered **200** with no credential as **fair-eo-mcp 1.0.0** on protocol **2025-06-18** with `logging`, `prompts`, `resources` and `tools` capabilities, and issued an `Mcp-Session-Id`. The instructions call the surface a read-only semantic catalogue: never ask it to modify data, download files, run SPARQL or train models; downloads, preparation and AiTLAS training happen in the client environment; start with `get_catalog_stats` or `search_datasets`. `tools/list` answered **200** with **9** tools.

## Nine tools

| Tool | What it answers |
|---|---|
| `get_catalog_stats` | Snapshot counts, the five task types, licence distribution and access URLs |
| `search_datasets` | Datasets by free text and structured filters (task, bands, download availability) |
| `get_dataset` | One dataset in full: task type, licence, class list and label counts, bands, spatial and statistical detail |
| `search_models` | Models by name, architecture, task support and AiTLAS availability |
| `get_model` | One model in full, with the datasets it was benchmarked on and its recent runs |
| `search_experiments` | Training runs by dataset, model, task type and metric |
| `get_experiment` | One run: hyperparameters, hardware, evaluation results and timings |
| `benchmark_leaderboard` | Leaderboard from static run metrics for a dataset or task type |
| `runtime_leaderboard` | Models ranked by logged wall-clock run time |

## What it returned, driven

**The catalogue counts.** `get_catalog_stats` returned **278** datasets, **150** models and **1,240** experiments, generated **2026-12-15T09:00:33.726Z** from the catalogue at `https://eodata.bvlabs.ai/ai4eo/`. Task types: SemanticSegmentation **124**, MulticlassClassification **63**, ObjectDetection **47**, ChangeDetection **29**, MultilabelClassification **13**, plus **2** unsupervised. The **48** licence buckets sum to the 278 datasets: **57** CC BY 4.0, **20** CC BY-SA 4.0, **16** MIT, **13** CC BY-NC-SA 4.0, **10** Apache-2.0, **9** CC0 1.0 and **84** unknown.

**A search.** `search_datasets` on `flood` returned **16** datasets, led by `california_flood` (ChangeDetection, **3500 x 2000**, **13** bands, **2** classes) and `etci2021floods` (SemanticSegmentation, **256 x 256**, **45,753** training samples, **1** band).

**One dataset.** `get_dataset` on `pastis_hd` returned PASTIS-HD, a semantic-segmentation benchmark of agricultural parcels from satellite image time series over metropolitan France (Sentinel-2 optical, Sentinel-1 SAR VV/VH, SPOT 6-7 RGB), created **2024-04-12**, licence etalab-2.0, **1280 x 1280**, **4,226** training samples, **20** classes and **10** bands; creators CNRS, CNES, IGN and Univ Gustave Eiffel; citation arXiv **2404.08351**. Label counts run from Background **15,907,494** to Void label **3,839,780**.

**The leaderboard.** `benchmark_leaderboard` on `pastis_hd` returned **20** runs across **10** ranked models on measure **IOU mean**: SegFormer **0.2235** (rank 1, A100-40GB, best epoch 34), PSPNet **0.2202** and HRNet **0.2012**. `runtime_leaderboard` on the same dataset ranked MANet first at **542.914** seconds against **1,461.596** for HRNet.

**A model search.** `search_models` on `segformer` returned **2** models: ChangeFormerV6 (architecture SegFormer, ChangeDetection, **30** benchmark runs over **10** datasets) and SegFormer (**20** runs, **10** datasets), both marked available in AiTLAS.

**Runs.** `search_experiments` for `pastis_hd` returned **20** runs; the first is run `47b7ca1c08e7482bacc61f49ed102153`, best epoch **29**, starting **2026-04-21T02:01:08.073Z**, with train, validation and test split CSV links on GitHub.

## Limits, measured

- **Scores are static test-split results** from logged runs, not a live benchmark: the response names the measure (`IOU mean`) and the split, and each run carries its own hardware and epoch.
- **84 of the 278 datasets carry an unknown licence.**
- **Some datasheet fields are inconsistent:** `pastis_hd` returns `classCount` **0** beside `numberOfClasses` **20**; `california_flood` reports `trainingSamples` "1".
- **No downloads, no SPARQL and no training:** the instructions say those happen in the client environment.
- **Read-only.**
- **Two tools were not driven:** `get_model` and `get_experiment` answered `tools/list` but were not called.

## Where this earns its place

For a team picking a segmentation model for satellite imagery, a researcher checking whether a benchmark number is real, or an analyst comparing datasets, the answer is which dataset, which split, which metric and which hardware. This server answers from the catalogue's own records with citations attached. It is the first Earth-observation surface in this catalog.

## Frequently asked

### Do I need an API key?

No. `initialize`, `tools/list` and seven `tools/call` requests answered **200** keylessly; the session id came back in the `Mcp-Session-Id` header.

### What is the difference between the two leaderboards?

`benchmark_leaderboard` ranks models by an accuracy metric on one measure (IOU mean for `pastis_hd`); `runtime_leaderboard` ranks by logged wall-clock run time in seconds.

### How many datasets and models are in the catalogue?

**278** datasets, **150** models and **1,240** experiments at the snapshot generated **2026-12-15T09:00:33.726Z**.

### Are licences shown?

Yes, per dataset and in the summary: **48** licence buckets sum to 278, including **57** CC BY 4.0 and **84** unknown.

### Does it download datasets or train models?

No. It is a read-only catalogue snapshot; the instructions say downloads, preparation and AiTLAS training happen in your environment.

## See also

- [External MCP Server Catalog](/hermes/mcp/servers/external/)
