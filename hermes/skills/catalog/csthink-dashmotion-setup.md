---
title: "Dashmotion - Animated Technical Diagrams Setup"
description: "csthink/dashmotion: 0.3K combined installs across 1 listing; animated technical diagrams from plain English or Mermaid as self-contained HTML/SVG."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/csthink-dashmotion-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "diagrams", "mermaid", "visualization"]
---

# Dashmotion - Setup Guide

**Source:** [csthink/dashmotion](https://www.skills.sh/csthink/dashmotion) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 217 stars, MIT license, `main` branch, last pushed 2026-06-16, one skill under `skills/dashmotion/SKILL.md` with references, resources and scripts, 57 files.
**Category:** Technical diagrams / animated flowcharts and architecture (self-contained HTML/SVG)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

Dashmotion (csthink/dashmotion) turns a plain-English description or a Mermaid source into an animated technical diagram as a single self-contained HTML/SVG file. Dashed connectors stream in the direction of execution and light dots travel through the system like requests in flight, matching the style seen on modern infrastructure landing pages.

The implementation is dependency-free: a `stroke-dashoffset` offset animation plus `animateMotion` paths, no libraries, no GIF rendering. Two modes cover the range: Flow for workflows, pipelines and state machines, and Architecture for systems and topology with semantic colors, boundaries, a legend and animated request journeys.

## Installation

Install with the skills CLI (requires a Claude plan that includes skills):

```bash
npx skills add csthink/dashmotion -a claude-code -g
```

The `-a claude-code` flag writes a plain copy into `~/.claude/skills/`, which Claude Code lists and updates cleanly; the bare command makes a symlink instead, and Claude Code's symlink handling is rough. For claude.ai, download `dashmotion.zip` from the Releases page and upload it under Settings, Capabilities, Skills. Update an installed copy with `npx skills update dashmotion -g -y`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| dashmotion | 262 | Create dark-themed animated technical diagrams as self-contained HTML+SVG, in flow or architecture mode. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A Hermes agent that explains a system or a pipeline usually stops at a static Mermaid block. Dashmotion turns the same source into a moving diagram, which is what actually reads well on a landing page, README or demo, and it does so without introducing a GIF or a design tool into the workflow.

The output is the practical win: one vector HTML file a few KB in size that loops forever and opens in any browser, instead of a multi-MB fixed-resolution GIF. Because the source is text, the diagram stays editable, so a follow-up such as "make the auth path stand out" or "split the workers into a second diagram" refines the same artifact in plain language.

For agents that already produce Mermaid, the conversion path is direct: topology and labels are preserved exactly, while layout and colors are recomputed, so existing diagram sources become animated without redrawing.

## Usage

| You say | What happens |
|---|---|
| "Draw a simple 3-step login flow" | Produces a flow-mode diagram with connectors streaming from start to end. |
| "Visualize our CI/CD pipeline" | Produces a flow diagram with branches, merges and the moving execution path. |
| "Draw our K8s platform and animate the request path" | Produces an architecture diagram with a dot hopping gateway to service to database. |
| "Animate this mermaid diagram" | Converts the Mermaid source into a moving diagram, preserving topology and labels. |
| "Put Redis next to Postgres" | Refines the existing diagram in plain language without redrawing. |
| "Export this as a GIF" | Routes to a timecut or screen-record step, since the native output is SVG/CSS. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/csthink/dashmotion/main/skills/dashmotion/SKILL.md | head -12
```

The skill's version lives in its SKILL.md frontmatter; compare it against the latest release with `grep '^version:' ~/.claude/skills/dashmotion/SKILL.md`. The bundled eval includes `eval/check_diagram.py` and `eval/check_fidelity.py` if you want to score generated output.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| dashmotion | Pass | Pass | Pass |

The sample covers the single indexed listing, with 3 Pass, 0 Warn and 0 Fail. The skill is a prompt plus a couple of Python layout and check scripts with no bundled runtime dependencies, which matches the clean verdict, but re-check the page before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 262 combined installs across 1 indexed listing; 217 GitHub stars; MIT; last pushed 2026-06-16. Counts drift over time.
- Requires a Claude plan that includes skills; the claude.ai path is a zip upload with no in-place update.
- Only Mermaid flowchart, graph and stateDiagram-v2 sources are supported; sequence, class, ER and gantt are declined rather than lossily converted.
- Layout is recomputed top-down, so left-to-right Mermaid sources are re-laid out even though structure is preserved.

## Related

- [Fireworks Tech Graph - Technical Diagram Generation Skill](/hermes/skills/catalog/fireworks-tech-graph-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [Diagram Design - Editorial HTML and SVG Diagrams](/hermes/skills/catalog/diagram-design-setup)
- [Floorplan Skill - Codebase Map Setup](/hermes/skills/catalog/haydenschmitty-floorplan-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Always pass `-a claude-code` (and prefer a copy over a symlink) so the skill lists in `/skills` and updates cleanly.
- Point the skill at a design doc or a Mermaid block instead of spelling out every node by hand.
- Use a SessionStart hook to run `npx skills update dashmotion -g -y` and stay on the latest tag automatically.
- Choose flow mode for processes and state machines, architecture mode for systems and topology, and say so in plain language to steer it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
