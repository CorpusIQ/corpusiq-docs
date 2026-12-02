---
title: "ScreenCI - Tutorial Videos From One Prompt Setup"
description: "screenci/screenci: 3.5K combined installs across 2 indexed listings. Tutorial videos of your app from one prompt, recorded as Playwright E2E tests."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/screenci-setup/"
robots: "index,follow"
last_updated: "2026-12-01"
tags: ["hermes skill", "agent skill", "skill setup", "video", "playwright", "tutorials"]
---

# ScreenCI - Setup Guide

**Source:** [screenci/screenci](https://www.skills.sh/screenci/screenci) via skills.sh - 3.5K combined installs across 2 indexed listings; first seen 2026-12-01 (Dec 1 evening sweep)

**GitHub:** [screenci/screenci](https://github.com/screenci/screenci), 4 stars, MIT license, branch main, last pushed 2026-10-09, not archived. The two skills live in skills/<name>/SKILL.md alongside a large TypeScript CLI and authoring API.

**Category:** Video Production - prompt-to-video tutorial recording

**Quality Tier:** 🟡 Yellow. 2 of 2 skills sampled: 2 Pass on Gen Agent Trust Hub and Socket, 2 Warn on Snyk.

ScreenCI turns one sentence into a narrated, auto-zoomed tutorial video of your real app, recorded on your own machine. The README describes it as "tutorial videos of your app, from one prompt": you describe the video, paste the prompt into the coding agent you already use, and get back a walkthrough where the narration, voices, and languages are edited in the browser.

The repository is the CLI and authoring API behind that flow. What is open source is the recording layer: Playwright drives your app in Chromium and the CLI captures the screen and interaction timing. What is hosted is rendering, the web editor, and public URLs, where previews are free and exports need a paid plan. Each video is a Playwright E2E test, so CI re-records it on every push and a flow that broke fails the run.

## Installation

Scaffold a self-contained `screenci/` directory with its own dependencies and Chromium:

```bash
npm init screenci@latest
```

Then author, preview, and export:

```bash
npx screenci test      # author the video
npx screenci preview   # record live previews and print the link
npx screenci export    # render and download the finished video
```

The two indexed skills, playwright-cli and screenci, live in the repo's skills/ directory and are listed individually on skills.sh.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| playwright-cli | 1,778 | Automating browser interactions, testing web pages, and working with Playwright tests |
| screenci | 1,753 | Creating, showing, and guiding ScreenCI videos in an initialized project by editing .screenci.ts files and running the ScreenCI workflow |

Both indexed listings appear in the table above.

## Why This Matters for Hermes Agents

ScreenCI is a worked example of turning a test framework into a content pipeline. Because each video is a Playwright E2E test, the same artifact that documents a feature also fails CI when the flow breaks, which is a durability guarantee most tutorial tools do not offer. The authoring API is small and expressive: `hide()` cuts setup out of the recording, `speed()` and `time()` remap durations, and `redact()` masks secrets before a frame is captured, which is the kind of privacy-by-default detail worth copying into any agent that records a screen. For a Hermes builder the suite demonstrates how a single SKILL.md can carry the agent-facing side of a much larger CLI, keeping the instructions short while the heavy lifting stays in the tool.

## Usage

| You say | What happens |
|---|---|
| "Make a tutorial of the signup flow" | A .screenci.ts script drives the flow, then the CLI records and narrates it |
| "Record this flow as a walkthrough" | playwright-cli automates the browser steps and captures the interaction |
| "Preview the video" | npx screenci preview records live previews and prints the link |
| "Export the finished MP4" | npx screenci export renders and downloads the video |
| "Keep this flow from breaking silently" | The video runs as a Playwright E2E test in CI and fails when the flow breaks |
| "Hide the secret in this frame" | redact(locator) masks the element before the frame is captured |

## Verification

After scaffolding, confirm the CLI and skills are present:

```bash
ls screenci/
ls skills/
```

Review a SKILL.md before relying on it:

```bash
curl -sL https://raw.githubusercontent.com/screenci/screenci/main/skills/playwright-cli/SKILL.md
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| playwright-cli | Pass | Pass | Warn |
| screenci | Pass | Pass | Warn |

Both sampled skills carry a Snyk Warn, with Pass from the other two scanners.

## Limitations

- Snapshot data, verified 2026-12-01: 3,531 combined installs across 2 indexed listings; 4 GitHub stars; MIT license; last pushed 2026-10-09. Counts drift over time.
- The open-source part is recording only; rendering, the web editor, and public URLs are a hosted service with a paid plan for exports.
- The raw recording, timing data, and the config and video-script text files are uploaded to the service; set `uploadSources: false` to keep the sources local.
- Requires Node.js and Chromium, which the scaffold installs for you.
- Lightly adopted (4 stars) and last pushed in October 2026; install counts are skills.sh metrics.

## Related

- [Playwright Skill - Code-First Browser Automation Setup](/hermes/skills/catalog/playwright-skill-setup)
- [Dev Browser - Browser Automation for Coding Agents Setup](/hermes/skills/catalog/sawyerhood-dev-browser-setup)
- [TestDino Playwright Skills - 79-Guide Testing Suite Setup](/hermes/skills/catalog/testdino-playwright-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with `npx screenci preview` so you iterate on the link before paying for an export.
- Use `redact(locator)` on any element that shows secrets, since masking happens before the frame is captured.
- Keep the videos in CI; they double as regression tests for the flows they document.
- Set `uploadSources: false` when the video scripts or config should stay on your machine.
- The recording stays local until export, so previews are a cheap way to sanity-check a flow without a paid plan.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
