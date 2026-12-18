---
title: "PPT Agent Skills - Code-Driven Presentation Generation Setup"
description: "sunbigfly/ppt-agent-skills: 0.9K combined installs across 1 listing; state-machine multi-agent pipeline that turns a prompt into a professional PPTX."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sunbigfly-ppt-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "presentation", "pptx", "slides", "deck"]
---

# PPT Agent Skills - Setup Guide

**Source:** [sunbigfly/ppt-agent-skills](https://www.skills.sh/sunbigfly/ppt-agent-skills) via skills.sh - 0.9K combined installs across 1 indexed listing; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 937 stars, NOASSERTION license (GitHub metadata reports NOASSERTION; the README declares MIT), `main` branch, last pushed 2026-06-08, a single skill at the repo-root `SKILL.md` with a `references/` knowledge base and 15 `scripts/` (127 files).
**Category:** Presentation / slide deck generation
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

PPT Agent, published by sunbigfly, is a state-machine-driven multi-agent framework that turns a single prompt into a professional PPTX, built to eliminate the hallucinations, visual overlaps and layout instability common in direct LLM generation. The pipeline runs seven stages: interview, branch routing, research, narrative outline, global style lock, per-slide parallel production, and dual-format export.

Each stage commits its artifact to disk and passes a gate validator before the next begins, and every subagent runs in an isolated context with an explicit model parameter, so cross-phase contamination is prevented by design. The Chinese-language README is primary and `README_EN.md` provides the English documentation.

## Installation

```bash
npx skills add sunbigfly/ppt-agent-skills
```

The project runs as an agent skill with no separate deployment; trigger the full pipeline by giving the agent a request such as "generate a 15-page pitch deck about embodied intelligence trends in a dark tech style". Outputs land in `ppt-output/runs/<RUN_ID>/` with a web preview and dual-format PPTX.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| ppt-agent | 904 | State-machine multi-agent pipeline that generates a professional PPTX (HTML rendering, pixel-level visual QA, dual PNG and SVG export) from a one-line request. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Presentation generation is the classic failure mode for a single-pass model: slides overlap, layouts drift, and content hallucinates. PPT Agent attacks each failure structurally. A JSON contract is validated before HTML rendering, a pixel-level visual QA loop screenshots every slide and rewrites DOM and CSS on collision, and a state machine gates every stage.

The stateless checkpoint recovery is the engineering detail worth copying. Instead of a progress file, the pipeline infers its resume point by scanning the artifacts already on disk (`outline.txt`, `style.json`, `slide-N.png`), so an interrupted run resumes without corrupting completed slides.

For a builder wiring agent skills into a product, the useful pattern is the data-and-render separation: planning and validation happen on structured JSON, and the visual layer is a separate, audited step rather than a single prompt-to-pixels leap.

## Usage

| You say | What happens |
|---|---|
| "Make a presentation about 2026 embodied intelligence trends, 15 pages, dark tech style." | Runs the full P0-P5 pipeline and exports PPTX plus a preview. |
| "Make a presentation about X." | Triggers the skill and starts the structured interview for requirements. |
| "Beautify my existing PPT." | Runs the redesign path through the same per-slide production and QA gates. |
| "Turn this document into slides." | Compresses the source material and builds an outline before rendering. |
| "Build a pitch deck for a product launch." | Produces the deck with the selected theme style and chart templates. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/sunbigfly/ppt-agent-skills/main/SKILL.md | head -20
```

After installing, run a small request and confirm the artifacts land in `ppt-output/runs/<RUN_ID>/`, including `outline.txt`, `style.json`, `slide-N.png` and the dual PPTX exports.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ppt-agent | Pass | Pass | Fail |

The sample covers 1 of 1 indexed listing. The skill passes the Gen Agent Trust Hub and Socket and carries a Snyk Fail. The pipeline runs locally (Puppeteer rasterization, PNG and SVG export) and needs no API keys, but the Snyk finding means you should review the dependency tree before production use.

## Limitations

- Snapshot data, verified 2026-12-18: 904 combined installs across 1 indexed listing; 937 GitHub stars; NOASSERTION license; last pushed 2026-06-08. Counts drift over time.
- The license field is ambiguous: GitHub metadata reports NOASSERTION while the README declares MIT and a LICENSE file is present; treat it as unresolved rather than a standard permissive grant until confirmed.
- The primary SKILL.md and README are written in Chinese; skills.sh indexes no English skill description, so the Use For cell above is grounded in the English README (`README_EN.md`).
- The framework orchestrates subagents with an explicit model parameter, so it expects an agent environment that supports subagent dispatch and image review.
- Last pushed 2026-06-08, so the toolchain and pipeline details may lag newer agent runtimes.

## Related

- [Slide Design Skill - AI Presentation Engine Setup](/hermes/skills/catalog/slidespeak-slide-design-skill-setup)
- [Presentation Skill - Editable PowerPoint Deck Setup](/hermes/skills/catalog/siril9-presentation-skill-setup)
- [Presentations Skills - Bold Minimal Deck Workflow Setup](/hermes/skills/catalog/aaronvanston-skills-presentations-setup)
- [HTML PPT Skill - Slide Decks From an Outline](/hermes/skills/catalog/html-ppt-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run a small deck first to confirm the subagent model dispatch works in your agent environment before a large deck.
- Review the per-slide screenshots from the visual QA step; the gate catches overlaps but the human eye catches taste.
- Use the PNG raster export for guaranteed cross-platform fidelity and the SVG export when you need to edit text after delivery.
- Keep the interview step specific (audience, tone, page count, style); the style lock in P3.5 drives every later slide.
- If a run is interrupted, just re-run; the stateless resume scans existing artifacts and continues from where it stopped.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
