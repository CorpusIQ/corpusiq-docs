---
title: "Design Plugin - Rapid UI Iteration Lab Setup"
description: "0xdesign/design-plugin: 2.2K combined installs. A Claude Code plugin that generates five UI variations, collects feedback, and produces a design plan."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/design-plugin-skills-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "ui design", "claude code", "design iteration"]
---

# Design Plugin - Setup Guide

**Source:** [0xdesign/design-plugin](https://www.skills.sh/0xdesign/design-plugin) via skills.sh - 2.2K combined installs across 1 indexed listing; first seen 2026-11-29 (Nov 29 evening sweep)

**GitHub:** [0xdesign/design-plugin](https://github.com/0xdesign/design-plugin) - 788 stars, no LICENSE file, branch main, last pushed 2026-09-17; a Claude Code plugin with a single design-lab skill under design-and-refine/skills/, a DESIGN_PRINCIPLES.md reference, templates, a feedback overlay, and two commands.

**Category:** Design - a Claude Code plugin for rapid UI iteration and feedback

**Quality Tier:** 🟢 Green - the one sampled listing passes all three auditors

The repository ships Design and Refine, a Claude Code plugin built around one skill, design-lab. It runs a design interview, generates five distinct UI variations in a temporary lab, shows them side by side in the browser, collects feedback through a Figma-style overlay, and synthesizes a refined version before writing a DESIGN_PLAN.md implementation plan. The README states the license as MIT, but the tree carries no LICENSE file and GitHub reports no license.

## Installation

In Claude Code, add the marketplace and install the plugin:

```bash
/plugin marketplace add 0xdesign/design-plugin
/plugin install design-and-refine@design-plugins
```

The plugin is then available in any project.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| design-lab | 2,211 | Run design interviews, generate five distinct UI variations in a temporary lab, collect feedback, and produce implementation plans. |

Every indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Design and Refine is a worked example of turning iteration into a tool rather than a conversation. The core loop of interview, generate five variations, compare, collect structured feedback, and synthesize is a recipe any frontend agent can adopt, and the feedback overlay returns element selectors so the model knows exactly which part each comment targets. The plugin also infers your existing design system from Tailwind config, CSS variables, or component library, so variations stay on-brand instead of starting from a blank slate. The clean handoff to a DESIGN_PLAN.md with implementation steps, component API, accessibility checklist, and testing guidance is a strong pattern for leaving a design task in a buildable state.

## Usage

| You say | What happens |
|---|---|
| "/design-and-refine:start" | Detects the framework and styling system, interviews you, then generates five distinct variations. |
| "/design-and-refine:start ProfileCard" | Starts the lab targeting a specific component. |
| "I like variant B's layout and A's density" | Synthesizes a refined version from your feedback. |
| "/design-and-refine:cleanup" | Removes any leftover temporary files manually. |

Keep your dev server running in another terminal; the plugin serves the comparison view at /__design_lab on your dev port but does not start the server itself.

## Verification

Review the plugin manifest and the design-lab skill before installing:

```bash
curl -sL https://raw.githubusercontent.com/0xdesign/design-plugin/main/README.md
curl -sL https://raw.githubusercontent.com/0xdesign/design-plugin/main/design-and-refine/skills/design-lab/SKILL.md
curl -sL https://raw.githubusercontent.com/0xdesign/design-plugin/main/.claude-plugin/marketplace.json
```

The tree holds 18 files: the skill, its DESIGN_PRINCIPLES.md reference, three templates, a five-file feedback overlay, two commands, and two hook and plugin manifests.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| design-lab | Pass | Pass | Pass |

The single sampled listing passes all three auditors, which is why the tier above is Green. That verdict does not cover the missing license: the README says MIT, but no LICENSE file is present in the tree and GitHub reports no license, so reuse terms are undefined.

## Limitations

- Snapshot data, verified 2026-11-29: 2,211 combined installs across 1 indexed listing; 788 GitHub stars; no LICENSE file; last pushed 2026-09-17. Counts drift over time.
- The README states MIT, but the tree carries no LICENSE file and GitHub reports no license, so the actual reuse terms are undefined.
- The plugin targets Claude Code only; the marketplace and slash-command install path does not transfer to other agent runtimes.
- During a session the plugin creates temporary files (.claude-design/ and a /__design_lab route) that are removed on finalize or abort, but an interrupted session can leave them behind.
- With a single skill and one listing, the ecosystem is thin; the value is concentrated in the design-lab workflow itself.

## Related

- [Interface Design Skill - Non-Templated Product UI Setup](/hermes/skills/catalog/interface-design-skill-setup)
- [UX Pilot Frontend Design Skill - Design UI Before Code](/hermes/skills/catalog/uxpilot-frontend-design-setup)
- [UI Designer Skill - Ship-Ready Frontend Interfaces Setup](/hermes/skills/catalog/ui-designer-skill-setup)
- [impeccable-design-polish - Post-Generation Design Polish](/hermes/skills/catalog/impeccable-design-polish-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run the interview honestly; the more specific you are about pain points, users, and inspiration, the more distinct the five variations.
- Reference products you admire (for example "Linear's density") to give the generator concrete direction.
- Do not settle on round one; the synthesis step is where the refined version emerges from what you liked in each variant.
- Check DESIGN_PLAN.md after finalizing; it holds the implementation steps, component API, and accessibility checklist.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
