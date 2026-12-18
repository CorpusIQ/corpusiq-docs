---
title: "Vercel Labs vGPU - WebGPU Library Skill Setup"
description: "vercel-labs/vgpu: 3.4K combined installs across 3 listings; a cross-runtime WebGPU library for shaders, 3D scenes and GPU tensors."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vercel-labs-vgpu-setup/"
robots: "index,follow"
last_updated: "2026-12-18"
tags: ["hermes skill", "agent skill", "skill setup", "webgpu", "shaders", "3d"]
---

# Vercel Labs vGPU - Setup Guide

**Source:** [vercel-labs/vgpu](https://www.skills.sh/vercel-labs/vgpu) via skills.sh - 3.4K combined installs across 3 indexed listings; first seen Dec 18, 2026 (morning sweep)
**GitHub:** 2,915 stars, MIT license, `canary` branch, last pushed 2026-12-17, three skills at `skills/vgpu/SKILL.md` plus `.claude/skills/vgpu-agent-flow/SKILL.md` and `.claude/skills/visual-explainer/SKILL.md` (5,044 files).
**Category:** WebGPU / graphics / GPU compute
**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 6 Pass, 3 Warn, 0 Fail.

vgpu is a TypeScript library for WebGPU built by Vercel Labs. Its headline features are typed WGSL imports (shader files import and export like TypeScript modules, with reflection keeping binding names and layouts correct), a single `Gpu` context that every entry point takes as its first argument, and one public API that runs in the browser, headless Node (`vgpu/node`, Dawn-backed) and a deterministic mock (`vgpu/mock`) for tests and CI.

The repo is explicitly agent-ready: docs, the example gallery and shader validation all run from the CLI (`npx vgpu docs`, `npx vgpu examples`, `npx vgpu check`), and vgpu.sh publishes an `agents.md` manifest plus `llms.txt` and `llms-full.txt` for LLM consumption. The skills.sh listings are a thin documentation router (vgpu), an agent-flow workflow skill, and a visual-explainer skill that turns problems and PRs into step-by-step infographics.

## Installation

Install the skills listing:

```bash
npx skills add vercel-labs/vgpu
```

The vgpu skill itself is a documentation router with no versioned API reference; it queries the docs bundled with the vgpu version installed in the project. Add the library to a project first:

```bash
pnpm add vgpu
pnpm add -D @webgpu/types
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| vgpu | 2,124 | Build, debug, test and optimize WebGPU projects: WGSL workflows, browser and Node rendering, testing, performance and Blender asset integration. |
| vgpu-agent-flow | 720 | Lead workflow for developing vgpu features and Blender assets with the repository's subharness specialists. |
| visual-explainer | 566 | Explain a problem, issue, PR or feature as a step-by-step infographic with syntax-highlighted snippets and focused diagrams. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

WebGPU is powerful but verbose: binding layouts, typed shader modules and device setup usually have to be hand-declared and kept in sync. vgpu removes that friction with typed WGSL imports and a single `Gpu` context, so an agent writing shader code spends its effort on the shader, not the plumbing.

The multi-runtime design is what makes it safe to use in an agent loop. The same code runs in the browser, in headless Node, and against a deterministic mock adapter, so an agent can iterate and test without a GPU, then render for real. The mock is built specifically for CI, which means an agent can write shader tests that run anywhere.

The agent resources round it out: a searchable example gallery copyable from the CLI, offline docs lookup, and a published llms.txt so the model has a current index of the API without cloning the monorepo.

## Usage

| You say | What happens |
|---|---|
| "Build a fullscreen shader effect" | The vgpu skill walks init(), surface(), effect() and frameLoop() with a typed WGSL import. |
| "Run my WebGPU code headless in Node" | It uses vgpu/node against a Dawn-backed device and reads pixels back with target().read(). |
| "Test my shader without a GPU" | It swaps in vgpu/mock, a deterministic software adapter, so tests never need a GPU. |
| "Explain this PR as an infographic" | visual-explainer produces a step-by-step visual from the code or actions with a problem/solution boundary. |
| "Guide feature work on vgpu itself" | vgpu-agent-flow leads research, API design, implementation and asset iteration with the subharness team. |

## Verification

Confirm the three skill files exist on the `canary` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/vercel-labs/vgpu/canary/skills/vgpu/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/vercel-labs/vgpu/canary/.claude/skills/vgpu-agent-flow/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/vercel-labs/vgpu/canary/.claude/skills/visual-explainer/SKILL.md | head -12
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-18) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| vgpu | Pass | Pass | Warn |
| vgpu-agent-flow | Pass | Pass | Warn |
| visual-explainer | Pass | Pass | Warn |

The sample covers all 3 indexed listings. All three skills are Pass on the Gen Agent Trust Hub and Socket and each carries a Warn on Snyk; there are no Fails.

## Limitations

- Snapshot data, verified 2026-12-18: 3,410 combined installs across 3 indexed listings; 2,915 GitHub stars; MIT license; last pushed 2026-12-17. Counts drift over time.
- The default branch is `canary`, not `main`; keep the branch in any raw URL or clone command and do not normalize it.
- This is a monorepo: the public entry point is `vgpu`, backed by eight packages (`@vgpu/cli`, `@vgpu/core`, `@vgpu/wgsl`, `@vgpu/wgsl-std`, the node and mock adapters, and `@vgpu/render`).
- The vgpu skill is a thin documentation router with no bundled API reference; it queries docs from the installed vgpu version, so the answers track the dependency, not the skill snapshot.
- All three skills carry a Snyk Warn; read the security pages before production use.

## Related

- [Three.js Agent Skills - 3D & WebGL Suite Setup](/hermes/skills/catalog/threejs-agent-skills-setup)
- [Three.js Awesome Graphics - Procedural Rendering Setup](/hermes/skills/catalog/threejs-awesome-graphics-setup)
- [WebGL Animation Skills - Three.js and Shaders](/hermes/skills/catalog/iart-webgl-animation-skills-setup)
- [PStack Skills - Engineering Discipline Suite Setup](/hermes/skills/catalog/pstack-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use `npx vgpu examples search "raymarching"` to find a gallery example, then `npx vgpu examples pull <id> --out ./example` to copy its full source without cloning the repo.
- Reach for `vgpu/mock` in tests so the suite runs anywhere a GPU is not available, including CI.
- Query the offline docs with `npx vgpu docs cat getting-started.md` or `npx vgpu docs find effect` instead of browsing vgpu.sh every time.
- Start from the performance playbook defaults (bundles, target pre-warm, in-place set(), instancing) when writing shaders for production.
- Point the agent at vgpu.sh/llms.txt so it has a current documentation index before writing any shader code.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
