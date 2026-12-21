---
title: "Timeline Studio - Browser AI Video Editor Skills Setup"
description: "martindelophy/ai-video-editor: 0.2K combined installs across 3 listings; a local-first browser AI video editor with agent skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/martindelophy-ai-video-editor-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "video editing", "webgpu", "ai video", "webmcp"]
---

# Timeline Studio - Setup Guide

**Source:** [martindelophy/ai-video-editor](https://www.skills.sh/martindelophy/ai-video-editor) via skills.sh - 0.2K combined installs across 3 indexed listings; first seen Dec 21, 2026 (morning sweep)
**GitHub:** 1,082 stars, MIT license, `main` branch, last pushed 2026-12-21, two skills under `skills/` plus a browser SKILL.md under `public/.well-known/agent-skills/` (969 files).
**Category:** AI video editing
**Quality Tier:** 🟡 Yellow. 3 of 3 sampled skills, 3 scanners each: 6 Pass, 3 Warn, 0 Fail.

Timeline Studio is a local-first AI video editor that runs in the browser, combining a CapCut-style multi-track timeline with WebGPU AI music and repair, multilingual voiceovers, automatic captions, talking-avatar generation and deterministic offline export. The repository ships an agent skill, edit-timeline-studio, that plans, executes and verifies editable video timelines.

The agent skill inspects media, preserves the editing brief, describes reversible edits with stable clip IDs and timestamps, operates the editor through a browser compatibility path, and validates declarative edit plans. A versioned headless command runner (npm run agent) applies supported operations transactionally and renders a verified MP4. Two smaller skills cover plugin development and the live-browser WebMCP path.

## Installation

Install the main skill through skills.sh (the CLI requires Node.js 22.20.0 or later):

```bash
npx skills add MartinDelophy/ai-video-editor --skill edit-timeline-studio
```

Or with the GitHub CLI:

```bash
gh skill install MartinDelophy/ai-video-editor edit-timeline-studio --agent claude-code --scope user
gh skill install MartinDelophy/ai-video-editor edit-timeline-studio --agent codex --scope user
```

Pin the tested release instead of latest with `--pin v1.0.8`, and preview before installing with `gh skill preview MartinDelophy/ai-video-editor edit-timeline-studio`. Run the editor itself with `git clone`, `npm install` and `npm run dev`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| edit-timeline-studio | 186 | Analyze media, route local AI models, and plan, execute and verify editable timeline projects and video exports. |
| develop-timeline-studio-plugin | 11 | Design and implement image or video generation connectors for Timeline Studio. |
| edit-timeline-studio-browser | 1 | Use native WebMCP tools to edit the project open in the live browser editor. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

This project attacks the hardest problem in agent-driven media: letting a human and an agent edit the same timeline. The skill keeps the editable `.timeline` project as the source of truth and returns reversible edits with stable clip IDs and timestamps, so a human can review or continue what the agent did instead of receiving an opaque render.

The model routing is notable. Local AI features are revision-pinned and cached by a service worker, and model delivery falls back between Hugging Face and ModelScope, so supported workflows run without uploading project media to an editing backend. For a builder who wants a privacy-first editor, that local-first design is the point.

The verification loop is concrete: a headless command runner inspects projects, validates revisioned JSON plans, applies operations transactionally, supports dry runs and idempotent IDs, and renders a verified H.264/AAC MP4. That is exactly the "done means verified" discipline an agent needs before claiming an edit succeeded.

## Usage

| You say | What happens |
|---|---|
| "Edit this project's timeline" | edit-timeline-studio inspects the media, preserves your brief and applies edits. |
| "Remake this reference video" | The skill reconstructs shots, filters and timing to match the reference. |
| "Add an AI voiceover in Chinese" | The voiceover workflow generates and aligns voice to the timeline. |
| "Remove the watermark from this clip" | AI repair runs timed watermark removal with before and after review. |
| "Validate my edit plan" | validate_edit_plan.mjs checks the declarative plan before it runs. |
| "Build a ComfyUI generation plugin" | develop-timeline-studio-plugin implements and checks the connector contract. |
| "Edit the project open in the browser" | edit-timeline-studio-browser drives WebMCP tools on the live editor. |

## Verification

Confirm the skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/martindelophy/ai-video-editor/main/skills/edit-timeline-studio/SKILL.md | head -12
```

After install, validate a plan and inspect a project headlessly. The headless command runner is driven through the `agent` script, which forwards an operation such as project.inspect along with the project path; validate a plan with:

```bash
node skills/edit-timeline-studio/scripts/validate_edit_plan.mjs <plan>
```

The headless runner also supports `project.diff`, `project.run` and `project.render` against a revisioned edit plan.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| edit-timeline-studio | Pass | Warn | Warn |
| develop-timeline-studio-plugin | Pass | Pass | Pass |
| edit-timeline-studio-browser | Pass | Pass | Warn |

The sample covers all 3 indexed listings. There are no Fail cells; edit-timeline-studio carries Warn on Socket and Snyk, and edit-timeline-studio-browser carries a Snyk Warn. All three pass the Gen Agent Trust Hub. Browser control and the generation plugins touch the network, so review those paths before production use.

## Limitations

- Snapshot data, verified 2026-12-21: 198 combined installs across 3 indexed listings; 1,082 GitHub stars; MIT license; last pushed 2026-12-21. Counts drift over time.
- The MIT license applies to original source only; third-party models, weights, fonts and stock media have their own licenses, documented in MODEL_LICENSES.md.
- The editor uses deep-synthesis technology and requires users to comply with authorization and non-impersonation rules; review the responsible-use notice before deploying.
- Browser control remains the compatibility path for operations not yet in the command registry, so not every edit is headless.
- Some local AI features depend on the Anna container's capabilities, which differ from the standalone browser build.

## Related

- [Ghost Editor - AI Video Editing for Agents Setup](/hermes/skills/catalog/kurbaitaev-ghost-editor-setup)
- [ChatCut Agent Plugin - AI Video Editor for Agents Setup](/hermes/skills/catalog/chatcut-inc-agent-plugin-setup)
- [OpenMotion - Open-Source Motion Graphics Studio Setup](/hermes/skills/catalog/nexu-io-openmotion-setup)
- [OpenFilm - AI Video Agent for Coding Agents Setup](/hermes/skills/catalog/openfilm-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the `.timeline` project as the source of truth and ask for the project back, not just an exported MP4.
- Run validate_edit_plan.mjs before applying any plan; it catches malformed revisions cheaply.
- Pin the tested release with `--pin v1.0.8` to avoid surprises from following latest.
- Use dry runs and idempotent operation IDs for anything you might need to retry.
- Read MODEL_LICENSES.md before redistributing output or bundling the editor.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
