---
title: "Rerun Agent Skills - Robotics Data and Viewer Setup"
description: "rerun-io/rerun: 1.5K combined installs across 17 listings; agent skills for logging, visualizing and querying multimodal robotics data."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/rerun-io-rerun-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "robotics", "data visualization", "multimodal"]
---

# Rerun Agent Skills - Setup Guide

**Source:** [rerun-io/rerun](https://www.skills.sh/rerun-io/rerun) via skills.sh - 1.5K combined installs across 17 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 12,029 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-18, agent skills under `skills/<name>/SKILL.md` inside a large Rust SDK repository (9,955 files).
**Category:** Robotics data / visualization and ingestion
**Quality Tier:** 🟡 Yellow. 17 of 17 sampled skills, 3 scanners each: 41 Pass, 10 Warn, 0 Fail.

Rerun is an open-source SDK and viewer for multimodal robotics data, and it ships a set of agent skills that help coding agents write correct Rerun code. The repository is the full Rerun SDK (Rust, Python and C++) with a built-in viewer; the skills themselves live under skills/ and cover the data model, chunk processing, ingestion, catalog queries, blueprints, docs and release chores.

The 17 skills.sh listings span the ingestion and visualization pipeline. rerun-data-model and rerun-chunk-processing define the fundamentals, the importer skills (rerun-mcap, rerun-parquet, rerun-lerobot, rerun-mp4, rerun-robot-model) ingest specific formats, and rerun-blueprint and rerun-table-blueprint control how the viewer renders a recording. rerun-robot-model supersedes the deprecated rerun-urdf.

## Installation

The README ships an agent-skills section; install the skills with the skills CLI:

```bash
npx skills add rerun-io/rerun
```

The skills sit alongside the SDK itself. Install the Python SDK (which bundles the viewer) with `pip install rerun-sdk`, the Rust crate with `cargo add rerun`, or the viewer binary alone with `cargo install rerun-cli --locked --features nasm`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| rerun-blueprint | 162 | Write a blueprint to change how the viewer shows a recording. |
| rerun-mcap | 151 | Ingest MCAP files into Rerun chunk streams. |
| rerun-parquet | 148 | Ingest tabular Parquet files into Rerun chunk streams. |
| rerun-lerobot | 148 | Ingest a LeRobot dataset, split into per-episode segments. |
| rerun-catalog-queries | 147 | Performance patterns and gotchas for querying a Rerun catalog from Python. |
| rerun-data-model | 145 | Map raw multimodal robot data onto the Rerun data model. |
| rerun-chunk-processing | 143 | Core mechanics of the Rerun Chunk Processing API. |
| rerun-urdf | 139 | Deprecated; superseded by rerun-robot-model for URDF model ingest. |
| rerun-mp4 | 78 | Ingest .mp4 video into Rerun chunk streams. |
| assemble-changelog | 61 | Assemble per-PR changeset entries into a release changelog. |
| rerun-docs | 53 | Where Rerun docs and code snippets live and how to search them. |
| rerun-dataset-conversion | 43 | Convert multimodal robotics datasets into layered Rerun recordings. |
| investigate-puffin | 41 | Investigate Puffin profiler recordings and find slow scopes. |
| rerun-robot-model | 12 | Drive the Rerun robot model APIs for URDF and MJCF ingest. |
| dataset-conversion | 5 | Listed on skills.sh; no SKILL.md in the repository tree (rerun-dataset-conversion is the documented equivalent). |
| rerun-update | 3 | Check for the latest Rerun release, update SDK and viewer, and migrate code. |

The remaining 1 indexed listing is rerun-table-blueprint (2 installs), table-specific viewer blueprints.

## Why This Matters for Hermes Agents

Rerun is the standard tool for looking at robotics data, and the skill set exists because getting ingestion right is subtle. The skills encode the two decisions that matter most: what the data should become (rerun-data-model) and how to build it safely (rerun-chunk-processing, which mandates reader and lens pipelines over hand-built chunks). For a Hermes agent writing any Rerun conversion, those two skills are the difference between a correct pipeline and a fragile one.

The importer skills are format-specific and reference-quality: each one names the exact API, the common failure mode (for example, an empty MCAP-derived stream) and the fix. The blueprint skills round out the loop by controlling how the viewer renders a recording, including table and scatter-plot views for dataset segments. The whole set is the kind of vendor-maintained reference that stays in sync with the SDK it documents.

## Usage

| You say | What happens |
|---|---|
| "Convert this MCAP recording to Rerun" | rerun-mcap selects topics and decoders and ingests the file into chunk streams. |
| "Ingest this LeRobot dataset" | rerun-lerobot splits it into per-episode segments and registers it on a catalog. |
| "Design a blueprint for this recording" | rerun-blueprint maps archetypes to views and writes the layout. |
| "Why is this catalog query slow?" | rerun-catalog-queries applies its performance patterns and gotchas. |
| "How do I map this robot data onto Rerun?" | rerun-data-model resolves the entity, component and timeline decisions. |
| "Update my Rerun SDK and viewer" | rerun-update checks the latest release and migrates code. |
| "Assemble the changelog for 0.x.y" | assemble-changelog merges upcoming changeset entries into CHANGELOG.md. |

## Verification

```bash
curl -fsSL https://raw.githubusercontent.com/rerun-io/rerun/main/skills/rerun-data-model/SKILL.md | head -12
```

Confirm the skill files exist under `skills/<name>/SKILL.md` on the `main` branch before installing, and note that the README also documents a companion MCP server and a viewer agent panel.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| rerun-blueprint | Pass | Pass | Pass |
| rerun-mcap | Pass | Pass | Warn |
| rerun-parquet | Pass | Pass | Pass |
| rerun-lerobot | Pass | Pass | Warn |
| rerun-catalog-queries | Pass | Pass | Warn |
| rerun-data-model | Pass | Pass | Pass |
| rerun-chunk-processing | Pass | Pass | Warn |
| rerun-urdf | Pass | Pass | Warn |
| rerun-mp4 | Pass | Pass | Pass |
| assemble-changelog | Pass | Pass | Warn |
| rerun-docs | Pass | Pass | Pass |
| rerun-dataset-conversion | Pass | Pass | Warn |
| investigate-puffin | Pass | Pass | Pass |
| rerun-robot-model | Pass | Pass | Warn |
| dataset-conversion | Pass | Pass | Pass |
| rerun-update | Pass | Pass | Warn |
| rerun-table-blueprint | Pass | Pass | Warn |

The sample covers all 17 indexed listings. It carries no Fail verdicts; 10 listings carry a Snyk Warn, and every Gen Agent Trust Hub and Socket cell passes. The skills are documentation and Python reference files inside a large SDK, so the main review point is confirming any script they instruct you to run.

## Limitations

- Snapshot data, verified 2026-12-20: 1,481 combined installs across 17 indexed listings; 12,029 GitHub stars; Apache-2.0 license; last pushed 2026-12-18. Counts drift over time.
- The repo is an active SDK (nearly 10,000 files); the skills live in a small skills/ directory inside it, so the star and file counts reflect the SDK, not just the skills.
- rerun-urdf is deprecated and superseded by rerun-robot-model; dataset-conversion has no SKILL.md in the repository tree.
- The install index and the skill inventory drift slightly: rerun-table-blueprint carries 2 installs and sits below the 3-install cutoff used here.
- Ten listings carry a Snyk Warn; none carry a Fail.

## Related

- [Civitai Skills - Open Source Platform Dev Workflows](/hermes/skills/catalog/civitai-skills-setup)
- [Open Artifact - Agent-Native Artifacts Suite Setup](/hermes/skills/catalog/open-artifact-setup)
- [Text to CAD Skills - 3D Model and URDF Setup](/hermes/skills/catalog/text-to-cad-skills-setup)
- [ABAP Skills - Agent Skills for SAP ABAP Developers](/hermes/skills/catalog/abap-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read rerun-data-model first whenever converting or modeling a dataset, before any importer skill.
- Prefer rerun-robot-model over the deprecated rerun-urdf for robot model ingest.
- Use rerun-blueprint for a single recording's layout and rerun-table-blueprint for table views over dataset segments.
- Read rerun-docs before answering any "how does Rerun do X" question; it points at the searchable docs and snippets.
- Let rerun-update run once per session before the first Rerun task to catch stale SDK versions.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
