---
title: "Motion Design Skills - Web Animation and Remotion Setup"
description: "frankxai/awesome-motion-design-agent-skills: 2,563 installs across 5 listings; motion direction, audits, Remotion video and generative media skills."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/awesome-motion-design-agent-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-06"
tags: ["hermes skill", "agent skill", "skill setup", "motion design", "animation", "remotion"]
---

# Motion Design Skills - Setup Guide

**Source:** [frankxai/awesome-motion-design-agent-skills](https://www.skills.sh/frankxai/awesome-motion-design-agent-skills) via skills.sh - 2.6K combined installs across 5 indexed listings; first seen 2026-12-06 (morning sweep).

**GitHub:** [frankxai/awesome-motion-design-agent-skills](https://github.com/frankxai/awesome-motion-design-agent-skills), 339 stars, CC0-1.0 license, branch main, last pushed 2026-12-04, not archived. Five SKILL.md files under skills/, with a .claude-plugin manifest, a playbooks/recommended-installs.md and a quality/ baseline for install profiles.

**Category:** Motion Design Skills - web animation, programmatic video, motion QA and generative media for Claude Code, Codex, Cursor and Copilot.

**Quality Tier:** 🟡 Yellow - the trust and Socket scanners pass every sampled skill, with Warn cells on two Snyk rows and no Fail.

This suite turns motion into a stack decision rather than a vibe. `motion-director` handles the design side: motion concepts, timing, easing, reduced-motion behavior, and which runtime to reach for (web UI, Rive, Lottie, GSAP, Motion, Remotion or Three.js). `web-motion-auditor` is the review half: it checks animations, transitions, scroll and hover states, reduced-motion support and performance in HTML, React, Next.js and Vercel apps. The two are a natural pair, one to plan and one to audit.

The other three push into production. `site-motion-excellence-director` plans and implements premium site motion, turning rough ideas into implementation-ready specs with scroll choreography and generated-media integration. `remotion-video-agent` authors and edits Remotion videos, including React-authored templates and MP4 or GIF renders with social cutdowns. `generative-media-director` plans and QAs AI-created images, clips and style frames across Codex imagegen, GPT Image, Sora, Grok Imagine, Veo, Luma, Runway, Remotion, Playwright and ffmpeg. The README also curates a catalog of the underlying tools, so the suite is as much a reference for which motion stack to use as it is a set of prompts.

## Installation

```bash
# Project-local install of all five skills for Claude Code
npx --yes skills add frankxai/awesome-motion-design-agent-skills -a claude-code -y

# One skill, globally
npx --yes skills add frankxai/awesome-motion-design-agent-skills --skill web-motion-auditor -a claude-code -g
```

For an auto-updating plugin install: `/plugin marketplace add frankxai/awesome-motion-design-agent-skills` then `/plugin install motion-design-studio@frankx-motion`. The playbooks/recommended-installs.md documents per-surface install targets.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| motion-director | 579 | Design motion concepts, choreography, timing, easing and reduced-motion behavior; pick the motion stack. |
| web-motion-auditor | 544 | Review animations, transitions, scroll and hover states, reduced-motion support and performance. |
| site-motion-excellence-director | 498 | Plan and implement premium site motion with scroll choreography and generated-media integration. |
| remotion-video-agent | 479 | Create and edit Remotion videos, programmatic explainers, MP4 and GIF renders and social cutdowns. |
| generative-media-director | 463 | Plan, prompt, generate and QA AI media across Codex imagegen, Sora, Veo, Luma, Runway and ffmpeg. |

No indexed listings fall below the threshold; all 5 appear above.

## Why This Matters for Hermes Agents

Agent-built interfaces tend to share one recognizable problem: either no motion at all, or motion that ignores reduced-motion settings and janks on low-end hardware. The auditor skill exists to catch that before it ships, checking the actual animation behavior against performance and accessibility rather than the agent's intent. The director skills are the ones that improve the output rather than grade it: they make the agent choose a stack deliberately and write implementation-ready motion specs instead of guessing at durations. For a team producing promo video and explainers with an agent, the Remotion and generative-media skills give a grounded path from a brief to a rendered MP4. The CC0 license makes the suite unusually easy to reuse in commercial work.

## Usage

| You say | What happens |
|---|---|
| "Plan the motion for this landing page" | motion-director drafts the choreography, timing and stack choice. |
| "Audit our animations for jank and a11y" | web-motion-auditor reviews transitions, scroll and reduced-motion support. |
| "Turn this idea into a motion spec" | site-motion-excellence-director produces an implementation-ready spec. |
| "Make a Remotion explainer" | remotion-video-agent authors the video and renders MP4 or GIF. |
| "Generate and QA a promo clip" | generative-media-director plans, generates and checks the asset. |
| "Which motion stack should we use?" | motion-director weighs GSAP, Motion, Rive, Lottie, Remotion and Three.js for the case. |

## Verification

```bash
# Confirm a skill landed
ls ~/.claude/skills/ | grep motion
# Read the motion-director contract
curl -s https://raw.githubusercontent.com/frankxai/awesome-motion-design-agent-skills/main/skills/motion-director/SKILL.md | head -n 12
# Confirm the plugin manifest
curl -s https://raw.githubusercontent.com/frankxai/awesome-motion-design-agent-skills/main/.claude-plugin/plugin.json
```

## Security

skills.sh verdicts for sampled skills (verified Dec 6, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| motion-director | Pass | Pass | Pass |
| web-motion-auditor | Pass | Pass | Warn |
| site-motion-excellence-director | Pass | Pass | Pass |
| remotion-video-agent | Pass | Pass | Pass |
| generative-media-director | Pass | Pass | Warn |

Of the 15 sampled cells, 13 are Pass, 2 are Warn, and 0 are Fail (no sampled skill carries a Fail cell).

## Limitations

- Snapshot data, verified 2026-12-06: 2,563 combined installs across 5 indexed listings; 339 GitHub stars; CC0-1.0; last pushed 2026-12-04. Counts drift over time.
- Several skills assume a specific toolchain (Remotion, ffmpeg, Playwright, agent-browser); check the playbooks folder before relying on a render step.
- The generative-media skill spans many providers; each provider needs its own key and billing, which is a separate setup.
- Motion output is opinionated; reconcile the director skills with an existing brand system rather than adopting their defaults wholesale.
- The catalog of underlying tools is curated at a point in time and can lag the current versions.

## Related

- [Super UX Skills - Product Behavior and UX Setup](/hermes/skills/catalog/super-ux-setup)
- [Emil Kowalski Skills - Design Engineering Suite Setup](/hermes/skills/catalog/emilkowalski-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Pair motion-director with web-motion-auditor: plan, then check the shipped behavior against the plan.
- Run web-motion-auditor on a real build, not a static mock, so scroll and reduced-motion paths are exercised.
- Ask for the stack decision explicitly; the director will justify a runtime instead of defaulting to CSS.
- Keep Remotion renders out of the hot path: author with the agent, render in CI where the toolchain lives.
- The CC0 license is a genuine advantage for commercial templates; no attribution is required.

---
*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
