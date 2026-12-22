---
title: "Intel Geti Skills - Computer Vision Model Setup"
description: "open-edge-platform/geti: 0.5K combined installs across 7 listings; build, train, optimize and run computer vision models locally."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/open-edge-platform-geti-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "computer vision", "model training", "openvino"]
---

# Intel Geti Skills - Setup Guide

**Source:** [open-edge-platform/geti](https://www.skills.sh/open-edge-platform/geti) via skills.sh - 0.5K combined installs across 7 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 1,395 stars, Apache-2.0 license, `develop` branch, last pushed 2026-12-21; 7 indexed skills under `skills/application/` and `skills/getitune/`, plus repo-development skills under `.agents/skills/`, 3,649 files total.
**Category:** Computer vision / ML model lifecycle
**Quality Tier:** 🟢 Green. 7 of 7 sampled skills, 3 scanners each: 21 Pass, 0 Warn, 0 Fail.

Geti, from Intel's open-edge-platform, is an open-source, end-to-end platform for building and continuously improving computer vision models. It covers annotation, fine-tuning, optimization, deployment and inference, with 1,600+ model variants for detection, classification and segmentation, optimized by OpenVINO for Intel CPUs, GPUs and NPUs.

The seven indexed skills split into two groups: six getitune skills cover the training engine (also a standalone Python library), and geti-using-the-pipeline operates a running Geti instance through its REST API. The skills are user-facing; the repository also carries many repo-development skills under .agents/skills/ that are not on skills.sh.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add open-edge-platform/geti
```

The README's own install targets the getitune library (CPU-only by default, or the xpu/cuda extras):

```bash
uv pip install getitune
uv pip install "getitune[xpu]" --extra-index-url https://download.pytorch.org/whl/xpu
uv pip install "getitune[cuda]" --extra-index-url https://download.pytorch.org/whl/cu128
```

The Geti application runs as a native Windows app (MSIX) or a pre-built Docker image for Linux; see application/docs/install.md for prerequisites and accelerator support.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| getitune-training-a-model | 68 | Train, fine-tune or evaluate a computer-vision model with the getitune Python API or CLI. |
| getitune-running-inference | 68 | Run inference and evaluation with a getitune model, comparing PyTorch and exported OpenVINO/ONNX backends. |
| getitune-preparing-datasets | 68 | Prepare and point datasets at getitune for training, testing and prediction (COCO, YOLO, Pascal VOC, Datumaro). |
| getitune-optimizing-a-model | 68 | Optimize an exported model with post-training INT8 quantization via NNCF. |
| getitune-exporting-a-model | 68 | Export a trained getitune model to OpenVINO IR or ONNX with FP32 or FP16 precision. |
| getitune-discovering-models | 68 | Discover which models, recipes and tasks getitune supports before training. |
| geti-using-the-pipeline | 68 | Operate a running Geti instance through its REST API: projects, datasets, annotation, training and live inference. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

These skills turn a large Python library and a REST API into a set of precise procedures an agent can follow. getitune's API surface is broad (create_engine, list_models, train, test, export, optimize, predict), and the skills pin down the decisions an agent otherwise gets wrong: which dataset layout a format detector expects, when "model name matches multiple tasks" errors, and the difference between a PyTorch checkpoint and an exported OpenVINO IR file.

The interesting property is the clean separation between the six library skills and the one application skill. Each getitune skill maps to one lifecycle stage, and geti-using-the-pipeline is explicitly scoped to operating a running instance, not changing source. For builders, that is a good model for wrapping any SDK or API: one skill per stage, with the "not for" boundaries stated up front.

The security posture is the cleanest in the batch: all seven skills carry Pass across all three scanners, which matters for a package that installs native training code and talks to a model catalog.

## Usage

| You say | What happens |
|---|---|
| "What models can getitune train?" | getitune-discovering-models lists recipes and filters by task or name pattern. |
| "Train a detection model on my COCO dataset" | getitune-preparing-datasets sets up the data, then training-a-model runs create_engine and train. |
| "Export this model to OpenVINO" | getitune-exporting-a-model produces an IR or ONNX artifact at FP32 or FP16. |
| "Quantize the model to INT8" | getitune-optimizing-a-model runs NNCF post-training quantization and re-validates. |
| "Run inference with the exported model" | getitune-running-inference predicts or tests and compares backend results. |
| "Create a project and train in a running Geti" | geti-using-the-pipeline drives the REST API end to end. |

## Verification

Confirm a skill file exists on the `develop` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/open-edge-platform/geti/develop/skills/getitune/getitune-training-a-model/SKILL.md | head -12
```

After installing, confirm getitune is importable and lists models:

```python
from getitune.engine import create_engine
from getitune.utils import list_models
all_models = list_models()
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| getitune-training-a-model | Pass | Pass | Pass |
| getitune-running-inference | Pass | Pass | Pass |
| getitune-preparing-datasets | Pass | Pass | Pass |
| getitune-optimizing-a-model | Pass | Pass | Pass |
| getitune-exporting-a-model | Pass | Pass | Pass |
| getitune-discovering-models | Pass | Pass | Pass |
| geti-using-the-pipeline | Pass | Pass | Pass |

The sample covers all 7 indexed listings and every verdict is a Pass across all three scanners (21 Pass, 0 Warn, 0 Fail). The package installs native training code and contacts a model catalog, so pin versions and review third-party notices before production use.

## Limitations

- Snapshot data, verified 2026-12-21: 476 combined installs across 7 indexed listings; 1,395 GitHub stars; Apache-2.0 license; last pushed 2026-12-21. Counts drift over time.
- The 7 indexed skills are the user-facing getitune and Geti pipeline skills; the repository also ships many repo-development skills under .agents/skills/ that are not on skills.sh.
- Ultralytics YOLO models are not included by default; they require the ultralytics extra and are distributed under the AGPL-3.0 license.
- The Windows MSIX app is licensed under the Intel Simplified Software License, and the license of a trained model varies by model type.
- Docker images may contain third-party components under different terms, listed in THIRD-PARTY-NOTICES.md.

## Related

- [Civitai Skills - Open Source Platform Dev Workflows](/hermes/skills/catalog/civitai-skills-setup)
- [Agent Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/digitalsamba-agent-video-toolkit-setup)
- [Looker Skills - Official LookML Development Suite](/hermes/skills/catalog/looker-skills-setup)
- [Loom Skills - AMD Loom Model Porting Suite Setup](/hermes/skills/catalog/loom-fun-loom-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the getitune Python API for code-first workflows, or the Geti application for a no-code experience; both lead to production models.
- Filter recipes with list_models(task="DETECTION") and resolve "model name matches multiple tasks" using getitune-discovering-models.
- Keep the develop branch in any raw URL and in the Verification snippets; it is the default branch.
- Add the ultralytics extra only if you need YOLO models, and mind the AGPL-3.0 terms when you do.
- Choose the [xpu] extra for Intel XPU acceleration or [cuda] for NVIDIA; CPU-only is the default.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
