---
title: "Mechanical Engineering Skills - Design and Manufacturing"
description: "baratilab/mechanical-engineering-skills: 2.1K combined installs across 33 indexed listings, agent skills for design, analysis and manufacturing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mechanical-engineering-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "mechanical engineering", "cad", "fea", "additive manufacturing"]
---

# Mechanical Engineering Skills - Setup Guide

**Source:** [baratilab/mechanical-engineering-skills](https://www.skills.sh/baratilab/mechanical-engineering-skills) via skills.sh - 2.1K combined installs across 33 indexed listings; first seen Dec 3, 2026 (Dec 3, 2026 morning sweep)

**GitHub:** [BaratiLab/mechanical-engineering-skills](https://github.com/BaratiLab/mechanical-engineering-skills), 94 stars, MIT license, branch main, last pushed 2026-11-03, not archived. Each skill is a folder under skills/ with a SKILL.md, scripts and references.

**Category:** Mechanical engineering - agent skills for design, analysis and manufacturing; 19 of the 33 package Barati Farimani Lab papers

**Quality Tier:** 🟢 Green. 20 of 33 skills sampled: 53 Pass, 7 Warn, 0 Fail verdicts across the three scanners; MIT license; last pushed 2026-11-03.

Mechanical Engineering Skills by the Barati Farimani Lab at Carnegie Mellon gives an AI agent the working habits of a mechanical engineer across design, analysis and manufacturing. The 33 skills span sizing a shaft, setting up a CFD case, finding a lattice for a target stiffness, choosing laser settings for a new alloy, and watching a 3D print layer by layer. Each skill is a folder of instructions plus tested scripts that do the numbers, so the agent orchestrates and the tools compute, with a check behind every result.

19 of the 33 skills package peer-reviewed or preprint research from the lab, each with a step-by-step tutorial that reproduces a paper's key results. The skills work with Claude Code, Claude.ai, Cursor, Codex, Gemini CLI and any agent that reads the open Agent Skills format.

## Installation

```bash
# Install every skill in this repo
npx skills add BaratiLab/mechanical-engineering-skills --all

# Pick skills interactively
npx skills add BaratiLab/mechanical-engineering-skills

# Install one skill
npx skills add BaratiLab/mechanical-engineering-skills --skill machine-element-sizing

# Install globally for Claude Code only
npx skills add BaratiLab/mechanical-engineering-skills --all -g -a claude-code

# See what's inside without installing
npx skills add BaratiLab/mechanical-engineering-skills --list
```

Skills install Python packages on demand; the full set is listed in the README's Dependencies section. External tools are needed only for specific skills: OpenFOAM v11+ for the CFD solve, FreeCAD for query2cad-freecad, and a Klipper + Moonraker printer with cameras for live print monitoring.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| machine-element-sizing | 96 | Size and check bolted joints, shafts, bearings, springs, welds and gears with shown work |
| dfm-review | 94 | Review a part for manufacturability across machining, sheet metal, molding and 3D printing |
| tolerance-stackup | 89 | Run worst-case, RSS and Monte Carlo stack-ups on a dimension chain |
| parametric-part-cad | 77 | Turn a part description into a parametric CadQuery script with STEP and STL export |
| material-selection | 76 | Select and rank materials with the Ashby method and performance indices |
| drawing-gdt-review | 76 | Audit a drawing for dimensioning and GD&T errors against ASME Y14.5 |
| engineering-calc-report | 74 | Turn calculations and notes into a formal, checkable calculation report |
| quick-fea | 74 | Run linear static and modal FEA with a hand-calculation check |
| design-review-package | 73 | Assemble requirements, FMEA, costed BOM and a PDR/CDR checklist |
| thermal-fluids-calc | 70 | Compute pipe pressure drop, heat exchanger sizing and fin design |
| mechanical-teardown | 68 | Reverse-engineer a product into a costed BOM and teardown report |
| agentscad-fdm-dfam | 67 | Make a STEP part printable by FDM with reorientation and teardrop holes |
| linkage-synthesis | 65 | Synthesize a four-bar or six-bar linkage that traces a target curve |
| sketch-to-cad | 64 | Reconstruct a dimensioned CAD model from a sketch, photo or video frames |
| mechanics-visuals | 63 | Draw Mohr's circle, beam diagrams, S-N curves and free-body diagrams |
| cadsmith-text-to-cad | 63 | Generate dimensionally exact CadQuery CAD from natural language |
| query2cad-freecad | 60 | Generate a FreeCAD macro from a plain-language query with error repair |
| lattice-inverse-design | 59 | Design a printable lattice cell for a target stiffness |
| llm-3d-print-monitor | 58 | Watch an FDM print layer by layer and apply bounded corrections |
| worked-problem-generator | 57 | Generate textbook-style problems with code-verified solutions |
| llm-mechanical-designer | 57 | Run a truss design loop ranked by exact FEM evaluation |
| image2gcode | 57 | Turn a photo or sketch into printer-ready G-code |
| stress-field-surrogate | 56 | Predict a full stress field from geometry, supports and loads |
| meltpool-geometry | 56 | Predict melt-pool depth, width and mode from laser settings |
| lpbf-defect-prediction | 56 | Predict keyholing, lack of fusion or balling from laser settings |
| cfd-simulation-setup | 56 | Set up and run an OpenFOAM case with physics checks |
| thermal-porosity | 55 | Count pores per layer from thermal images during printing |
| lpbf-superres | 55 | Upscale low-cost webcam images to high-resolution layer images |
| sls-process-optimization | 54 | Pick the next SLS batch settings from prior test results |
| rocketsmith | 54 | Size and simulate a hobby high-power rocket with printable parts |
| equation-discovery | 54 | Find an interpretable equation that extrapolates from test data |
| am-literature-rag | 52 | Answer questions with citations from your AM paper library |
| am-alloy-screening | 52 | Screen a known or new alloy for properties and printability |

All 33 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

This suite is a worked reference for turning research into dependable agent skills. Every skill ships tested scripts, so the agent orchestrates deterministic code instead of doing arithmetic itself, and every result carries the check that backs it, whether that is a hand calculation, an exact case or a re-simulation. The design-to-manufacture coverage means one install spans the whole loop, from a text or sketch description to a reviewed drawing, a checked FEA or CFD result, and a printable part. The 19 paper-backed skills show how to package a peer-reviewed method into a step-by-step tutorial an agent can reproduce, which is a strong pattern for any builder attaching an agent to a numerical or physics workflow. Because each skill is a self-contained folder with its own SKILL.md, scripts and references, you can install one skill or the whole suite with the same tool.

## Usage

| You say | What happens |
|---|---|
| "Size this shaft" | machine-element-sizing picks the loads, computes fatigue life and safety factors, and shows the work |
| "Is this part manufacturable?" | dfm-review flags rule violations and cost drivers and proposes geometry changes |
| "Turn this sketch into a model" | sketch-to-cad extracts features and dimensions and rebuilds a parametric CAD model |
| "Run FEA on this STEP" | quick-fea meshes the part and reports stress, deflection and natural frequencies against a hand calc |
| "Set up a CFD case" | cfd-simulation-setup builds an OpenFOAM case and only accepts results that pass physics checks |
| "Watch this print" | llm-3d-print-monitor pauses each layer, checks camera images and applies bounded G-code fixes |

## Verification

Review a SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/BaratiLab/mechanical-engineering-skills/main/skills/machine-element-sizing/SKILL.md
curl -sL https://raw.githubusercontent.com/BaratiLab/mechanical-engineering-skills/main/skills/quick-fea/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-03) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| machine-element-sizing | Pass | Pass | Pass |
| dfm-review | Pass | Pass | Pass |
| tolerance-stackup | Pass | Pass | Pass |
| parametric-part-cad | Warn | Pass | Pass |
| material-selection | Pass | Pass | Pass |
| drawing-gdt-review | Pass | Pass | Pass |
| engineering-calc-report | Pass | Pass | Pass |
| quick-fea | Warn | Pass | Pass |
| design-review-package | Pass | Pass | Pass |
| thermal-fluids-calc | Pass | Pass | Pass |
| mechanical-teardown | Pass | Pass | Pass |
| agentscad-fdm-dfam | Pass | Pass | Pass |
| linkage-synthesis | Pass | Warn | Pass |
| sketch-to-cad | Pass | Pass | Warn |
| mechanics-visuals | Pass | Pass | Pass |
| cadsmith-text-to-cad | Warn | Pass | Pass |
| query2cad-freecad | Warn | Pass | Pass |
| lattice-inverse-design | Pass | Warn | Pass |
| llm-3d-print-monitor | Pass | Pass | Pass |
| worked-problem-generator | Pass | Pass | Pass |

Across the 20 sampled skills there are 53 Pass and 7 Warn cells, and no Fail. The Gen Agent Trust Hub flags parametric-part-cad, quick-fea, cadsmith-text-to-cad and query2cad-freecad; Socket flags linkage-synthesis and lattice-inverse-design; Snyk flags sketch-to-cad. The other 13 listings were not sampled.

## Limitations

- Snapshot data, verified 2026-12-03: 2,137 combined installs across 33 indexed listings; 94 GitHub stars; MIT license; last pushed 2026-11-03. Counts drift over time.
- The skills.sh security page sampled only 20 of the 33 listings; the remaining 13 carry no verdicts and should be re-checked before production use.
- Several skills need external tools beyond Python: OpenFOAM v11+ for the CFD solve, FreeCAD for query2cad-freecad, and a Klipper + Moonraker printer with cameras for live print monitoring.
- thermal-porosity and lpbf-superres ship synthetic rehearsal data because the papers' datasets are not public; bring your own builds for real numbers.
- The deep-model and retrieval skills pull optional PyTorch and sentence-transformers installs, which can be heavy.

## Related

- [Text to CAD Skills - 3D Model and URDF Setup](/hermes/skills/catalog/text-to-cad-skills-setup)
- [Meshy 3D Agent - Text-to-3D Generation and Print Setup](/hermes/skills/catalog/meshy-3d-agent-setup)
- [KiCad Happy - Electronics Design Review Skills Setup](/hermes/skills/catalog/kicad-happy-setup)
- [Materials Simulation Skills - Numerical Methods and HPC](/hermes/skills/catalog/materials-simulation-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the install with `--list` first to preview the 33 skill names before pulling everything.
- Install a whole group by naming its skills, for example the manufacturing set, instead of the full suite.
- Run a skill's tests with `python skills/<skill>/tests/*.py` after install to confirm the scripts work in your environment.
- quick-fea needs gmsh and scikit-fem; cfd-simulation-setup needs OpenFOAM Foundation v11+ only for the solve.
- Deep-model skills (thermal-porosity, lpbf-superres) and dense retrieval need the optional PyTorch and sentence-transformers installs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
