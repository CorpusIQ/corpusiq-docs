---
title: "Mindmap PPT - Mind Map to Slide Deck Setup"
description: "agegr/mindmap-ppt: 0.2K combined installs across 1 listing; turns a document into a playable mind-map PPT with GPT Image 2 node illustrations."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/agegr-mindmap-ppt-setup/"
robots: "index,follow"
last_updated: "2026-12-24"
tags: ["hermes skill", "agent skill", "skill setup", "presentation", "mind map", "slides"]
---

# Mindmap PPT - Setup Guide

**Source:** [agegr/mindmap-ppt](https://www.skills.sh/agegr/mindmap-ppt) via skills.sh - 0.2K combined installs across 1 indexed listing; first seen Dec 24, 2026 (evening sweep)
**GitHub:** 200 stars, no LICENSE file, `main` branch, last pushed 2026-05-15, one skill under `skills/mindmap-ppt-builder/` with a references/ format doc, 18 files.
**Category:** Presentation generation (mind-map to playable PPT deck)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

agegr/mindmap-ppt turns a written source (article, report, speech, proposal or notes) into a playable mind-map presentation. An agent builds the project's `project/source.js` Markdown mind-map data, chooses a few high-information nodes for illustrations, generates GPT Image 2 assets in a restrained light style, and validates the result with `npm run check`.

The output is a static site you can step through node by node with arrow keys, scroll or a progress slider, and deploy to GitHub Pages, Netlify or any CDN. The single indexed listing, mindmap-ppt-builder, is the agent skill that drives the whole workflow. The repository README is short and written in Chinese, while the skill's own SKILL.md is English.

## Installation

```bash
npx skills add agegr/mindmap-ppt --skill mindmap-ppt-builder
npx skills add agegr/mindmap-ppt --skill mindmap-ppt-builder --agent codex --global
```

Preview locally with `npm run dev` and open `http://127.0.0.1:5173/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| mindmap-ppt-builder | 213 | Turn a prose draft, article, speech or notes into project/source.js mind-map data, pick nodes for GPT Image 2 illustrations and validate with npm run check. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A mind-map deck is a genuinely useful artifact for turning long-form writing into a talk, and doing it by hand means re-summarizing every section. This skill moves that labor into an agent loop: the document becomes a preorder mind-map with concise two-line nodes, so a Hermes agent can produce a navigable deck without a slide template.

The craft is in the constraints the skill encodes: parent nodes summarize and navigate while children carry evidence, each parent holds at most five children, and images go only on high-information nodes. Those rules are what keep the output readable at thumbnail size instead of a wall of text.

## Usage

| You say | What happens |
|---|---|
| "Turn this report into a mind-map deck" | Reads the source, builds a logic tree and writes project/source.js. |
| "Add illustrations to the key nodes" | Picks 3-8 high-information nodes and generates GPT Image 2 assets in the restrained style. |
| "Preview the deck" | Runs npm run dev and opens the Vite dev server. |
| "Deploy it" | Produces the static site ready for GitHub Pages or any CDN. |

## Verification

Confirm the skill file and README exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/agegr/mindmap-ppt/main/skills/mindmap-ppt-builder/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/agegr/mindmap-ppt/main/README.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-24) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| mindmap-ppt-builder | Pass | Pass | Warn |

The single sampled skill carries 2 Pass and 1 Warn across the three scanners, with the Warn cell on Snyk. Gen Agent Trust Hub and Socket both Pass. The repository carries no LICENSE file.

## Limitations

- Snapshot data, verified 2026-12-24: 213 combined installs across 1 indexed listing; 200 GitHub stars; no LICENSE file; last pushed 2026-05-15. Counts drift over time.
- The repository README is short and in Chinese; the skill's SKILL.md and workflow detail are in English.
- The skill operates only within the current working directory tree and clones the app into ./mindmap-ppt/; it will not search elsewhere for a checkout.
- Output focuses on structure and illustrations rather than precise data charts; the skill prefers diagrammatic illustrations over invented numbers.

## Related

- [Academic PPTX Skill - Communication-First Deck Setup](/hermes/skills/catalog/gabberflast-academic-pptx-skill-setup)
- [PPT Agent Skills - Code-Driven Presentation Generation Setup](/hermes/skills/catalog/sunbigfly-ppt-agent-skills-setup)
- [Stack Diagram - Architecture Diagram Skill Setup](/hermes/skills/catalog/caru-ini-stack-diagram-setup)
- [Visual Style PPT Skill - Image-First Deck Setup](/hermes/skills/catalog/irenerachel-visual-style-ppt-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Feed it the full source document; the skill follows source order and preserves chapter structure for long inputs.
- Ask for the outcome (a deck), not the skill name, so the agent picks mindmap-ppt-builder from its description.
- Review the preview before deploying; deployment is a static site to any CDN.
- Keep generated assets under project/ and let npm run check catch missing @image references.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
