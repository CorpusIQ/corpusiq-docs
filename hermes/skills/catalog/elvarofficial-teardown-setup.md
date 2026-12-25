---
title: "Teardown - 3D Machine Teardown Simulator Setup"
description: "elvarofficial/teardown: 7.0K combined installs across 1 listing; a Claude Code skill that turns any machine into a 3D simulator you can take apart."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/elvarofficial-teardown-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "3d simulation", "claude code", "interactive explainer"]
---

# Teardown - Setup Guide

**Source:** [elvarofficial/teardown](https://www.skills.sh/elvarofficial/teardown) via skills.sh - 7.0K combined installs across 1 indexed listing; first seen Dec 25, 2026 (morning sweep)
**GitHub:** 5,450 stars, MIT license, `main` branch, last pushed 2026-11-25, skill at the repo root (`SKILL.md`) with `sims/`, `sfx/` and `docs/` support directories, 73 files.
**Category:** Interactive 3D teardown simulation (render a real machine as an explorable 3D model in Claude Code)
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

teardown is a single Claude Code skill by elvarofficial that turns any machine into an offline HTML 3D simulator the visitor can take apart. Ask how something works and Claude builds one page: the machine runs in the middle, live panels read the real numbers, a button opens the part doing the work, and when nobody touches it the page tours itself. The repo ships three complete example machines, a cross-plane V8, a Cessna landing gear and a Strandbeest.

The skill bundles a runtime (`sims/kit/`), a bundler that inlines three.js and fonts into one HTML file, frame-by-frame capture to 60 fps video, and a procedural sound engine mastered to -14 LUFS. It is built on whaleyxbt/claude-motion (MIT) with CC0 Freesound samples.

## Installation

Install with the skills CLI, then run the one-time browser setup in the installed folder:

```bash
npx skills add elvarofficial/teardown -g -a claude-code
```

```bash
npm install && npx playwright install chromium
```

You need Node.js 20 or newer. Video output also needs `ffmpeg` on PATH, and the procedural score needs Python 3 (standard library only).

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| teardown | 6,995 | Build an interactive 3D simulator of a real machine as one offline HTML page with live panels, cutaways, camera views and an auto tour, then record it to 60 fps video. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

A Hermes agent asked "how does this work" usually answers in text, where a moving mechanism is exactly the thing text explains worst. teardown makes the agent build the machine instead: a self-running page with gauges that read real model values, cutaway views, and a button for every subsystem, so the explanation is something a user can take apart with a click.

The skill keeps the loop cheap and checkable. It builds one offline HTML file with no server and no GPU, so an agent can produce a dozen candidate machines and let a human pick before anything expensive happens. Recording a film is a separate, explicit step (`sims/capture.mjs`), which means the agent can render stills for review before spending time on a 60 fps video.

For builders who already run Claude Code, the install is one skills CLI command plus a one-time Playwright download. The three shipped example machines are copyable starting points, so a new machine reuses a known-good slider-crank or linkage solver rather than being invented from zero.

## Usage

| You say | What happens |
|---|---|
| "Build me a simulator of a 4-stroke motorcycle engine I can take apart" | Loads teardown and builds an offline HTML page with the engine running and panels reading real numbers. |
| "How does a mechanical watch keep time?" | Builds an interactive cutaway simulator instead of a text explanation. |
| "Make a teardown of a hydraulic excavator arm and record a 20-second video of it" | Builds the machine, then renders the tour frame by frame to an mp4 with a synced score. |
| "Open one of the example machines" | Runs `node sims/build.mjs v8-live` (or `cessna-live`, `strandbeest-live`) to produce an HTML file. |
| "Review the machine before I record it" | Produces still sheets from `sims/capture.mjs` so the result can be checked first. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/elvarofficial/teardown/main/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent skills directory and read its SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| teardown | Pass | Warn | Warn |

The single sampled skill passes the Gen Agent Trust Hub scanner, with Socket and Snyk each returning a Warn. Only 1 of 1 indexed listing was sampled, so the one Warn each from Socket and Snyk is the full picture for this repo.

## Limitations

- Snapshot data, verified 2026-12-25: 6,995 combined installs across 1 indexed listing; 5,450 GitHub stars; MIT; last pushed 2026-11-25. Counts drift over time.
- Video rendering needs `ffmpeg` on PATH, and the procedural score needs Python 3 (standard library only).
- Builds and renders write to `./teardown-out` in the folder you run from.
- First run needs `npm install` and the Playwright Chromium download before any page renders.
- A single skill covers a single workflow; anything outside building or recording an interactive 3D machine is out of scope.

## Related

- [Take One - One-Line Video Studio Skill Setup](/hermes/skills/catalog/talsiach-take-one-setup)
- [Product Launch Motion - Launch Video Skill Setup](/hermes/skills/catalog/abubakrchan-product-launch-motion-setup)
- [AI Marketing Skills - 24-Skill Operator Toolkit](/hermes/skills/catalog/ai-marketing-claude-code-skills-setup)
- [Debug Skill - Interactive Debugger for Coding Agents](/hermes/skills/catalog/almogbaku-debug-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Copy the closest of the three example machines when starting a new one; each ships as `-shared` (the machine), `-live` (the drivable page) and `-film` (the recorded tour) folders.
- Set the `FFMPEG`, `PYTHON` or `CHROMIUM` environment variables to point at non-default binaries.
- Approve the interactive page before recording a video so you do not re-render a machine nobody checked.
- Ask for the result, not the skill name; the agent picks teardown from its description.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
