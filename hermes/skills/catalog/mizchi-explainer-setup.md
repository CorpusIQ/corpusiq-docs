---
title: "Explainer - Tool-Checked Explanations and Diagrams Setup"
description: "mizchi/explainer: 5.4K combined installs across 7 listings; skills that write tool-checked explanations, books, diagrams and slides for one reader."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mizchi-explainer-setup/"
robots: "index,follow"
last_updated: "2026-12-23"
tags: ["hermes skill", "agent skill", "skill setup", "technical writing", "diagrams", "slide decks"]
---

# Explainer - Setup Guide

**Source:** [mizchi/explainer](https://www.skills.sh/mizchi/explainer) via skills.sh - 5.4K combined installs across 7 indexed listings; first seen Dec 23, 2026 (evening sweep)
**GitHub:** 477 stars, MIT license, `main` branch, last pushed 2026-12-20, five skills under `skills/<name>/SKILL.md` plus a `.claude-plugin/` marketplace and `.claude/skills/` copies, 442 files.
**Category:** Explaining concepts / diagrams and slide decks (tool-checked writing for one named reader)
**Quality Tier:** 🟠 Orange. 7 of 7 sampled skills, 3 scanners each: 16 Pass, 2 Warn, 3 Fail.

Explainer (mizchi/explainer) turns the job of explaining a concept, pull request, or design into a checked workflow. Its premise is that coding agents now write faster than people can read, so each skill produces material for one named reader, writing only what that reader does not already know and verifying the claims and figures with tools instead of trusting the draft.

The 7 indexed listings split into three writing skills (explainer, explainer-book, first-reader) and two diagram skills (d2-diagram, d2-slides), plus two animation listings (explanatory-animation, explain-with-anim) that were removed in v0.5 and no longer live in the tree. The repository is itself a Claude Code plugin marketplace, and it also installs through the `npx skills` and `apm` CLIs.

## Installation

Install every skill from the skills.sh listing:

```bash
npx skills add mizchi/explainer --skill '*' -a claude-code
```

The repository is also a Claude Code plugin marketplace; one plugin, `explainer`, contains five skills:

```text
/plugin marketplace add mizchi/explainer
/plugin install explainer@explainer
```

Install `explainer`, `explainer-book` and `first-reader` together, because `explainer-book` runs `explainer`'s `verify-doc.mjs` from a sibling directory. The scripts need Node 24+ and the `npm i -D @mizchi/vlmkit marked playwright mermaid` dependencies in the repository that holds the documents; `first-reader` needs only the Python 3 standard library.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| explainer | 1,171 | Write a crash course for one reader, with claims and figures checked by tools. |
| explainer-book | 1,128 | Write a chaptered course with learning objectives, concept order, reading time and exercises checked. |
| first-reader | 1,122 | Run simulated beta readers over a draft and report where reading drops off; it never rewrites. |
| d2-diagram | 1,003 | Draw a D2 architecture or data-model diagram laid out by TALA and held to a fact sheet. |
| d2-slides | 980 | Build a slide deck from one Markdown file with a D2 fence per figure, compiled to HTML. |
| explanatory-animation | 20 | Animation figures with a moving walk; removed in v0.5 and absent from the current tree. |
| explain-with-anim | 20 | Animation figures with a moving walk; removed in v0.5 and absent from the current tree. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

Most agent output is read, not verified. Explainer inverts that: every quoted output is re-run from a checks.json and compared against the text, and every figure is checked against a fact sheet for overlap, clipping and arrow readability. For a Hermes agent producing explanations for reviewers, on-call engineers or PMs, that is the difference between plausible prose and a claim someone can trust.

The single-reader model is the other thing worth copying. A persona file records what one reader already knows and where their understanding is shaky, and the skill writes only the delta. That keeps context small and the explanation on target instead of the usual wall of background the reader would have skipped.

The two diagram skills are directly reusable: d2-diagram renders D2 text in the terminal before anyone opens an image, and d2-slides compiles a Markdown deck to a self-contained HTML file. Both are text-first, so diagrams live in the repo as diffable source rather than binary exports.

## Usage

| You say | What happens |
|---|---|
| "Explain this PR to the on-call engineer" | Loads explainer, builds a reader persona, and writes only the delta with checked claims. |
| "Turn this into a chaptered course" | Loads explainer-book and checks objectives, concept order, reading time and exercises. |
| "Beta-read my draft before I publish" | Loads first-reader and reports where a simulated reader drops off and what sticks. |
| "Draw an architecture diagram as D2" | Loads d2-diagram and renders the layout in the terminal, held to a fact sheet. |
| "Make a slide deck from this outline" | Loads d2-slides and builds an HTML deck from one Markdown file with D2 fences. |
| "Verify the figures in this document" | Runs figure-check.mjs to flag overlap, clipping and arrow readability problems. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mizchi/explainer/main/skills/explainer/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/mizchi/explainer/main/skills/d2-diagram/SKILL.md | head -12
```

After installing, run `npm run verify` in a repository that holds documents to see the checks pass, and read each SKILL.md frontmatter `description` to confirm the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-23) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| explainer | Pass | Warn | Fail |
| explainer-book | Pass | Pass | Pass |
| first-reader | Pass | Pass | Pass |
| d2-diagram | Fail | Pass | Fail |
| d2-slides | Pass | Pass | Pass |
| explanatory-animation | Pass | Pass | Warn |
| explain-with-anim | Pass | Pass | Pass |

The sample covers all 7 indexed listings, with 16 Pass, 2 Warn and 3 Fail across the three scanners. d2-diagram is the only skill flagged by Gen Agent Trust Hub; the three Fail cells are explainer (Snyk), d2-diagram (Gen Agent Trust Hub) and d2-diagram (Snyk). These are prompt-and-script skills rather than shipped dependencies, but re-check the pages before production use.

## Limitations

- Snapshot data, verified 2026-12-23: 5,444 combined installs across 7 indexed listings; 477 GitHub stars; MIT; last pushed 2026-12-20. Counts drift over time.
- explanatory-animation and explain-with-anim carry install counts but were removed in v0.5 and have no counterpart in the current tree.
- first-reader is bundled from Shubhamsaboo/awesome-llm-apps and keeps its Apache-2.0 license (see skills/first-reader/LICENSE and NOTICE).
- The Japanese prose linter yomiyasu is not bundled; install it separately for Japanese documents.
- The scripts need Node 24+ and the vlmkit, marked, playwright and mermaid dependencies in the document repository.

## Related

- [Guizang Material Illustration - Labeled Diagram Skill Setup](/hermes/skills/catalog/op7418-guizang-material-illustration-setup)
- [Explainroo - Local Explainer Video and Demo Setup](/hermes/skills/catalog/vincentsch-explainroo-setup)
- [Explainer Video Skills - Script to Render Setup](/hermes/skills/catalog/explainer-video-skills-setup)
- [Motion Graphics Skills - B-roll and Explainer Video](/hermes/skills/catalog/barty-motion-graphics-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install explainer, explainer-book and first-reader together so the book skill can call the explainer verifier.
- Add the d2 CLI and the lucide and logos icon sets only if you plan to use D2 figures and icons.
- Keep the reader persona in a file and update it as you learn; the persona decides what the skill leaves out.
- Use d2-diagram for a single diagram and d2-slides for a deck; they are not interchangeable.
- Read each SKILL.md frontmatter description before relying on a skill, since the trigger wording is what loads it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
