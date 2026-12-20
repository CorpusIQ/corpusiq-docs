---
title: "AutoCAD DWG Redraw Skills - Setup Guide"
description: "pengxiaoan/autocad-dwg-redraw-skill: 0.9K combined installs across 2 listings; Codex skills for rebuilding AutoCAD DWG/DXF from PDFs and images."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/pengxiaoan-autocad-dwg-redraw-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "autocad", "cad", "dwg", "engineering"]
---

# AutoCAD DWG Redraw Skills - Setup Guide

**Source:** [pengxiaoan/autocad-dwg-redraw-skill](https://www.skills.sh/pengxiaoan/autocad-dwg-redraw-skill) via skills.sh - 0.9K combined installs across 2 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 542 stars, no LICENSE file, `main` branch, last pushed 2026-12-17, two skills at `skills/autocad-dwg-redraw/` and `skills/autocad-image-redraw/` with Python scripts and reference docs (28 files).
**Category:** CAD / AutoCAD / engineering drawing
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 0 Warn, 1 Fail.

AutoCAD Redraw Skills is a pair of Codex skills for rebuilding and validating AutoCAD drawings. The first skill, autocad-dwg-redraw, reconstructs drawings exactly from a source DWG, a PDF-derived intermediate DWG, or a raster reference image paired with authoritative dimensions. The second, autocad-image-redraw, turns photos, scans, sketches and screenshots into editable DWG/DXF with input preflight and iterative validation.

The workflow is evidence-backed by design: every generated drawing is fingerprinted by entity count, layers, blocks, dimension styles and object distribution, then the rebuild is validated against that fingerprint. The README is explicit that image-derived drawings must not be described as dimensionally exact unless units and sufficient authoritative constraints are present.

## Installation

The README installs through the Codex skill installer rather than `npx skills`; the skills.sh listing command is:

```bash
npx skills add pengxiaoan/autocad-dwg-redraw-skill
```

The README's own install runs the Codex skill-installer script against the repo path:

```powershell
python "$HOME\.codex\skills\.system\skill-installer\scripts\install-skill-from-github.py" --repo pengxiaoan/autocad-dwg-redraw-skill --path skills/autocad-dwg-redraw
python "$HOME\.codex\skills\.system\skill-installer\scripts\install-skill-from-github.py" --repo pengxiaoan/autocad-dwg-redraw-skill --path skills/autocad-image-redraw
```

Restart Codex after installation. AutoCAD must be installed on Windows, and the Python scripts require the `pywin32` package.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| autocad-dwg-redraw | 563 | Exact, evidence-backed reconstruction from a source DWG or a PDF-derived intermediate DWG. |
| autocad-image-redraw | 302 | Turning photos, scans and sketches into editable DWG/DXF with perspective correction and validation. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

CAD is a domain where plausibility is dangerous. A drawing that looks right but carries wrong dimensions or dropped entities can be manufactured wrong, and a general-purpose agent has no way to know the difference. These skills give the agent a measurable definition of correct: fingerprint the source, rebuild, and validate entity counts, layers, dimensions and object distribution against the source.

The two skills also model a good separation of concerns. One handles the trustworthy path (a source DWG exists), the other the lossy path (only an image exists), and the image path forces the agent to classify every measurement as known, scaled, inferred or unreadable instead of quietly inventing precision. That evidence-level discipline is worth borrowing for any workflow where a model might otherwise paper over uncertainty.

The install base is small and the repo is essentially a personal project, but 542 stars suggest real users find the AutoCAD workflows useful.

## Usage

| You say | What happens |
|---|---|
| "Rebuild this DWG exactly and validate it" | autocad-dwg-redraw generates a redraw prompt, rebuilds via AutoCAD COM, then validates the result. |
| "I only have a PDF of the drawing" | The PDF-derived DWG workflow converts the PDF to an intermediate DWG before the exact redraw. |
| "Turn this photo of a drawing into CAD" | autocad-image-redraw preflights the image, corrects perspective and produces an editable DWG/DXF. |
| "Extract the outline and slots from this plate" | The image skill fits circles, plate slots and closed outer contours with center-distance checks. |
| "Compare the redraw against the source image" | The compare script overlays the CAD preview on the source and reports edge-distance differences. |

## Verification

Confirm both skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/pengxiaoan/autocad-dwg-redraw-skill/main/skills/autocad-dwg-redraw/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/pengxiaoan/autocad-dwg-redraw-skill/main/skills/autocad-image-redraw/SKILL.md | head -12
```

After installing, confirm both `skills/autocad-dwg-redraw/` and `skills/autocad-image-redraw/` folders are present and that `pywin32` is installed before running the scripts.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| autocad-dwg-redraw | Pass | Pass | Pass |
| autocad-image-redraw | Pass | Pass | Fail |

The sample covers 2 of 2 indexed listings. Both pass the Gen Agent Trust Hub and Socket; autocad-image-redraw carries a Snyk Fail. The skills run Python that drives AutoCAD through COM on Windows, so review the scripts before use.

## Limitations

- Snapshot data, verified 2026-12-19: 865 combined installs across 2 indexed listings; 542 GitHub stars; no LICENSE file; last pushed 2026-12-17. Counts drift over time.
- AutoCAD must be installed on Windows and the Python scripts require `pywin32`, so the skills are unusable on macOS or Linux without a Windows AutoCAD host.
- PDF-derived DWGs must be reported as PDF-derived, not as exact copies of an unavailable original DWG.
- Image-derived drawings must not be described as dimensionally exact unless units and sufficient authoritative constraints are present and validated.
- The repo carries no LICENSE file, so redistribution rights are unclear.

## Related

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use autocad-dwg-redraw when a source or intermediate DWG exists; it is the trustworthy path and validates against the source fingerprint.
- For a photographed drawing, correct perspective against the paper's width/height ratio first, then scale from one known dimension in the image.
- For legacy DWGs, custom objects, proxy objects, xrefs or annotative dimensions, run a visual review in AutoCAD after automated validation.
- Generate the redraw prompt first with dwg_prompt_builder.py and review its drawing fingerprint before running the rebuild.
- Add `--restart-autocad --acad-exe "C:\Path\To\acad.exe"` when AutoCAD is stuck on the Start page or COM access fails.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
