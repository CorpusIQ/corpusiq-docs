---
title: "Bang Motion Skill - Agent Motion Graphics Setup"
description: "bangtutorial/bang-motion: 1.0K combined installs. Agent skill for motion graphics: openers, promos and explainers that play like video."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/bang-motion-setup/"
robots: "index,follow"
last_updated: "2026-11-29"
tags: ["hermes skill", "agent skill", "skill setup", "motion graphics", "animation", "video"]
---

# Bang Motion Skill - Setup Guide

**Source:** [bangtutorial/bang-motion](https://www.skills.sh/bangtutorial/bang-motion) via skills.sh - 1.0K combined installs across 1 indexed listing; first seen 2026-11-29 (Nov 29 evening sweep)

**GitHub:** [bangtutorial/bang-motion](https://github.com/bangtutorial/bang-motion) - 3,289 stars, MIT license, branch main, last pushed 2026-09-15; a SKILL.md at the repo root plus references/, assets/ and scripts/ directories and a .claude-plugin/ manifest.

**Category:** Motion - a single skill that turns an AI coding agent into a motion designer for openers, promos and explainers

**Quality Tier:** 🟢 Green - all three auditors (Gen Agent Trust Hub, Socket, Snyk) pass on the one sampled listing.

Bang Motion is a single skill that turns an AI coding agent into a motion designer. It builds openers, promos, bumpers, kinetic typography and explainer styles, each delivered as one index.html that plays like video rather than slides, and it works with Claude Code, Codex, Gemini CLI and Cursor. The repo ships the skill in the open Agent Skills layout (SKILL.md, references/, assets/, scripts/) and also as a Claude Code plugin. The skills.sh index lists one listing at 1,011 installs.

## Installation

The README ships two install paths: a Claude Code plugin and a manual clone for any agent.

As a Claude Code plugin:

```
/plugin marketplace add bangtutorial/bang-motion
/plugin install bang-motion@bang-motion
```

Update later with `/plugin marketplace update bang-motion`.

Manual install for any agent:

```bash
git clone https://github.com/bangtutorial/bang-motion
```

Place the folder per agent: Claude Code at ~/.claude/skills/bang-motion, Codex CLI in its skills folder (or reference SKILL.md from AGENTS.md), and Gemini CLI, Cursor or others by copying into the project and referencing SKILL.md. Install one copy only: a plugin and a manual folder with the same name conflict, and the plugin wins.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| bang-motion | 1,011 | Turn an AI coding agent into a motion designer: openers, promos, bumpers, kinetic typography and explainer styles, each delivered as one index.html that plays like video. |

Every indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Bang Motion is a worked example of encoding craft as rules an agent can check in its own code. It targets the failure mode where an agent asked for a video returns slides: one section per idea, a title, a photo, a fade. The skill replaces that with verifiable rules: one continuous world, a camera that actually moves, a subject that persists, and text that lives inside the scene. The look is derived from the brand through a required style brief, the structure is chosen from a menu of concepts, and nothing is inherited from the starter or copied from a reference. That separation of skin from structure transfers directly: any Hermes design or animation task can adopt a decide-the-direction-first step plus an anti-pattern checklist (no fading sections, at most two text levels, a persistent subject). The single-file index.html deliverable is also a useful pattern for review and export, since the same file scrubs with ?debug=1 and exports to MP4 through scripts/export-frames.mjs.

## Usage

| You say | What happens |
|---|---|
| "Make a 30-second opener for my note-taking app" | Produces a style brief with three concept candidates, then builds one index.html opener. |
| "Build a 45-second product tour of our HR dashboard in the product tour with claims style" | Produces a SaaS demo with a camera that follows the important clicks. |
| "Kinetic typography for our festival announcement" | Builds a kinetic typography piece in a color-block style. |
| "Explain how a container port works in 60 seconds, visual journalism style" | Produces a visual journalism explainer with real photos and source tags. |
| "A cartoon explainer on why volcanoes erupt, for kids, 9:16" | Builds a cartoon stage explainer with jointed characters. |

## Verification

The SKILL.md sits at the repo root. Fetch it to review the frontmatter and the rules before installing:

```bash
curl -sL https://raw.githubusercontent.com/bangtutorial/bang-motion/main/SKILL.md
```

To review the full install guidance and requirements, fetch the README:

```bash
curl -sL https://raw.githubusercontent.com/bangtutorial/bang-motion/main/README.md
```

To confirm the full 45-file layout, list the tree:

```bash
curl -sL "https://api.github.com/repos/bangtutorial/bang-motion/git/trees/main?recursive=1"
```

The tree holds SKILL.md and README.md at the root, a references/ directory with eight guides, assets/ with the starter HTML files, scripts/ for frame capture and MP4 export, and a .claude-plugin/ manifest.

## Security

skills.sh verdicts for sampled skills (verified 2026-11-29) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| bang-motion | Pass | Pass | Pass |

All three auditors pass on the one sampled listing, which is why the tier above is Green. There are no Warn or Fail cells in this sample. The verdict covers the skill listing only; the repo also bundles scripts/ helpers (a puppeteer-based frame capture script and an After Effects bridge under scripts/ae/bridge/) and reference material, so review those before relying on them. Playback loads GSAP and fonts from a CDN when the output HTML opens in a browser.

## Limitations

- Snapshot data, verified 2026-11-29: 1,011 combined installs across 1 indexed listing; 3,289 GitHub stars; MIT license; last pushed 2026-09-15. Counts drift over time.
- Watching an output needs a browser and internet, since GSAP and fonts load from a CDN; nothing else is required.
- Frame capture and MP4 export need Node, puppeteer and ffmpeg; those are optional tooling, not part of the skill itself.
- The skills.sh description lists five explainer styles while the README shows six explainer styles with their own starters; the README is the authoritative menu.
- The After Effects path needs After Effects plus the Higgsfield MCP bridge, an optional heavy dependency.

## Related

- [Motion Design Skills - After Effects and Remotion Setup](/hermes/skills/catalog/motion-design-skills-setup)
- [Motion Graphics Skills - Launch Video Suite](/hermes/skills/catalog/motion-graphics-skills-setup)
- [Kinetic Typography Skills - Animated Text for Agents](/hermes/skills/catalog/kinetic-typography-skills-setup)
- [Design Motion Principles Skill - Motion & Interaction Setup](/hermes/skills/catalog/design-motion-principles-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Read SKILL.md before installing; the curl path above returns the whole skill.
- Start each new video in a new chat so earlier decisions do not leak into the next project.
- Say which style you want, not which scenes; listing a reference's scenes produces a copy, not a look.
- Hand over real brand material (logo, screenshots, photos); the palette and shapes are derived from it.
- Keep text short; openers carry one feeling and explainers one argument.
- Install one copy only; a plugin and a manual folder with the same name conflict.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
