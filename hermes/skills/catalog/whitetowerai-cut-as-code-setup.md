---
title: "Cut as Code - Agentic Video Editing Skills Setup"
description: "whitetowerai/cut-as-code: 1.8K combined installs across 11 listings; open-source agentic video editing skills, an AI alternative to Opus Clip."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/whitetowerai-cut-as-code-setup/"
robots: "index,follow"
last_updated: "2026-12-27"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "captions", "motion graphics"]
---

# Cut as Code - Setup Guide

**Source:** [whitetowerai/cut-as-code](https://www.skills.sh/whitetowerai/cut-as-code) via skills.sh - 1.8K combined installs across 11 indexed listings; first seen Dec 27, 2026 (morning sweep)
**GitHub:** 64 stars, MIT license, `main` branch, last pushed 2026-11-05, one skill per `skills/<name>/SKILL.md` folder with scripts, recipes and review assets, 27,556 files.
**Category:** Agentic video editing (cut, color grade, captions, B-roll, motion graphics, shorts)
**Quality Tier:** 🟡 Yellow. 11 of 11 sampled skills, 3 scanners each: 30 Pass, 3 Warn, 0 Fail.

cut-as-code turns video editing into an inspectable, code-driven workflow for Claude Code, Codex and OpenClaw. The agent proposes and records editing decisions as readable files, you review them in browser pages and template galleries, approve the work, and then render the final videos locally, free and open source, with nothing uploaded to a cloud service.

The suite is positioned as an AI alternative to Opus Clip and CapCut: cut, color grade, B-roll, captions, content cards, motion graphics and vertical shorts each ship as a self-contained skill that shares state through a Project Protocol V1 project manifest and timeline.

## Installation

Install every skill with the skills CLI, or individual skills from ClawHub:

```bash
npx skills add WhiteTowerAI/cut-as-code
```

```bash
npm install -g clawhub
clawhub install @whitetowerai/<skill-name>
```

Run /video-understand first: it is a prerequisite for /video-cut, /video-to-shorts, /video-add-captions and /video-add-content-cards. B-roll pulls stock footage from Pexels, so put a PEXELS_API_KEY in skills/video-add-b-roll/.env.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| video-color-grade | 227 | Assess footage and generate named looks, then bake or apply a portable LUT for color, white-balance or Log conversion. |
| video-understand | 202 | Probe media into a word-level transcript and reusable metadata, the prerequisite for the other editing skills. |
| video-cut | 188 | Turn one unedited video into a compact first cut with reviewed keep and drop decisions and a canonical timeline. |
| video-to-shorts | 186 | Find and extract approved horizontal shorts, then optionally create reviewed 9:16 vertical deliveries. |
| cut-as-code | 171 | Start or resume a Project Protocol V1 project and route each editing request to the right skill. |
| video-add-captions | 168 | Render preset-driven, word-timed captions with optional karaoke highlighting. |
| video-add-b-roll | 167 | Add transcript-timed visual cutaways from your own footage or Pexels, with reviewed candidates and recorded provenance. |
| video-edit-compare | 166 | Compare the original source with the final delivery side by side on the source clock. |
| video-add-content-cards | 165 | Add transcript-timed titles, lower thirds, stats, quotes and calls to action as HyperFrames graphics. |
| video-add-motion-graphics | 133 | Adapt local animation recipes into reviewed overlays or full-frame timeline inserts rendered with HyperFrames. |
| video-rough-cut | 1 | Turn one unedited video into a compact first cut; an earlier name for video-cut, with no current directory. |

No indexed listings fall below the threshold; all 11 appear above.

## Why This Matters for Hermes Agents

Video editing is a long chain of small, reviewable decisions, and agents handle that shape well when the decisions are persisted as files instead of held in a transcript. cut-as-code makes every cut, grade and overlay a recorded artifact, so a Hermes agent can propose a candidate, show it for approval, and only then render, keeping the workflow inspectable and reversible.

The prerequisite chain matters for builders wiring these skills together: video-understand produces the shared transcript and metadata that the cut, shorts, captions and content-card skills all read, so running it first avoids each skill re-deriving its own understanding. That is the same dependency discipline a multi-step agent pipeline needs.

Because rendering is local and open source, the suite fits a headless agent workflow with no per-generation cost and no footage leaving the machine, which is a meaningful difference from cloud clip tools.

## Usage

| You say | What happens |
|---|---|
| "Cut this hour-long talk into a tight edit" | Loads video-cut and produces reviewed keep and drop decisions plus a compact first cut. |
| "Make shorts from this video for TikTok" | Loads video-to-shorts and extracts horizontal shorts, then reframes them to 9:16. |
| "Add captions to this interview" | Loads video-add-captions and renders word-timed captions with a chosen preset style. |
| "Grade this footage" | Loads video-color-grade and generates candidate looks, then bakes a portable LUT. |
| "Compare my final cut to the original" | Loads video-edit-compare and reviews the delivery against the source clock. |
| "Add B-roll over this talking head" | Loads video-add-b-roll and proposes transcript-timed cutaways for approval. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/whitetowerai/cut-as-code/main/skills/video-cut/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/whitetowerai/cut-as-code/main/skills/video-understand/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-27) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| video-color-grade | Pass | Pass | Pass |
| video-understand | Warn | Pass | Pass |
| video-cut | Pass | Pass | Pass |
| video-to-shorts | Pass | Pass | Pass |
| cut-as-code | Pass | Pass | Pass |
| video-add-captions | Pass | Warn | Pass |
| video-add-b-roll | Pass | Pass | Warn |
| video-edit-compare | Pass | Pass | Pass |
| video-add-content-cards | Pass | Pass | Pass |
| video-add-motion-graphics | Pass | Pass | Pass |
| video-rough-cut | Pass | Pass | Pass |

The sample covers all 11 indexed listings, with 30 Pass, 3 Warn and no Fail across the three scanners. The three Warn cells land on video-understand (Gen Agent Trust Hub), video-add-captions (Socket) and video-add-b-roll (Snyk).

## Limitations

- Snapshot data, verified 2026-12-27: 1,774 combined installs across 11 indexed listings; 64 GitHub stars; MIT; last pushed 2026-11-05. Counts drift over time.
- video-rough-cut carries 1 install but has no counterpart in the current tree; its SKILL.md matches video-cut, indicating a rename.
- video-add-b-roll needs a Pexels API key for stock footage.
- The skills share state through the Project Protocol V1 manifest and timeline, so they expect the bundled project layout rather than an arbitrary folder.
- Rendering and preview are local, but the Editor Hub and browser review pages add moving parts to a headless agent workflow.

## Related

- [Vidmoat Skills - Video Editing Craft Suite Setup](/hermes/skills/catalog/vidmoat-skills-setup)
- [Tella Agent Skills - Video Editing Suite Setup](/hermes/skills/catalog/tellahq-skills-setup)
- [CapCut CLI - Agent-Driven Video Editing Setup](/hermes/skills/catalog/capcut-cli-setup)
- [FFmpeg Skill - Local Video Editing for Agents Setup](/hermes/skills/catalog/ffmpeg-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run /video-understand before any edit skill so the transcript and timeline are shared, not re-derived.
- Review the browser preview pages and approve candidates before rendering the final delivery.
- Keep the Pexels key scoped to B-roll only; the other skills render locally with no key.
- Approve candidate looks (color grades, content cards, motion graphics) before baking them in.
- Close projects in the Editor Hub to release the runtime instead of relying on tab or session cleanup.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
