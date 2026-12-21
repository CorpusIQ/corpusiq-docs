---
title: "Microsoft ResearchStudio - AI Research Copilot Setup"
description: "microsoft/researchstudio: 0.8K combined installs across 9 listings; turn a research direction into a paper, poster, video and blog."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/microsoft-researchstudio-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "research", "academic publishing", "paper"]
---

# Microsoft ResearchStudio - Setup Guide

**Source:** [microsoft/researchstudio](https://www.skills.sh/microsoft/researchstudio) via skills.sh - 0.8K combined installs across 9 indexed listings; first seen Dec 20, 2026 (evening sweep)
**GitHub:** 4,051 stars, MIT license, `main` branch, last pushed 2026-12-05, skills under `ResearchStudio-Idea/skills/<name>/SKILL.md` and `ResearchStudio-Reel/skills/<name>/SKILL.md` (348 files).
**Category:** Research / academic publishing
**Quality Tier:** 🟡 Yellow. 9 of 9 sampled skills, 3 scanners each: 20 Pass, 7 Warn, 0 Fail.

Microsoft's ResearchStudio bills itself as "our AI co-author, from research problem to final publication." It is a collection of skills covering the entire research lifecycle, split into two halves: ResearchStudio-Idea turns an under-specified research direction into a reviewer-defensible, implementable idea grounded in an empirical taxonomy induced from ICLR, ICML and NeurIPS submissions, and ResearchStudio-Reel turns a finished paper into the artifacts a publication needs.

The skills run on Claude Code, Codex, QwenPaw and Qoder. The pre-paper skills (idea-spark, paper-search, scoop-check, idea-quality) generate and validate ideas; the post-paper skills (paper2assets through paper2poster, html2pptx, paper2video, paper2blog and paper2reel) produce a poster, a narrated video, a bilingual blog post and an interactive reel viewer.

## Installation

Create an isolated environment first, then install via clone or the interactive npx installer. With uv:

```bash
uv venv --python 3.10
source .venv/bin/activate
```

Then clone and run the installer (sets up dependencies, installs the skills from the local clone and scaffolds `.env`):

```bash
git clone https://github.com/microsoft/ResearchStudio.git && cd ResearchStudio
bash install.sh
```

Or use the interactive npx installer, which lets you pick plugins and enter API keys:

```bash
npx github:microsoft/ResearchStudio
```

The README carries no `npx skills add` line; the skills.sh listing command is:

```bash
npx skills add microsoft/researchstudio
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| idea-spark | 138 | Generate one reviewer-defensible, implementable research idea with a method and falsification plan. |
| paper-search | 125 | Search papers across arXiv, DBLP, OpenAlex, OpenReview, Semantic Scholar and Crossref. |
| scoop-check | 114 | Check whether a proposed novelty overlaps with existing published work. |
| paper2poster | 80 | Render a paper spec into a single-page HTML academic poster, then PDF and PNG. |
| html2pptx | 79 | Convert a rendered HTML poster into an editable native PowerPoint .pptx. |
| idea-quality | 75 | Score the quality of a research idea on a 0 to 100 scale with cited evidence. |
| paper2video | 66 | Turn a paper into a narrated MP4 video by delegating to ppt-master and pptx2video. |
| paper2blog | 62 | Transform a paper into a bilingual editorial package (Chinese WeChat and English blog .docx). |
| paper2reel | 61 | Build an interactive HTML viewer aligning poster output with slide and video deck frames. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

Research work is a chain of lossy handoffs: idea, literature check, novelty check, paper, poster, talk, blog. ResearchStudio packages each handoff as a skill so an agent can move a project through the whole pipeline without reconstructing the format of each artifact from memory.

The idea skills are the notable part. idea-spark produces a single implementable idea with a concrete method and a falsification plan, paper-search pulls related work from six sources concurrently, and scoop-check turns a novelty claim into either prior work that covers it or a defensible "delta" statement. That trio front-loads the review process before any paper is written.

The post-paper skills deliver real files: html2pptx builds an editable PowerPoint from a rendered HTML poster with native shapes rather than a PNG-in-slide, and paper2video hands off slide authoring and rendering to two dedicated child skills so the delivered deck and video never disagree.

## Usage

| You say | What happens |
|---|---|
| "Give me a research idea on test-time compute" | Loads idea-spark and produces one idea with a method and falsification plan. |
| "Find papers on graph transformers from 2024 to 2026" | Loads paper-search and queries six sources concurrently. |
| "Check if my idea about sparse attention is novel" | Loads scoop-check and returns prior work or a defensible delta statement. |
| "Rate these two idea write-ups" | Loads idea-quality and returns a blind head-to-head comparison with cited evidence. |
| "Turn this paper into a poster" | Loads paper2poster and renders an HTML poster, then exports PDF and PNG. |
| "Make an editable PowerPoint from this poster HTML" | Loads html2pptx and converts the DOM into native shapes and editable text. |

## Verification

Confirm the idea and paper-search skills exist on the `main` branch before installing. The tree uses underscores where the indexed listing names use hyphens:

```bash
curl -fsSL https://raw.githubusercontent.com/microsoft/researchstudio/main/ResearchStudio-Idea/skills/idea_spark/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/microsoft/researchstudio/main/ResearchStudio-Idea/skills/paper_search/SKILL.md | head -8
```

After installing, run `bash install.sh` and confirm it scaffolds `.env` and registers the skills for your agent.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| idea-spark | Pass | Warn | Warn |
| paper-search | Pass | Pass | Warn |
| scoop-check | Pass | Pass | Warn |
| paper2poster | Pass | Pass | Pass |
| html2pptx | Pass | Warn | Warn |
| idea-quality | Pass | Pass | Pass |
| paper2video | Pass | Pass | Pass |
| paper2blog | Pass | Pass | Warn |
| paper2reel | Pass | Pass | Pass |

The sample covers 9 of 9 indexed listings. Every skill passes the Gen Agent Trust Hub; on Socket, seven pass and two warn (idea-spark, html2pptx), and on Snyk, four pass and five warn. No Fail verdicts are recorded for this sample.

## Limitations

- Snapshot data, verified 2026-12-20: 800 combined installs across 9 indexed listings; 4,051 GitHub stars; MIT license; last pushed 2026-12-05. Counts drift over time.
- Indexed listing names use hyphens (idea-spark, paper-search, scoop-check) while the tree directories use underscores (idea_spark, paper_search, scoop_check); the tree is the source of truth for raw paths.
- Several skills call external APIs and scripts (paper search hits arXiv, Crossref, DBLP, OpenAlex, OpenReview and Semantic Scholar) and need API keys via `.env`; the interactive installer prompts for them.
- The pipeline skills chain (paper2assets, paper2poster, html2pptx; and paper2video into ppt-master and pptx2video), so the upstream skills must be installed for the downstream ones to run.
- ResearchStudio is an active project; the model versions and tooling it targets change between releases, so pin a release rather than running from HEAD.

## Related

- [ARIS Skills - Autonomous ML Research Setup](/hermes/skills/catalog/auto-claude-code-research-in-sleep-setup)
- [CCFA Skills - Academic Paper and Research Suite](/hermes/skills/catalog/ccfa-skills-setup)
- [HKUSTDial Supervisor Skills - Setup Guide](/hermes/skills/catalog/hkustdial-supervisor-skills-setup)
- [Ketch - Stateless Web Research CLI Setup](/hermes/skills/catalog/1broseidon-ketch-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Create the isolated environment first (conda or uv); the installer assumes a clean Python 3.10+ baseline.
- Use the interactive `npx github:microsoft/ResearchStudio` path when you want to pick plugins and enter API keys in one step.
- Run the idea skills in order (idea-spark, paper-search, scoop-check, idea-quality) before drafting, so novelty and quality are settled up front.
- For poster-to-PowerPoint, let html2pptx run its optional vision fidelity auditor; it reports the fidelity gap between the HTML truth and the PPT render.
- Keep the paper2assets output bundle (manifest.json plus an assets folder) when chaining into paper2poster and paper2video.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
