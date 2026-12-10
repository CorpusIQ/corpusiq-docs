---
title: "drawio-ai-kit - Draw.io Diagrams for Agents Setup"
description: "sparklabx/drawio-ai-kit: 1.2K combined installs across 7 indexed listings; teach agents to draw correct draw.io diagrams."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sparklabx-drawio-ai-kit-setup/"
robots: "index,follow"
last_updated: "2026-12-10"
tags: ["hermes skill", "agent skill", "skill setup", "drawio", "diagrams", "architecture"]
---

# drawio-ai-kit - Setup Guide

**Source:** [sparklabx/drawio-ai-kit](https://www.skills.sh/sparklabx/drawio-ai-kit) via skills.sh - 1.2K combined installs across 7 indexed listings; surfaced in the December 10, 2026 sweep

**GitHub:** [sparklabx/drawio-ai-kit](https://github.com/sparklabx/drawio-ai-kit), 669 stars, MIT license, branch main, last pushed 2026-10-12, not archived. One skill lives under skills/drawio/SKILL.md with domain reference files and workflow files; the five legacy domain skills were merged into it at version 2.0.0.

**Category:** draw.io diagram generation with a declarative layout engine, real stencils, and structural validation for agents.

**Quality Tier:** 🟡 Beta. 19 Pass, 2 Warn, 0 Fail across 7 sampled skills; drawio carries a Gen Agent Trust Hub Warn and drawio-bpmn a Snyk Warn.

sparklabx/drawio-ai-kit is an orchestration and validation framework that lets AI agents generate structurally precise draw.io diagrams for AWS, Azure, GCP, Databricks and BPMN. It attacks the failure mode where an agent invents a stencil ID and draws an empty shape by wiring together three components: a declarative catalog of real draw.io stencil IDs, codified design principles, and a structural validator that audits diagram XML before serialization.

The agent reaches these through a self-contained drawio-ai CLI (one bundled file, zero runtime dependencies, no lifecycle hooks, no sudo). At version 2.0.0 the five separate domain skills were merged into a single drawio skill that loads only the domain reference it needs, and the CLI is a reproducible Bun-minified build of the readable src/ tree.

## Installation

One-line installer (CLI plus skill):

```bash
curl -fsSL https://raw.githubusercontent.com/sparklabx/drawio-ai-kit/refs/heads/main/install.sh | sh
```

Manual install via npm or Bun:

```bash
npm i -g drawio-ai-kit && drawio-ai skill install
bun add -g drawio-ai-kit && drawio-ai skill install
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| drawio-aws | 307 | AWS architecture diagrams (VPC, landing zones, serverless); merged into the drawio skill, no separate directory in the current tree. |
| drawio-bpmn | 260 | BPMN swimlane and process diagrams; merged into the drawio skill, no separate directory in the current tree. |
| drawio-azure | 223 | Azure architecture diagrams (hub-spoke, VNet); merged into the drawio skill, no separate directory in the current tree. |
| drawio-gcp | 217 | GCP architecture diagrams (VPC, shared VPC); merged into the drawio skill, no separate directory in the current tree. |
| drawio-databricks | 215 | Databricks lakehouse and data platform diagrams; merged into the drawio skill, no separate directory in the current tree. |

The remaining 2 indexed listings range from 1 to 23 installs.

## Why This Matters for Hermes Agents

Diagram generation is where agents hallucinate most visibly: a made-up stencil ID produces a blank shape or a broken file, and the failure only appears after the user opens it. This kit removes that class of error by forcing every icon through a catalog of real draw.io IDs with official colors and connection points, then validating the XML for unknown stencils, dangling edges, and broken geometry before it is serialized.

The declarative layout engine is the second lever. An agent describes topology and nesting, and the engine computes coordinates, so diagrams stay consistent instead of depending on hand-placed pixels that drift as the design changes.

The single drawio skill is written in short, explicit steps so small fast models can drive it end to end, and the render plus vision self-check loop lets the agent iterate on its own output. For a builder, the zero-dependency CLI and the no-lifecycle-hooks install posture make it safe to give an agent unattended diagram work.

## Usage

| You say | What happens |
|---|---|
| Draw an AWS three-tier web app | The drawio skill checks the CLI, loads the AWS domain reference, and builds a validated diagram. |
| I need a BPMN swimlane for this process | The skill loads the BPMN reference and builds a pool and lane diagram. |
| Find the right icon for S3 | drawio-ai search returns the exact stencil name and a ready-to-paste style. |
| Validate this diagram XML | drawio-ai validate lints for unknown stencils, dangling edges, and geometry problems. |
| Render this to PNG | drawio-ai render exports a PNG and runs a vision self-check. |
| Scaffold a VPC diagram | drawio-ai scaffold copies a runnable build script from the examples directory. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/sparklabx/drawio-ai-kit/main/skills/drawio/SKILL.md | head -20
```

The SKILL.md path resolves (HTTP 200). After installing, confirm the CLI and the registered skill:

```bash
drawio-ai skill install
ls ~/.claude/skills/drawio
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-10) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| drawio-aws | Pass | Pass | Pass |
| drawio-bpmn | Pass | Pass | Warn |
| drawio-azure | Pass | Pass | Pass |
| drawio-gcp | Pass | Pass | Pass |
| drawio-databricks | Pass | Pass | Pass |
| drawio | Warn | Pass | Pass |
| drawio-aws-architect | Pass | Pass | Pass |

All 7 sampled listings carry real verdicts; drawio (Gen Agent Trust Hub) and drawio-bpmn (Snyk) carry Warns.

## Limitations

- Snapshot data, verified 2026-12-10: 1,246 combined installs across 7 indexed listings; 669 GitHub stars; MIT license; last pushed 2026-10-12. Counts drift over time.
- The install index outruns the tree: 7 indexed listings against one skill directory (skills/drawio); the five legacy domain skills and drawio-aws-architect carry install counts but have no separate directories after the 2.0.0 merge.
- drawio (Gen Agent Trust Hub) and drawio-bpmn (Snyk) carry Warn verdicts; re-check the security pages on skills.sh before production use.
- PNG render and the vision self-check need the draw.io desktop CLI, and Graphviz is required for the autolayout of large graphs.
- The catalog bundles third-party logos whose trademarks are not covered by MIT (see NOTICE); review before redistributing a base64 bundle.
- The shipped dist/ is minified but reproducible from src/; prefer reading install.sh before running the one-line installer.

## Related

- [AWS Architecture Diagram Skill - Draw.io Diagram Setup](/hermes/skills/catalog/aws-architecture-diagram-skill-setup)
- [Eraser Diagram Skills - Architecture Diagrams for Agents](/hermes/skills/catalog/eraserlabs-eraser-io-setup)
- [AWS Agent Skills - Per-Service Cloud Engineering Setup](/hermes/skills/catalog/aws-agent-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run install.sh with --dry-run first to see exactly what it will do before it touches anything.
- Keep the CLI updated with npm i -g drawio-ai-kit@latest && drawio-ai skill install; the skill drives the CLI, so engine fixes reach you on update.
- Reach for drawio-ai search instead of guessing stencil names; it tolerates typos and aliases like k8s, pg, and es.
- Install the draw.io desktop CLI only if you want PNG render and the vision self-check; the core workflow needs neither.
- Prefer the native stencils over base64 icons for smaller files and cleaner licensing.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
