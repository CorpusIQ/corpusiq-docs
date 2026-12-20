---
title: "Flowful CAD Skill - 3D-Printable Model Setup Guide"
description: "flowful-ai/cad-skill: 0.5K combined installs across 1 listing; generate parametric 3D-printable models with CadQuery."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/flowful-ai-cad-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "cad", "3d printing", "cadquery"]
---

# CAD Skill - Setup Guide

**Source:** [flowful-ai/cad-skill](https://www.skills.sh/flowful-ai/cad-skill) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 808 stars, NOASSERTION license, `main` branch, last pushed 2026-11-09, one skill at the repo root `SKILL.md` with example scripts and a helper toolchain (32 files).
**Category:** Parametric 3D modeling / CAD
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

CAD Skill is a Claude Code skill for generating parametric 3D-printable models using CadQuery. Describe a physical object and the agent writes a parametric script, exports STL, renders previews, and iterates until it is right. It ships example models including Gridfinity bins, a phone case, a magnetic door catch, and a segmented desk cable tray.

The repo is a small toolchain around the skill: a Gridfinity bin generator (gridfinity.py), a fit checker for parts that go together (mating.py), a scan-to-outline extractor (outline_from_scan.py), a headless STL-to-PNG renderer (preview.py), and a wrapper (run_cadquery_model.py) that runs a CadQuery script, captures errors, checks build volume and emits JSON so the agent can self-correct in a loop.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add flowful-ai/cad-skill
```

The README's install path clones the repo into the Claude skills directory:

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/flowful-ai/cad-skill ~/.claude/skills/parametric-3d-printing
```

Requires Python 3.10-3.12 (CadQuery's OCC kernel has no wheels for 3.13+). uv fetches Python 3.12 if it is missing:

```bash
uv venv --python 3.12 && source .venv/bin/activate
uv pip install -r requirements.txt
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| parametric-3d-printing | 464 | Generate parametric 3D-printable models with CadQuery: script, STL export, previews and iteration. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Parametric modeling is a natural fit for agents because the design lives in code, not in a mesh. A script can be edited, diffed and re-run, so an agent can iterate on a part the way it iterates on source, and the run_cadquery_model.py wrapper turns that loop into something self-correcting: run, capture errors, check build volume, emit JSON, fix.

The helper modules encode real fabrication knowledge. mating.py checks that parts neither collide nor rattle when assembled, gridfinity.py generates bins that fit a real standard, and outline_from_scan.py traces an object's footprint from a 3D scan. Those are the lessons a general model does not know, packaged as importable code.

For an agent that builds physical things, the skill shows the full loop from natural-language description to a printable STL plus a rendered preview, which is the same shape as the code-to-artifact loop agents already run.

## Usage

| You say | What happens |
|---|---|
| "Design a wall mount for an Arduino Uno" | The skill writes a parametric script, exports STL and renders a preview. |
| "I need a snap-fit lid for this box" | The skill models the lid and runs the fit check so it locates without rattling. |
| "Make a Gridfinity bin for this mouse" | gridfinity.py plus outline_from_scan.py produce a bin sized to the object's footprint. |
| "Does this part fit my printer's bed?" | run_cadquery_model.py checks the part against the build volume. |
| "Show me a preview of this model" | preview.py renders a headless six-view PNG from the STL. |
| "Convert this STL to 3MF" | stl_to_3mf.py converts the file for Bambu Studio or PrusaSlicer. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/flowful-ai/cad-skill/main/SKILL.md | head -12
```

After installing, set up the Python environment (uv or Python 3.10-3.12), install requirements, then ask the agent to run one example script to confirm the toolchain works before modeling a new part.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| parametric-3d-printing | Pass | Warn | Warn |

The sample covers 1 of 1 indexed listing. It passes the Gen Agent Trust Hub and carries Warn on both Socket and Snyk. The skill runs Python against locally generated scripts and dependency packages, so review requirements.txt and any generated script before execution.

## Limitations

- Snapshot data, verified 2026-12-19: 464 combined installs across 1 indexed listing; 808 GitHub stars; NOASSERTION license; last pushed 2026-11-09. Counts drift over time.
- GitHub metadata reports NOASSERTION, while the README states the PolyForm Noncommercial License 1.0.0, free for noncommercial use, modification and distribution; treat the skill as source-available, not OSI-permissive.
- CadQuery's OCC kernel has no wheels for Python 3.13+, so the environment must pin 3.10-3.12.
- The skill produces STL geometry, not manufacturability guarantees; printability checks live in design-review.md and the wrapper's bed-size check.

## Related

- [RunPod vLLM Claude Code Skill - GPU Model Serving Setup](/hermes/skills/catalog/runpod-vllm-claude-code-setup)
- [Product Launch Motion - Launch Video Skill Setup](/hermes/skills/catalog/abubakrchan-product-launch-motion-setup)
- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)
- [ARIS Skills - Autonomous ML Research Setup](/hermes/skills/catalog/auto-claude-code-research-in-sleep-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep generated scripts vendored next to the helper modules (gridfinity.py, mating.py) so each model script is self-contained.
- Use run_cadquery_model.py with `--bed a1` so the build-volume check catches oversized parts before printing.
- Run mating.py on any two parts that assemble so the joint locates instead of rattling.
- Generate previews with `--strict` to fail on non-watertight meshes before export.
- Start from an examples/ script that is close to your part, then edit, rather than modeling from nothing.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
