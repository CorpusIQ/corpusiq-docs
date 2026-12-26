---
title: "EdrawMax Diagram Skill - AI Diagram Generation Setup"
description: "wondershare-boop/edrawmax-skills: 0.3K combined installs across 1 listing; generates flowcharts, infographics, Gantt charts and mind maps from text."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/wondershare-boop-edrawmax-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "diagrams", "flowchart", "mind map", "gantt chart"]
---

# EdrawMax Diagram Skill - Setup Guide

**Source:** [wondershare-boop/edrawmax-skills](https://www.skills.sh/wondershare-boop/edrawmax-skills) via skills.sh - 0.3K combined installs across 1 indexed listing; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 15 stars, MIT license, `main` branch, last pushed 2026-03-13, one skill under `skills/edrawmax-diagram/SKILL.md` with a download script and an API reference, 8 files.
**Category:** Diagram generation from natural language (flowcharts, infographics, Gantt charts, mind maps)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

wondershare-boop/edrawmax-skills ships a single skill, edrawmax-diagram, that turns natural-language descriptions into rendered diagrams using the EdrawMax AI APIs. It supports four diagram types: flowchart, infographic, Gantt chart and mind map, and returns PNG and SVG images plus editable source code.

Each generation returns downloadable image URLs and source (Mermaid for flowcharts, a proprietary DSL for the others), with a bundled script that saves the images locally. The skill generates in 12 languages. The repo is published under MIT, though the README header and copyright block describe the skill as proprietary to Wondershare EdrawMax.

## Installation

Install with the skills CLI using the repo URL:

```bash
npx skills add https://github.com/wondershare-boop/edrawmax-skills
```

Generation calls the EdrawMax AI API at `https://api.edrawmax.cn/api/ai`. After a successful call the skill runs `python skills/edrawmax-diagram/scripts/download_diagram.py --png-url <url> --svg-url <url>` to save the images to `./edrawmax_output/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| edrawmax-diagram | 309 | Generate flowcharts, infographics, Gantt charts and mind maps from a natural-language prompt via the EdrawMax AI API, returning PNG, SVG and source. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Diagrams are a recurring agent need in docs, planning and status reports, and hand-drawing them is slow. This skill collapses a text description straight into a rendered PNG plus SVG and editable source, so an agent can produce a flowchart or Gantt chart without touching a diagramming tool. The editable source matters: flowcharts return Mermaid code that can be versioned and regenerated later. Multi-language generation covers 12 languages, which helps when diagrams target a localized audience. The trade-off is that generation runs against a third-party API, so prompts leave the local machine.

## Usage

| You say | What happens |
|---|---|
| "Generate a flowchart for the registration process" | Loads edrawmax-diagram and calls the flowchart endpoint, returning PNG and SVG. |
| "Create a mind map of machine learning concepts" | Loads the skill and generates a mind map from the description. |
| "Draw a Gantt chart for a three-month launch" | Generates a Gantt chart with the timeline described in the prompt. |
| "Make an infographic about AI market trends" | Generates an infographic and returns the image plus source code. |
| "Generate it in Japanese" | Sets the language code and renders the diagram in that language. |
| "Save the diagram to my project folder" | Runs the download script with an output directory to save the files locally. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/wondershare-boop/edrawmax-skills/main/skills/edrawmax-diagram/SKILL.md | head -5
```

After installing, check the skill is present in the agent's skills directory and read the SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| edrawmax-diagram | Pass | Pass | Pass |

The single sampled listing scores 3 Pass across all three scanners. Note that generation sends each prompt to the EdrawMax AI API over HTTPS, so keep sensitive or personally identifiable information out of diagram descriptions.

## Limitations

- Snapshot data, verified 2026-12-25: 309 combined installs across 1 indexed listing; 15 GitHub stars; MIT; last pushed 2026-03-13. Counts drift over time.
- License is ambiguous: repo metadata lists MIT, but the README header and copyright block describe the skill as proprietary to Wondershare EdrawMax.
- Generation runs against a third-party API at api.edrawmax.cn, so prompts leave the local machine and diagrams depend on the service staying available.
- Infographic, Gantt and mind map outputs return a proprietary DSL rather than Mermaid, which limits downstream editing outside EdrawMax.

## Related

- [KV0906 CC Skills - Design and Diagram Agent Suite Setup](/hermes/skills/catalog/kv0906-cc-skills-setup)
- [Awesome Claude Code Toolkit - Setup Guide](/hermes/skills/catalog/awesome-claude-code-toolkit-setup)
- [AWS Architecture Diagram Skill - Draw.io Diagram Setup](/hermes/skills/catalog/aws-architecture-diagram-skill-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer flowcharts when you want editable Mermaid source to version and regenerate later.
- Keep prompts free of PII since they are sent to the EdrawMax AI API.
- Set the output directory on the download script to keep generated images out of the repo root.
- Ask for a specific language code when the diagram targets a localized audience.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
