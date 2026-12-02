---
title: "Video Spec Builder - Shot List to Render Setup"
description: "feicaiclub/video-spec-builder: 4.0K combined installs across 1 indexed listing. Turns a video idea into a shot-by-shot spec for HyperFrames rendering."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/video-spec-builder-setup/"
robots: "index,follow"
last_updated: "2026-12-02"
tags: ["hermes skill", "agent skill", "skill setup", "video", "hyperframes"]
---

# Video Spec Builder - Setup Guide

**Source:** [feicaiclub/video-spec-builder](https://skills.sh/feicaiclub/video-spec-builder) via skills.sh - 4.0K combined installs across 1 indexed listing; verified 2026-12-02

**GitHub:** [feicaiclub/video-spec-builder](https://github.com/feicaiclub/video-spec-builder), 1088 stars, MIT license, branch main, last pushed 2026-05-18, not archived. One skill with SKILL.md at the repo root, a references/ folder for the questioning workflow, templates/ for the video-spec.md output, examples/ with a complete sample, and a bundled Spec Mono theme in spec-mono/.

**Category:** Video - turns a video idea into a shot-by-shot spec for HyperFrames rendering

**Quality Tier:** 🟡 Yellow. 1 of 1 skills sampled: 1 Pass, 2 Warn, 0 Fail verdicts across the three scanners.

feicaiclub/video-spec-builder is a single agent skill that works like a video director. You say you want to make a video, and it interviews you question by question, refusing vague words like "premium" until you can describe real shots and real motion. The result is a video-spec.md file, timed to the second, that you hand to HyperFrames to render into a finished video.

The skill is agent-agnostic: one install covers Codex, Claude Code and Cursor. It sits upstream of HyperFrames in a two-step pipeline, so the README recommends installing both. The repo is bilingual, with an English README and a Chinese README.zh.md, and ships a references/ folder for the questioning workflow, pacing rules and shot breakdown, plus a ready-made Spec Mono theme under spec-mono/.

## Installation

```bash
npx skills add feicaiclub/video-spec-builder
```

The README recommends installing HyperFrames alongside it, since that is the renderer that consumes the spec:

```bash
npx skills add heygen-com/hyperframes
```

One command installs once and covers Codex, Claude Code, Cursor and the rest. By default it installs into the current folder (project-level). If you make videos often, add -g to install globally:

```bash
npx skills add feicaiclub/video-spec-builder -g
```

The skills CLI needs nothing to set up: npx pulls a copy just to run. It requires Node 18 or newer.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| video-spec-builder | 4,019 | Interviewing a video idea into a shot-by-shot, second-timed spec for HyperFrames |

All 1 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

This skill names the hard part of video work as something other than rendering: it is figuring out what you actually want. The value for a Hermes agent is the questioning loop itself. Where a naive prompt would accept a fuzzy brief and produce a vague script, video-spec-builder keeps pushing until every shot has a subject, a duration and a cut, and until the core message is one line the viewer walks away with. It refuses placeholder words and fills in the parts the user skipped, so the conversation itself does the work that a templated fill-in-the-blank form cannot.

The output is deliberately narrow and portable: one video-spec.md that names what each shot shows, how long it holds, and how it cuts to the next. That clean handoff to HyperFrames is the pattern worth borrowing, an upstream skill that owns clarification and a downstream tool that owns rendering, with a single file as the contract between them. The repo also models a small, focused skill layout, one SKILL.md plus a references/ folder loaded on demand, which keeps the whole surface cheap to browse.

## Usage

| You say | What happens |
|---|---|
| "I want to make a 3-minute product demo, posting it on YouTube" | The skill pins down the audience, length and core message, then interviews shot by shot and writes video-spec.md |
| "Shot 3 is too fast, slow it down; swap the background music for something quieter" | It edits the existing video-spec.md, checking whether the change knocks other shots loose |
| "/hyperframes" | Hands the finished script to HyperFrames, which renders the video from it |

## Verification

After install, confirm the skill registered:

```bash
npx skills list
```

Review the SKILL.md before you rely on it:

```bash
curl -sL https://raw.githubusercontent.com/feicaiclub/video-spec-builder/main/SKILL.md
```

## Security

skills.sh verdicts for the sampled skill (verified 2026-12-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| video-spec-builder | Pass | Warn | Warn |

1 of 1 skills sampled: Gen Agent Trust Hub returns Pass, while Socket and Snyk return Warn.

## Limitations

- Snapshot data, verified 2026-12-02: 4,019 combined installs across 1 indexed listings; 1088 GitHub stars; MIT license; last pushed 2026-05-18. Counts drift over time.
- Single-skill scope: this is one skill, not a multi-skill suite, so the whole install surface is the one video-spec-builder listing.
- The README is bilingual (English plus a Chinese README.zh.md), and the skills.sh listing description is in Chinese; English readers may miss content that lives only in the Chinese side.
- It writes the spec but does not render: producing a finished video also requires installing HyperFrames separately.
- Two of the three scanners return Warn, so review the security pages on skills.sh before relying on it in a production workflow.

## Related

- [Agent Video Toolkit - Video Pipeline Skills Setup](/hermes/skills/catalog/digitalsamba-agent-video-toolkit-setup)
- [Video Shotcraft - Cinematic Product Video Skill Setup](/hermes/skills/catalog/video-shotcraft-setup)
- [Skills Catalog](/hermes/skills/catalog)
- [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install HyperFrames at the same time; a spec is only useful once the downstream renderer is present.
- Use the -g flag if you make videos often, so the skill is available in every project.
- In Claude Code you can also invoke the skill directly with /video-spec-builder instead of waiting for it to trigger from conversation.
- Answer its questions with concrete shots and motion; it deliberately rejects vague words like "premium" or "high-impact".
- The repo bundles a ready-made black-and-white theme, Spec Mono, under spec-mono/ if you want a preset look without writing your own design.md.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
