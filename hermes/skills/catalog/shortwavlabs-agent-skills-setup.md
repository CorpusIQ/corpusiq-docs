---
title: "Shortwave Labs Agent Skills - Audio DSP Development Setup"
description: "shortwavlabs/agent-skills: 1.2K combined installs across 24 listings; audio DSP and operational governance skills for coding agents."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/shortwavlabs-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "audio dsp", "plugins", "governance"]
---

# Shortwave Labs Agent Skills - Setup Guide

**Source:** [shortwavlabs/agent-skills](https://www.skills.sh/shortwavlabs/agent-skills) via skills.sh - 1.2K combined installs across 24 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 11 stars, no LICENSE file, `main` branch, last pushed 2026-12-19; 24 skills under `skills/<name>/SKILL.md`, 906 files total.
**Category:** Audio DSP / software engineering
**Quality Tier:** 🟠 Orange. 20 of 24 sampled skills, 3 scanners each: 48 Pass, 11 Warn, 1 Fail.

shortwavlabs/agent-skills is a collection for AI coding agents that work on audio software, plus a set of operational skills for working on any project without losing evidence, stepping on others or overspending. A skill is a folder of instructions, references and sometimes tools that an agent loads when the work calls for it.

The suite splits into two families. The domain skills (16) cover firmware analysis, circuit models from SPICE to real-time DSP, JUCE and VCV Rack plugins, plugdata, Faust and Vult, and guitar gear in Blender. The operational skills (7) cover shared checkouts, handovers, instructions, research evidence, resources, releases and storage.

## Installation

The README's install command:

```bash
npx skills add shortwavlabs/agent-skills
```

Then describe the work; the agent picks the right skill. The skills themselves change no settings, install no hooks and grant no authority. The guide (guide/getting-started.md) covers a first look at the operational tools and what adoption would need.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| juce-plugin | 180 | Build JUCE audio plugins (VST3, AU, AAX, LV2) in C++ with CMake, covering DSP chains, editors, state and real-time safety. |
| dsp | 167 | Digital signal processing algorithms and tested implementations for real-time audio: filters, effects, synthesis and spectral analysis. |
| dsp-engineer | 86 | DSP-inspired engineering guidance for C++: FFT, spectra, convolution, filtering, modulation, sampling and interpolation. |
| guitar-dsp | 76 | Design and validate guitar amp/effects DSP: nonlinear waveshaping, tone stacks, cabinet IRs and RTNeural neural models. |
| faust-dsp | 76 | Write, compile and verify real-time audio DSP in Faust, the functional block-diagram language that generates C++. |
| plugdata-patch | 67 | Create and modify Pure Data / plugdata audio patches (.pd files) programmatically. |
| vult-dsp | 63 | Write, compile and verify real-time DSP in Vult, which generates plain C++ (also JavaScript and Lua). |
| vcv-rack-plugin | 61 | Build, test and package VCV Rack 2 plugins in C++ with the Rack SDK. |
| guitar-gear-modeling | 52 | Model guitar pedals, amps and hardware in Blender with real dimensions and clean hard-surface construction. |
| guitar-gear-materials | 51 | Create physically plausible Blender materials for guitar gear, including powder coat, tolex and printed graphics. |
| circuit-to-dsp | 51 | Turn a validated analog circuit reference (SPICE netlist, schematic) into a bounded realtime DSP model and prove it matches. |
| guitar-product-render | 50 | Light, frame and render guitar gear in Blender as polished commercial product photography. |
| guitar-gear-qa | 50 | Audit Blender guitar-gear scenes for dimensional, shading, material and render issues before final delivery. |
| spice-circuit-modeling | 47 | Build and qualify trustworthy SPICE/ngspice circuit references and KiCad schematic simulations. |
| bbd-modeling | 28 | Model bucket-brigade device analog delay circuits as validated real-time DSP. |
| workspace-housekeeping | 13 | Keep a workspace of many projects recoverable and lean without losing evidence. |
| research-provenance | 13 | Keep research evidence trustworthy and reusable: sources, findings, runs and lineage. |
| release-governance | 13 | Decide which exact bytes may be released and publish only what the owner approved. |
| instruction-governance | 13 | Keep coding agents' instructions consistent, portable and trustworthy across runtimes. |
| development-coordination | 13 | Coordinate cooperating coding agents sharing one git checkout, without a daemon or service. |

The remaining 4 indexed listings range from 2 to 12 installs.

## Why This Matters for Hermes Agents

The domain skills encode the details that general-purpose coding agents miss, the choices that decide whether a filter is stable in real time or a plugin survives a host. That is the same gap Hermes agents face in any specialized domain: the general model knows the language, not the physics or the ecosystem conventions that make the result correct.

The operational half is more broadly useful. Seven skills handle the problems that appear the moment agents touch a real repository: two agents (or an agent and a person) editing one checkout, work outliving a session, results cited that nobody can trace, cleanup deleting the one thing that could not be remade, and a tested file that is not the file that was published. development-coordination, research-provenance and release-governance map directly onto agent-pipeline concerns like session claims, evidence lineage and gated publication.

The suite is explicit about its own limits: the operational skills are cooperative, not a sandbox, and are not qualified to run unattended. That honesty is a feature; it tells you exactly where human judgment still belongs.

## Usage

| You say | What happens |
|---|---|
| "Build a VST3 delay plugin" | juce-plugin guides the CMake setup, DSP chains, editor and real-time safety checks. |
| "Implement a biquad filter in C++" | dsp or dsp-engineer provides tested filter implementations and engineering checks. |
| "Port this analog pedal to DSP" | spice-circuit-modeling qualifies the reference, then circuit-to-dsp turns it into a realtime model. |
| "Make a Pure Data synth" | plugdata-patch builds the .pd patch programmatically. |
| "Model this guitar pedal in Blender" | guitar-gear-modeling and guitar-gear-materials build geometry and physically plausible materials. |
| "Keep our shared checkout from clobbering each other" | development-coordination manages session claims over one checkout. |
| "What can we safely delete?" | workspace-housekeeping classifies storage by evidence and revalidates deletion manifests. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/shortwavlabs/agent-skills/main/skills/dsp/SKILL.md | head -12
```

The repo also ships a self-check (`python3 scripts/validate_skills.py`, needs Python 3 and git) that is what CI runs on every pull request.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| juce-plugin | Pass | Pass | Fail |
| dsp | Pass | Pass | Pass |
| dsp-engineer | Pass | Pass | Pass |
| guitar-dsp | Pass | Pass | Warn |
| faust-dsp | Pass | Pass | Pass |
| plugdata-patch | Pass | Pass | Warn |
| vult-dsp | Pass | Pass | Pass |
| vcv-rack-plugin | Pass | Pass | Warn |
| guitar-gear-modeling | Pass | Pass | Warn |
| guitar-gear-materials | Pass | Pass | Pass |
| circuit-to-dsp | Pass | Pass | Warn |
| guitar-product-render | Pass | Pass | Pass |
| guitar-gear-qa | Pass | Pass | Pass |
| spice-circuit-modeling | Pass | Pass | Warn |
| bbd-modeling | Pass | Pass | Pass |
| workspace-housekeeping | Pass | Pass | Warn |
| research-provenance | Pass | Pass | Warn |
| release-governance | Pass | Pass | Warn |
| instruction-governance | Pass | Pass | Warn |
| development-coordination | Pass | Pass | Warn |

The sample covers 20 of 24 indexed listings. One skill (juce-plugin) carries a Snyk Fail, eleven skills carry a Snyk Warn, and every Gen Agent Trust Hub and Socket verdict is a Pass. The repo carries no LICENSE file, so treat it as unlicensed by default and review the scripts before reuse.

## Limitations

- Snapshot data, verified 2026-12-21: 1,199 combined installs across 24 indexed listings; 11 GitHub stars; no LICENSE file; last pushed 2026-12-19. Counts drift over time.
- The README describes 23 skills in two families (16 domain + 7 operational); the tree holds 24 skill directories, with vintage-dsp-modeling not counted in that breakdown.
- The operational skills are cooperative, not a sandbox; they are not qualified to run unattended, and Windows is unsupported for the operational tools.
- Agents that share a project should use one revision of the operational skills.
- Only 20 of 24 listings carry security verdicts; the other four are indexed with install counts but no scanner results.

## Related

- [Blender Agent Skills - 3D Production Workflows](/hermes/skills/catalog/blender-agent-skills-setup)
- [AG Kit - Antigravity Agent Engineering Kit Setup](/hermes/skills/catalog/ag-kit-setup)
- [Alexander Zuev Agent Skills - Architecture Setup](/hermes/skills/catalog/alexander-zuev-agent-skills-setup)
- [ACE Studio Agent Skills - AI Music Studio Setup](/hermes/skills/catalog/beatmagic-acestudio-agent-plugin-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Describe the work, not the skill; the agent picks the right skill from the description.
- For circuit-accurate models, qualify a SPICE oracle with spice-circuit-modeling before running circuit-to-dsp.
- Choose between Faust, Vult and hand-written C++ using the comparison guidance in faust-dsp and vult-dsp.
- Treat the operational skills as detection and reporting, not a sandbox; keep a human in the loop for destructive operations.
- Run python3 scripts/validate_skills.py before contributing; it is the same check CI runs.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
