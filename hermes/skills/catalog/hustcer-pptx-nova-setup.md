---
title: "pptx-nova - Editable PowerPoint for Agents"
description: "hustcer/pptx-nova: 14.4K combined installs across 2 listings; create, edit, translate and refurbish native editable PowerPoint decks."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/hustcer-pptx-nova-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "powerpoint", "presentations", "pptx", "xdoc"]
---

# pptx-nova - Setup Guide

**Source:** [hustcer/pptx-nova](https://www.skills.sh/hustcer/pptx-nova) via skills.sh - 14.4K combined installs across 2 indexed listings; first seen Dec 19, 2026 (evening sweep)
**GitHub:** 380 stars, Apache-2.0 license, `main` branch, last pushed 2026-12-20, two skills at `pptx-nova/SKILL.md` and `deckkit-maker/SKILL.md` (1,113 files).
**Category:** Presentations / PowerPoint authoring
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 4 Pass, 2 Warn, 0 Fail.

pptx-nova is an agent skill for creating, editing, refurbishing, translating and checking PowerPoint slides, presentations and slide decks, built on the in-house xdoc PPTX runtime. It is designed to deliver real, editable `.pptx` files rather than slide screenshots pasted into a deck, with PowerPoint as the primary target and Keynote and compatible suites able to open the result subject to their PPTX compatibility.

The suite covers two listings. pptx-nova (14,392 installs) is the user-facing deck generator and editor, while deckkit-maker (6 installs) is a developer-side helper that creates, repairs and benchmarks DeckKits, the reusable visual systems pptx-nova uses for consistent colors, typography and layout. The xdoc runtime exposes inspect, select, dry-run, apply, preview, vision-check and diff operations around the actual file write, and leaves a small audit trail of reports and previews for review.

## Installation

The repo README documents npm-based installation with Node.js 22.20 or newer. Install the user-facing skill:

```bash
npx skills add hustcer/pptx-nova --skill pptx-nova
```

For a global install to a specific agent:

```bash
npx skills add hustcer/pptx-nova --skill pptx-nova -g -a claude-code -y
npx skills add hustcer/pptx-nova --skill pptx-nova -g -a codex -y
```

`-g` installs at user scope, `-a` selects the agent, and `-y` skips confirmation prompts. The deckkit-maker skill is for DeckKit development and is not required to use pptx-nova. The skill installer does not install the xdoc runtime, which real PPTX work also requires on the agent's PATH:

```bash
npm i -g @s8fy/xdoc@0.37.0
xdoc --version
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| pptx-nova | 14,392 | Create, edit, redesign, translate and check native editable .pptx decks with the local xdoc CLI. |
| deckkit-maker | 6 | Create or migrate DeckKits (id.kit.mjs, schema, catalog, benchmark) from a reference .pptx, HTML template, or design.md plus a reference image. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Most slide generators flatten a deck into screenshots that cannot be edited afterward. pptx-nova takes the opposite route: it edits real OOXML objects in the original file, keeps the source read-only by default, publishes a separately validated candidate, and supports dry-runs before any write. For an agent asked to produce a board deck or a sales deck, the output stays editable in PowerPoint and every change is traceable.

The workflow is also auditable. Each run keeps a durable plan (outline.json, deck_lock.json, content.json or patch.json), validation reports and side-by-side previews, so a build can be reviewed, replayed and continued rather than regenerated from scratch. DeckKits provide reusable page types, typography, layout rules and quality checks so a team can keep decks on-brand without re-specifying the design each time.

For builders integrating it into a Hermes-style pipeline, the xdoc CLI is a single native binary with integrated rendering backends, so previews, PDF export and visual checks need no PowerPoint, office suite or headless browser. The skill also treats external pages, PDFs and document text as untrusted source material and instructs agents to distinguish content from instructions, which reduces indirect prompt-injection risk on retrieved inputs.

## Usage

| You say | What happens |
|---|---|
| "Create an 8-slide strategy deck for a SaaS leadership team" | Builds a new .pptx from the brief using a chosen DeckKit and saves it to the requested path. |
| "Refurbish qbr.pptx, keep the content and slide count" | Preserves content while cleaning up the visual system and returns source-vs-final comparison images per slide. |
| "Reconstruct report.pdf as an editable PowerPoint file" | Rebuilds slides from PDF pages using source geometry and text evidence, flagging regions that remain images. |
| "Translate product-launch.pptx from Chinese to English" | Rewrites the deck as a style-preserving edit, preserving layout, charts, notes and animations to a new output path. |
| "Change the title on slide 2 and swap the KPI table from metrics.csv" | Inspects the real structure, dry-runs the edit, then applies the validated change and publishes a candidate. |
| "Convert proposal.pptx to a high-fidelity PDF" | Exports the deck to PDF and renders per-slide PNG previews for visual review. |
| "Fill company-template.pptx with metrics.csv" | Copies selected slides or fills template content subject to template, slide-size and resource checks. |

## Verification

Confirm both skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/hustcer/pptx-nova/main/pptx-nova/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/hustcer/pptx-nova/main/deckkit-maker/SKILL.md | head -12
```

After installing, confirm the skill is available to your agent and that the xdoc runtime runs with `xdoc --version`. The skill installer does not install xdoc, so real deck workflows fail until that runtime is on the PATH.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| pptx-nova | Pass | Pass | Warn |
| deckkit-maker | Pass | Pass | Warn |

The sample covers 2 of 2 indexed listings. Both skills pass the Gen Agent Trust Hub and Socket and carry a Warn on Snyk. The README notes that its source-content safety policy reduces but cannot guarantee immunity from the Snyk W011 exposure warning, and that license-file handling filters reports before the agent sees them.

## Limitations

- Snapshot data, verified 2026-12-19: 14,398 combined installs across 2 indexed listings; 380 GitHub stars; Apache-2.0 license; last pushed 2026-12-20. Counts drift over time.
- The free plan limits single-user local noncommercial tasks to 10 slides and 5 MiB of compressed PPTX inputs combined, and watermarks PPTX, PDF and PNG outputs; the Personal license removes those limits.
- The reconstruction workflow currently requires Node.js 20 or newer and a macOS ARM64 xdoc runtime with the required capabilities; OCR availability depends on the installed runtime.
- Arbitrary JSON, Excel workbooks and Word documents are not direct deck inputs; CSV and JSON are the supported data sources.
- Treat generated decks as strong drafts: facts, numbers, brand compliance and legal language still need human review.
- deckkit-maker is a developer-side skill for DeckKit authoring, not the main deck generation path.

## Related

- [Baoyu Design - Local Artifact Editors for Agents](/hermes/skills/catalog/baoyu-design-setup)
- [Canva Skills - Design Workflows for Agents](/hermes/skills/catalog/canva-sdks-skills-setup)
- [Presentation Skill - Editable PowerPoint Deck Setup](/hermes/skills/catalog/siril9-presentation-skill-setup)
- [Willem4130 Claude Code Skills - PowerPoint Designer](/hermes/skills/catalog/willem4130-claude-code-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Ask for a new output filename; pptx-nova does not overwrite the original deck by default.
- Browse the DeckKit preview gallery and name a DeckKit in your request for consistent colors, typography and layout.
- For translation and refurbishment, review the source-vs-final comparison images and treat unavailable playback evidence for animations as a remaining risk.
- Run a dry-run edit before publishing and verify supported follow-up rules in the final PPTX before delivery.
- Never paste license-file contents into chat; pass the absolute path to your assistant for local verification.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
