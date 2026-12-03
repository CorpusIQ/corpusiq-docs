---
title: "Roboflow Computer Vision - Detection Workflow Setup"
description: "roboflow/computer-vision-skills: 3.3K combined installs across 13 indexed listings, computer vision skills for data, training and inference."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/roboflow-computer-vision-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "computer vision", "roboflow", "inference"]
---

# Roboflow Computer Vision - Setup Guide

**Source:** [roboflow/computer-vision-skills](https://www.skills.sh/roboflow/computer-vision-skills) via skills.sh - 3.3K combined installs across 13 indexed listings

**GitHub:** [roboflow/computer-vision-skills](https://github.com/roboflow/computer-vision-skills), 57 stars, Apache-2.0 license, branch main, last pushed 2026-12-03, not archived. Skills ship under skills/ with plugin manifests for Claude Code, Codex, Cowork and ChatGPT, plus an MCP server config in .mcp.json.

**Category:** Computer vision - data management, training, inference and workflows

**Quality Tier:** 🟡 Yellow. 13 of 13 skills sampled: 35 Pass, 4 Warn, 0 Fail verdicts across the three scanners.

roboflow/computer-vision-skills is a plugin-shaped source of truth for agents doing computer vision work: skills plus MCP configuration covering data management, training, evaluation, inference, model selection, Workflows, Universe and the Roboflow platform APIs. The canonical skill content lives in skills/, and the Claude Code and Codex manifests point at those files directly; the Cowork and ChatGPT packages are built from the same source.

The install model is a clean split: the Roboflow MCP server exposes live tools for projects, images, annotations, versions, models, Workflows and feedback, while the skills own the durable guidance and workflow playbooks. The bundled connection uses OAuth by default, so no API key is required; an API-key fallback exists for headless clients that cannot complete OAuth.

## Installation

Install as a plugin for Claude Code:

```bash
claude plugin marketplace add roboflow/computer-vision-skills
claude plugin install roboflow
```

Or install the standalone skills without the MCP bundle:

```bash
npx skills add roboflow/computer-vision-skills
```

Install a single skill:

```bash
npx skills add roboflow/computer-vision-skills --skill roboflow-inference
```

For Codex, register the marketplace source, restart, then install from the plugin browser:

```bash
codex plugin marketplace add roboflow/computer-vision-skills
codex /plugins
```

The bundled connection uses OAuth; setting ROBOFLOW_API_KEY alone does not configure MCP authentication, which needs an explicit header configuration.

## What It Provides

skills.sh publishes per-skill install counts for all 13 indexed listings. The 10 most-installed listings are shown below; the remaining 3 are summarized under the table.

| Skill | Installs | Use For |
|---|---|---|
| roboflow-inference | 381 | Interactive previews, deployment comparison, Workflow publishing, devices, Vision Events |
| roboflow-training-and-evaluation | 379 | Training, model diagnosis, accuracy improvement, Active Learning |
| roboflow-api-reference | 374 | REST and Inference API URL patterns, auth, parameters, error codes |
| roboflow-data-management | 361 | Upload, labeling, dataset organization, projects, splits, versions |
| roboflow-universe | 351 | Search and use public datasets and pre-trained models |
| roboflow-product-navigation | 322 | Where features live in the app, intent to page URL mapping |
| roboflow-plans-and-pricing | 317 | Plans, credit usage, cost estimation |
| roboflow-cloud-storage | 243 | Connect S3 and GCS buckets to mirror images into a workspace |
| roboflow-custom-weights-upload | 239 | Upload locally trained weights (YOLO, RF-DETR, YOLO-NAS, PaliGemma, Florence-2) |
| roboflow-batch-processing | 142 | Run a Workflow over many images or videos; monitor and download |

The remaining 3 indexed listings range from 45 to 72 installs (draw-vision 72; workflow-from-eval 69; roboflow-model-journey 45).

## Why This Matters for Hermes Agents

This suite is a clean example of the plugin-plus-MCP split done right. The skills carry the durable how-to knowledge (API URL patterns, training diagnosis, deployment comparison) while the MCP server carries the live, authenticated tools, so an agent's context stays cheap and the guidance does not go stale with the API. It also models a careful credential posture: OAuth by default, an explicit API-key fallback for headless clients, and documentation that warns against pasting a private key into chat or committing it. For a Hermes agent that means it can drive a full vision pipeline, from mirroring a bucket and labeling to training, evaluating, deploying and running inference, with the playbook that tells it which step comes next. The training and workflow-from-eval skills in particular encode an eval-driven loop: measure a candidate Workflow, diagnose the underperforming model, and only then tune.

## Usage

| You say | What happens |
|---|---|
| "Train a model to detect my defect class" | roboflow-training-and-evaluation walks through architecture selection, model IDs, checkpoints and the Model Evaluation metrics |
| "What does this endpoint do and how do I authenticate it" | roboflow-api-reference gives URL patterns, parameters, auth and error codes for the REST and Inference APIs |
| "Run my Workflow over this folder of 5,000 images" | roboflow-batch-processing stages the files, submits the job, monitors it and downloads results |
| "Mirror my S3 bucket into a Roboflow workspace" | roboflow-cloud-storage sets up storage credentials, a bucket-mirror datasource and glob rules, then validates access |
| "Which public model detects forklifts" | roboflow-universe searches the Universe repository of datasets and pre-trained models |

## Verification

After install, confirm the skills registered:

```bash
npx skills list
```

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/roboflow/computer-vision-skills/main/skills/roboflow-inference/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| roboflow-inference | Pass | Pass | Warn |
| roboflow-training-and-evaluation | Pass | Pass | Pass |
| roboflow-api-reference | Pass | Pass | Pass |
| roboflow-data-management | Pass | Pass | Pass |
| roboflow-universe | Pass | Pass | Warn |
| roboflow-product-navigation | Pass | Pass | Pass |
| roboflow-plans-and-pricing | Pass | Pass | Pass |
| roboflow-cloud-storage | Pass | Pass | Pass |
| roboflow-custom-weights-upload | Pass | Pass | Pass |
| roboflow-batch-processing | Pass | Pass | Pass |
| draw-vision | Pass | Pass | Pass |
| workflow-from-eval | Pass | Pass | Warn |
| roboflow-model-journey | Pass | Pass | Warn |

Across the 13 sampled skills there are 35 Pass, 4 Warn, and 0 Fail cells. Four skills carry a single Snyk Warn each (roboflow-inference, roboflow-universe, workflow-from-eval, roboflow-model-journey); the other nine are all Pass. All 13 listings have published verdicts.

## Limitations

- Snapshot data, verified 2026-12-02: 3,295 combined installs across 13 indexed listings; 57 GitHub stars; Apache-2.0 license; last pushed 2026-12-03. Counts drift over time.
- Four of the thirteen sampled skills carry a single Snyk Warn; none carry a Fail.
- Live data access goes through the Roboflow MCP server, which needs an OAuth sign-in or an API key, so the skills alone read only static guidance.
- The skills are Roboflow-specific: they document one platform's product, APIs and workflows rather than general computer vision technique.
- The README ships four plugin packages (Claude Code, Codex, Cowork, ChatGPT); the Cowork and ChatGPT builds copy or replace a subset of the skills, so not every skill is present in every package.

## Related

- [ImageGen Skills - Design Images for Coding Agents](/hermes/skills/catalog/imagegen-skills-setup)
- [LlamaParse Skills - Document Parsing for Agents](/hermes/skills/catalog/llamaparse-agent-skills-setup)
- [Pilio Skills - Image and PDF Utility API Skills Setup](/hermes/skills/catalog/pilioai-skills-setup)
- [Adobe Skills - PDF, Document and Creative Suite Setup](/hermes/skills/catalog/adobe-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install the plugin when you want the MCP tools too; use npx skills add when you only want the guidance and are wiring the server yourself.
- Keep OAuth as the connection and reserve the API-key fallback for headless clients; never paste a private key into chat or commit it.
- Install a single skill with --skill to keep the surface small when you only need one workflow.
- For open-ended business problems, start with workflow-from-eval, which builds an eval scorecard before it tunes a candidate.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
