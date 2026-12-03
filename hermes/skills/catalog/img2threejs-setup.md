---
title: "img2threejs - Image-to-3D Procedural Three.js Setup"
description: "img2threejs/img2threejs: 3.6K combined installs across 1 indexed listing, image-to-3D reconstruction as code-only, animation-ready Three.js models."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/img2threejs-setup/"
robots: "index,follow"
last_updated: "2026-12-03"
tags: ["hermes skill", "agent skill", "skill setup", "threejs", "image-to-3d", "3d modeling"]
---

# img2threejs - Setup Guide

**Source:** [img2threejs/img2threejs](https://skills.sh/img2threejs/img2threejs) via skills.sh - 3.6K combined installs across 1 indexed listing; first seen Dec 3, 2026 (Dec 3, 2026 morning sweep)

**GitHub:** [img2threejs/img2threejs](https://github.com/img2threejs/img2threejs), 22,551 stars, Apache-2.0 license, branch main, last pushed 2026-12-01, not archived. The main skill ships as SKILL.md at the repo root, with an auxiliary skills/generic-extract-skill.md.

**Category:** 3D generation - procedural, code-only Three.js model reconstruction from reference images

**Quality Tier:** 🟡 Yellow. 1 of 1 skill sampled: 2 Pass, 1 Warn, 0 Fail verdicts across the three scanners; the Socket Warn and the thin single-skill sample rule out Green.

img2threejs rebuilds the object in a reference image as a code-only, procedural, quality-gated, animation-ready Three.js model. It is reconstruction-by-code, not photogrammetry, mesh extraction, or downloaded art packs. You feed it one image and it produces a TypeScript THREE.Group factory built from primitives, procedural shaders, and generated geometry, with a runtime hierarchy so the result is ready to animate.

The workflow is a staged sculpting pipeline: the image becomes an ObjectSculptSpec, then each build pass is generated and vision-reviewed against the reference, self-correcting until every identity-defining feature clears its gate. Deterministic Python scripts handle validation and gating, and model tokens are spent only on visual judgment and code, which keeps the loop token-efficient.

## Installation

Install the base skill with npm:

```bash
npx --yes img2threejs@latest install
npx --yes img2threejs@latest doctor
```

The installer links the skill into every agent it finds. The README notes it writes only ~/.hermes/skills/, so Hermes users should also link the skill into their profile:

```bash
ln -sfn ~/.hermes/skills/img2threejs ~/.hermes/profiles/${HERMES_ACTIVE_PROFILE:-img2threejs}/skills/img2threejs
```

Requires Node.js 18 or newer, Git, and Python 3.10 or newer, plus one of Claude Code, Codex, OpenCode, or Hermes. Optional domain plugins (character, cs2, and others) install through a separate img2 harness.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| img2threejs | 3,635 | Rebuild a reference image as a code-only, quality-gated, animation-ready procedural Three.js model |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

This skill is a worked example of keeping an agentic vision loop cheap by pushing mechanical work into deterministic scripts. Instead of asking the model to re-read the whole model every pass and score pixels by hand, the Python pipeline handles validation, gating, spec authoring, PBR extraction, and comparison-sheet packaging, and the model's tokens go to a single pass-or-fail judgment per sheet. A strict-quality gate fails closed before any code is generated, so you never spend tokens rendering a model that was underspecified from the start. The output is diffable TypeScript plus a JSON spec rather than a multi-megabyte mesh file, which makes each pass small, reviewable, and version-controllable. For builders wiring vision into Hermes agents, the pass-gated generation and one-image-per-review discipline transfer directly to any reference-driven generation task.

## Usage

| You say | What happens |
|---|---|
| "Rebuild ./reference.png as a procedural Three.js model" | The skill validates the image, writes an assessment and spec, then generates the factory pass by pass with render reviews |
| "Maximize likeness for this person" | The opt-in projection-first path fits a parametric template to landmarks, de-lights and camera-matches the photo, then projects it |
| "Use the cs2 profile" | The cs2 plugin applies its family-specific reconstruction and review gates for weapon skins |
| "This is a creature, not a humanoid" | The skill switches to a quadruped body plan and body-unit proportion system instead of the humanoid track |
| "Stay at low effort and skip the presentation composer" | A cost ceiling limits the run to the evaluation render only |
| "Resume my reconstruction" | forge/next.py --state resumes from the local checklist, reporting the exact next command and evidence status |

## Verification

After install, confirm the skill registered:

```bash
npx --yes img2threejs@latest doctor
```

Review the SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/img2threejs/img2threejs/main/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-03) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| img2threejs | Pass | Warn | Pass |

Across the single sampled skill there are 2 Pass and 1 Warn cells; Socket flags the Warn.

## Limitations

- Snapshot data, verified 2026-12-03: 3,635 combined installs across 1 indexed listing; 22,551 GitHub stars; Apache-2.0 license; last pushed 2026-12-01. Counts drift over time.
- A single reference image cannot reveal hidden sides or guarantee exact geometry; the skill states plainly when output is approximate, stylized, or low-poly.
- Reconstruction-by-code is strongest for hard-surface objects; characters are stylized reconstructions, not photoreal likeness.
- One Socket Warn verdict means you should re-check the security pages before production use.
- Domain plugins install through a separate img2 harness, and the private environment plugin requires authorized GitHub access.

## Related

- [Three.js Agent Skills - 3D & WebGL Suite Setup](/hermes/skills/catalog/threejs-agent-skills-setup)
- [Three.js Skills - 3D Graphics Toolkit for Agents](/hermes/skills/catalog/threejs-skills-setup)
- [R3F Skills - React Three Fiber for Agents](/hermes/skills/catalog/r3f-skills-setup)
- [Meshy 3D Agent - Text-to-3D Generation and Print Setup](/hermes/skills/catalog/meshy-3d-agent-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run `npx --yes img2threejs@latest doctor` after install to confirm every agent shows "managed".
- Do not use `img2 add` to install the base repository; the base skill is not a plugin.
- Run `python3 forge/next.py --state .img2threejs/state.json` first on every resume and before every correction; never continue from memory.
- State fidelity, materials, runtime, and gate requirements in the prompt; each line maps onto a real gate or artifact.
- Keep one checkout and let every host enter it through a symlink so all agents execute the same code.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
