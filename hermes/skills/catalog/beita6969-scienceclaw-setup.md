---
title: "ScienceClaw Skills - Self-Evolving Science Agent Setup"
description: "beita6969/scienceclaw: 2.3K combined installs across 96 listings; verifiable self-evolving AI-for-science skills and typed operators."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/beita6969-scienceclaw-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "scientific research", "ai-for-science", "self-evolution"]
---

# ScienceClaw Skills - Setup Guide

**Source:** [beita6969/scienceclaw](https://www.skills.sh/beita6969/scienceclaw) via skills.sh - 2.3K combined installs across 96 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 1,041 stars, MIT license, `main` branch, last pushed 2026-12-21; 311 skills under `skills/<name>/SKILL.md`, the `packages/scienceclaw` engine, `mcp-servers/` and an OpenClaw gateway plugin, 8,952 files total.
**Category:** Scientific research / AI-for-science
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 53 Pass, 6 Warn, 1 Fail.

ScienceClaw, by beita6969, is an agent system for scientific work that improves the more it is used. It solves each task as a typed, executable workflow, and when a repair is reproduced under a clean replay it becomes a linked Skill (a strategy) and Operator (a typed, executable capability), kept only if it still solves its source task and improves independent validation tasks. The companion benchmark, ScienceClaw-Eval, lives on Hugging Face, and the paper is on arXiv (2610.08691).

The skills.sh listing is the skill library: 96 indexed science skills spanning food science, biostatistics, epidemiology, materials, astronomy, physics, chemistry, geospatial analysis and more, plus a 36-skill seed program of scienceclaw-* orchestration skills. The full engine adds typed workflows, a sandboxed runtime, replay verification and the evolution gate.

## Installation

The README carries no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add beita6969/scienceclaw
```

The README's own installer sets up the full engine plus Node, Python, tools, weights, MCP servers and skills:

```bash
git clone https://github.com/beita6969/ScienceClaw.git
cd ScienceClaw
chmod +x setup.sh && ./setup.sh
```

For a manual install: `pnpm install && npx openclaw onboard`, then `pip install -e packages/scienceclaw` (Python 3.11+, extras like all, vision, audio, nlp, forecast, materials, retrieval) and `python -m scienceclaw.cli setup`. Bring your own model by exporting `SCIENCECLAW_API_BASE_URL`, `SCIENCECLAW_API_KEY` and `SCIENCECLAW_MODEL`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| food-science | 44 | Food science topics: nutritional composition, food chemistry, safety hazard analysis, sensory evaluation and processing optimization. |
| biostatistics | 41 | Biostatistics for clinical and biomedical research: survival analysis, Kaplan-Meier, Cox regression, longitudinal models and diagnostic tests. |
| signal-processing | 39 | Signal processing: spectral analysis (FFT), digital filtering, time-frequency decomposition, noise reduction and modulation. |
| materials-science | 36 | Material properties: crystal structures, phase diagrams, mechanical/thermal/electronic properties and computational discovery. |
| epidemiology | 36 | Epidemiology: disease modeling (SIR/SEIR), outbreak investigation, risk factors and incidence/prevalence estimation. |
| bioinformatics | 35 | Bioinformatics: pathway enrichment, gene ontology, protein-protein networks, multi-omics integration and sequence queries. |
| environmental-science | 31 | Environmental and climate data: temperature trends, pollution, ecological modeling, carbon footprint and biodiversity metrics. |
| psychology-research | 30 | Psychological research: mental health, cognitive science and behavioral studies. |
| education-research | 29 | Education research: pedagogical evaluation, learning analytics, assessment design and curriculum analysis. |
| crossref-search | 29 | Academic metadata search via the CrossRef API: DOI resolution, citation counts, journal metadata and publisher info. |
| astronomy-cosmology | 29 | Astronomical observations and cosmological models: telescope data, celestial mechanics, stellar evolution and parameter estimation. |
| physics-solver | 28 | Physics problem solving: mechanics, electromagnetism, thermodynamics, quantum mechanics, optics and computational physics. |
| latex-writing | 28 | Write and format LaTeX documents for academic journals, including equations, tables and BibTeX entries. |
| chemistry-tools | 28 | Computational chemistry: molecular structure, reactions, thermodynamics, spectroscopy and cheminformatics (PubChem, ChemSpider). |
| geospatial-analysis | 27 | Geospatial analysis: GIS operations, spatial statistics, remote sensing, geocoding and cartographic visualization. |
| academic-deep-research | 27 | Transparent, rigorous research with a mandated two-cycle investigation, APA 7th citations and three user checkpoints. |

The remaining 80 indexed listings range from 20 to 26 installs.

## Why This Matters for Hermes Agents

ScienceClaw is the sharpest working example of the idea that a skill library should grow from verified executions instead of being written once and frozen. A repair that reproduces under reset replay becomes a linked Skill and Operator; a candidate persists only if source replay uses it, hard scientific constraints hold on independent validation tasks, and the validation score strictly improves. No LLM judge picks winners, and every update is a versioned snapshot the user promotes or rolls back.

For builders, the transferable parts are the replay gate and the typed-port workflow. Ports carry a schema of type, shape, unit and provenance, so an edit reruns only the affected nodes rather than regenerating a whole pipeline. That is the same discipline a production agent needs when it claims a result: regenerate from a reset environment and check constraints, never trust a one-shot answer.

The safety posture is explicit: code nodes run in a sandbox (separate process, scrubbed environment, static scan, runtime audit guard), updates fail closed when the model is unavailable, and the README tells you to run untrusted workloads in a container.

## Usage

| You say | What happens |
|---|---|
| "Analyze this clinical survival dataset" | biostatistics runs survival analysis, Kaplan-Meier estimation and Cox regression. |
| "Find and summarize papers on dark matter" | astronomy-cosmology or the search skills pull literature and model context. |
| "Do a rigorous literature review for my paper" | academic-deep-research runs a two-cycle investigation with citations and checkpoints. |
| "Model this disease outbreak" | epidemiology builds an SIR/SEIR model and estimates incidence. |
| "Format this manuscript for Nature" | latex-writing produces journal-formatted LaTeX with equations and BibTeX. |
| "Resolve this DOI to publisher metadata" | crossref-search queries the CrossRef API for citation and journal data. |
| "Balance this chemical reaction" | chemistry-tools handles stoichiometry, thermodynamics and spectroscopy. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/beita6969/ScienceClaw/main/skills/food-science/SKILL.md | head -12
```

After a full install, run `python -m scienceclaw.cli doctor` to see which tool modules can run on your machine, and `python -m scienceclaw.cli setup` to install and verify every tool and weight.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| food-science | Pass | Pass | Pass |
| biostatistics | Pass | Pass | Pass |
| signal-processing | Pass | Pass | Pass |
| materials-science | Pass | Pass | Pass |
| epidemiology | Pass | Pass | Pass |
| bioinformatics | Pass | Pass | Warn |
| environmental-science | Pass | Pass | Pass |
| psychology-research | Pass | Pass | Warn |
| education-research | Pass | Pass | Pass |
| crossref-search | Fail | Pass | Warn |
| astronomy-cosmology | Pass | Pass | Pass |
| physics-solver | Pass | Pass | Pass |
| latex-writing | Pass | Pass | Pass |
| chemistry-tools | Pass | Pass | Warn |
| geospatial-analysis | Pass | Pass | Pass |
| academic-deep-research | Pass | Pass | Warn |
| nlp-analysis | Pass | Pass | Pass |
| neuroscience | Pass | Pass | Pass |
| legal-search | Pass | Pass | Warn |
| social-science-analysis | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings. One skill (crossref-search) carries a Fail on the Gen Agent Trust Hub; six skills carry a Snyk Warn, and no Socket issues appear. The engine runs code nodes in a sandbox and gates every persistent update on replay evidence, but review the scripts before running untrusted workloads.

## Limitations

- Snapshot data, verified 2026-12-21: 2,304 combined installs across 96 indexed listings; 1,041 GitHub stars; MIT license; last pushed 2026-12-21. Counts drift over time.
- Only 20 of 96 listings carry security verdicts; the other 80 are indexed with install counts but no scanner results.
- This is an agent system built on the OpenClaw gateway, not a plain skills directory; the skills.sh listing installs the skill layer, while the full engine needs setup.sh and about 19 GB of weights on the full profile.
- Requires Python 3.11+ and pnpm/Node; the engine refuses tasks until setup completes (SCIENCECLAW_SKIP_SETUP_CHECK=1 is development-only).
- Persistent self-evolution reuses executed code, which can widen the attack surface; the README warns to run untrusted workloads in a container.

## Related

- [ARIS Skills - Autonomous ML Research Setup](/hermes/skills/catalog/auto-claude-code-research-in-sleep-setup)
- [Claude Scholar - Research Pipeline for Agents](/hermes/skills/catalog/claude-scholar-setup)
- [Academic Research Skills - Citations, Reviews and Writing](/hermes/skills/catalog/kalarislabs-research-agent-skills-setup)
- [ToolUniverse Science Skills - 242 Tools for Agents](/hermes/skills/catalog/tooluniverse-science-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- The engine never assumes a model family; point it at any OpenAI-compatible endpoint or a local program via the SCIENCECLAW_* environment variables.
- Use `python -m scienceclaw.cli setup --profile light` to skip weight assets larger than 1.5 GB.
- Read packages/scienceclaw/docs/DESIGN.md for the full contract, including the decisions the paper leaves open.
- `python -m scienceclaw.cli doctor` is the fastest way to learn which tool modules work on your machine and why others do not.
- Promote and roll back evolved programs with `python -m scienceclaw.cli live`; nothing persists until you promote it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
