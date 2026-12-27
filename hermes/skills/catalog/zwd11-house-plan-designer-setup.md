---
title: "House Plan Designer - Floor Plan to 2D/3D Designer Setup"
description: "zwd11/house-plan-designer: 0.2K combined installs across 1 listing; turns a floor plan into an offline 2D/3D renovation designer web page."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/zwd11-house-plan-designer-setup/"
robots: "index,follow"
last_updated: "2026-12-26"
tags: ["hermes skill", "agent skill", "skill setup", "floor plans", "interior design", "cad"]
---

# House Plan Designer - Setup Guide

**Source:** [zwd11/house-plan-designer](https://www.skills.sh/zwd11/house-plan-designer) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 26, 2026 (evening sweep)

**GitHub:** 1,341 stars, MIT license, `main` branch, last pushed 2026-11-13, one skill at the repo root (`SKILL.md`) with `assets/template.html`, `reference/` route docs and `scripts/` recognition tools, 103 files.

**Category:** Floor plan to interactive design app (2D/3D home renovation designer generation)

**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

zwd11/house-plan-designer turns a floor plan image, PDF or CAD drawing into a single-file, offline HTML renovation designer. The agent measures the walls, reads dimensions and symbols, fills in doors, windows and rooms, places furniture and MEP, and hands back an HTML file you can double-click to open with 2D layout, 3D walkthrough, furniture customization, electrical and plumbing routing, quantity takeoff and DXF export to national CAD standard.

Recognition is the heavy part: a set of Python scripts reads colored floor plans, black-background CAD screenshots, vector PDF and DXF, multi-storey sheets and full office fit-out drawings, then three reconciliation passes check walls, dimension chains and furniture placement before delivery. The input sketch or CAD drawing becomes the initial layout of the designer.

## Installation

Clone the repo into your agent's skills directory, then install the Python and Node dependencies:

```bash
git clone https://github.com/ZWD11/house-plan-designer ~/.claude/skills/house-plan-designer
pip install numpy pillow opencv-python pymupdf ezdxf pypdf
cd ~/.claude/skills/house-plan-designer/scripts && npm install
```

The browser is found automatically by `scripts/browser.mjs`: CHROME_PATH, then system Chrome, Edge or Chromium, then the Playwright or Puppeteer browser. On a slow network the npm install can use a mirror registry. Recognition uses Python and OpenCV; the DXF and export checks use pymupdf, ezdxf and pypdf.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| house-plan-designer | 243 | Turn a floor plan or CAD drawing into an offline single-file HTML renovation designer with 2D and 3D views, furniture, MEP routing and DXF export. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Reading a floor plan is a precision problem: wall thicknesses, door swings, dimension chains and the CAD symbols that carry them all have to land in millimeters, not look approximately right. This skill gives a Hermes agent the whole recognition-to-verification loop as scripts and route docs, so it measures from dimension annotations rather than eyeballing pixels, and it reconciles walls, dimensions and furniture before delivery instead of declaring a drawing done.

For builders the interesting property is the deliverable shape: a single self-contained HTML file that runs offline with three.js inlined, plus DXF export that follows GB/T 50001 drawing conventions. That means the agent's output is something a designer can actually open, walk through and hand to a contractor, not a throwaway render.

## Usage

| You say | What happens |
|---|---|
| "Turn this floor plan into a renovation designer web page" | The agent measures the plan, fills in walls and rooms, and produces a single-file HTML designer next to the image. |
| "Read this black-background CAD screenshot" | Uses cadshot.py to split layers by color, finds the axis grid and scales from the dimension text. |
| "Use the original for walls but the design drawing for furniture" | Aligns both images by their dimension chains and overlays furniture from the design drawing. |
| "Route the electrical and plumbing, separate the five systems" | Builds sockets, lighting, network, hot/cold water and drainage with per-system views and DXF export. |
| "Reconcile this before delivery" | Runs wall, dimension-chain and furniture-placement checks and lists every mismatch. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/zwd11/house-plan-designer/main/SKILL.md | head -8
```

After installing, confirm the Python dependencies import and that `scripts/browser.mjs` can find a browser, then run a sample plan through `scripts/build.py` and `scripts/check.mjs`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-26) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| house-plan-designer | Pass | Pass | Warn |

The sample covers 1 of 1 indexed listing, with 2 Pass, 1 Warn and 0 Fail across the three scanners. The single Warn lands on Snyk.

## Limitations

- Snapshot data, verified 2026-12-26: 243 combined installs across 1 indexed listing; 1,341 GitHub stars; MIT; last pushed 2026-11-13. Counts drift over time.
- The best results come from plans with dimension annotations; scans, sketches and skewed photos give a rougher first draft that relies on the agent's own inference.
- DWG files must be saved as DXF, SVG or PDF first, since the scripts do not read DWG directly.
- CAD export uses standard drawing primitives, so parametric wall objects from CAD plugins do not round-trip.
- Docs and triggers are in Chinese, matching the primary audience for the national-standard CAD output.

## Related

- [Text to CAD Skills - 3D Model and URDF Setup](/hermes/skills/catalog/text-to-cad-skills-setup)
- [Flowful CAD Skill - 3D-Printable Model Setup Guide](/hermes/skills/catalog/flowful-ai-cad-skill-setup)
- [Blender Agent Skills - 3D Production Workflows](/hermes/skills/catalog/blender-agent-skills-setup)
- [Reggie VP - Commercial Real Estate Lease Skills Setup](/hermes/skills/catalog/reggiechan74-vp-real-estate-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Feed plans with dimension annotations whenever possible; the scripts scale from those rather than guessing a single ratio.
- Read the route docs before starting, then write the HouseSpec with the example generator scripts rather than hand-editing JSON.
- Run all three reconciliations (walls, dimensions, furniture) before delivery, not just the one the user complained about.
- Deliver the HTML plus the zip so the user gets the source, spec and screenshots together.
- Treat inferred load-bearing walls as pending confirmation and list unknown symbols rather than skipping them silently.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
