---
title: "Remotion Video Toolkit - Programmatic React Video Setup"
description: "shreefentsar/remotion-video-toolkit: 839 combined installs across 1 listing; Remotion skill for programmatic React video, captions, and charts."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/shreefentsar-remotion-video-toolkit-setup/"
robots: "index,follow"
last_updated: "2026-12-15"
tags: ["hermes skill", "agent skill", "skill setup", "remotion", "react", "video generation"]
---

# Remotion Video Toolkit - Setup Guide

**Source:** [shreefentsar/remotion-video-toolkit](https://www.skills.sh/shreefentsar/remotion-video-toolkit) via skills.sh - 0.8K combined installs across 1 indexed listing; first seen Dec 15, 2026 (evening sweep)
**GitHub:** 25 stars, no LICENSE file, `master` branch, last pushed 2026-01-29, a single `SKILL.md` at the repo root with 29 `rules/*.md` references and no README.
**Category:** Programmatic video / Remotion React toolkit
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 1 Warn, 0 Fail.

`shreefentsar/remotion-video-toolkit` is a single Remotion skill that teaches an AI agent to write React components and render real MP4 videos. There is no README; the root SKILL.md is the source of truth and documents 29 rules spanning every major Remotion feature, from a first animation to a production rendering pipeline.

The rules cover animations, timing, rendering (CLI, Node.js, AWS Lambda, Cloud Run), captions, 3D, charts, text effects, transitions and media handling. The skill targets Node.js 18+ and React 18+, and it is built by Zone 99 per the SKILL.md footer.

## Installation

There is no skills CLI command documented. The skill is a single SKILL.md at the repo root plus a `rules/` folder it reads from, so install it by copying both into your agent's skills directory:

```bash
git clone https://github.com/shreefentsar/remotion-video-toolkit.git
cp -r remotion-video-toolkit/SKILL.md remotion-video-toolkit/rules /path/to/your/skills/remotion-video-toolkit/
```

The SKILL.md lists its own requirements: Node.js 18+, React 18+, Remotion scaffolded with `npx create-video@latest`, and FFmpeg (which ships with `@remotion/renderer`, no separate install). Serverless rendering needs an AWS (Lambda) or GCP (Cloud Run) account.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| remotion-video-toolkit | 839 | Build programmatic video with Remotion and React across 29 rules: animations, timing, rendering (CLI, Node.js, Lambda, Cloud Run), captions, 3D, charts, text effects, transitions and media handling. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Remotion turns video into code: React components rendered frame by frame to MP4. A skill that encodes those mechanics means a Hermes agent can build programmatic video without re-deriving the Remotion API each time.

The toolkit's strength is breadth. Its 29 rules span animations, timing, rendering, captions, 3D, charts, text effects, transitions and media handling, which covers the realistic surface of data-driven and personalized video work.

For builders shipping video at scale, the patterns that matter are personalized video from JSON props, automated social clips from live data, and server-side rendering via Lambda or Cloud Run. The skill documents all three.

The layout is a lesson in itself: a single SKILL.md at the repo root plus a rules folder it reads from, rather than many separate skill directories.

## Usage

| You say | What happens |
|---|---|
| "Add a typewriter text animation" | The text-animations rules cover typewriter and word-highlight effects. |
| "Render this composition to MP4" | The rendering rules cover CLI, Node.js, Lambda and Cloud Run output. |
| "Transcribe audio and show word-by-word captions" | The transcribe-captions and display-captions rules handle Whisper, Deepgram or AssemblyAI and TikTok-style highlighting. |
| "Animate a bar chart from this data" | The charts rules build animated bar charts and data-driven visuals. |
| "Add 3D content to this composition" | The 3d rules cover Three.js and React Three Fiber. |
| "Import this SRT subtitle file" | The import-srt-captions rule loads existing .srt files. |

## Verification

Probe the skill before installing. The SKILL.md and two rules return 200 on the `master` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/shreefentsar/remotion-video-toolkit/master/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/shreefentsar/remotion-video-toolkit/master/rules/rendering.md | head -12
curl -fsSL https://raw.githubusercontent.com/shreefentsar/remotion-video-toolkit/master/rules/text-animations.md | head -12
```

The skill is one SKILL.md at the repo root with a `rules/` folder (33 files total, no README). The branch is `master`, not `main`, so keep `master` in raw fetch URLs.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-15) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| remotion-video-toolkit | Pass | Pass | Warn |

The sample covers 1 of 1 indexed listings.

## Limitations

- Snapshot data, verified 2026-12-15: 839 combined installs across 1 indexed listing; 25 GitHub stars; no LICENSE file; last pushed 2026-01-29. Counts drift over time.
- No LICENSE file is present, so redistribution terms are unclear.
- There is no README; the root SKILL.md is the only documentation.
- The branch is `master`, not `main`, so raw fetch URLs must use `master`.
- The repo has not been pushed since 2026-01-29, so the rules predate newer Remotion releases.
- It is a single skill unit; the 29 rules cannot be installed individually.

## Related

- [Remotion Framework Skills - Programmatic Video Setup](/hermes/skills/catalog/remotion-framework-skills-setup)
- [Remotion Motion Graphics Skill - Agent Video Setup](/hermes/skills/catalog/remotion-motion-graphics-skill-setup)
- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)
- [Kinetic Typography Skills - Animated Text for Agents](/hermes/skills/catalog/kinetic-typography-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Keep the `rules/` folder beside SKILL.md; the skill reads its rules from there.
- The branch is `master`, so use `master` in raw fetch URLs, not `main`.
- Remotion's renderer bundles FFmpeg, so no separate FFmpeg install is needed.
- For serverless rendering, set up AWS (Lambda) or GCP (Cloud Run) per the rendering rules.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
