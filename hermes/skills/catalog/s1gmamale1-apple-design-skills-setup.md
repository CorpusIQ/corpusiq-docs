---
title: "Apple Design Skills - Apple-Grade UI Skill Family Setup"
description: "s1gmamale1/apple-design-skills: 1.0K combined installs across 9 listings; Apple-grade design skills for HIG, Liquid Glass, motion and OS surfaces."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/s1gmamale1-apple-design-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-21"
tags: ["hermes skill", "agent skill", "skill setup", "ui design", "design systems", "motion"]
---

# Apple Design Skills - Setup Guide

**Source:** [s1gmamale1/apple-design-skills](https://www.skills.sh/s1gmamale1/apple-design-skills) via skills.sh - 1.0K combined installs across 9 indexed listings; first seen Dec 21, 2026 (evening sweep)
**GitHub:** 53 stars, NOASSERTION license, `main` branch, last pushed 2026-05-25, 9 skills each at `skills/<name>/SKILL.md` with a references folder apiece (40 files).
**Category:** UI design / design systems
**Quality Tier:** 🟠 Orange. 9 of 9 sampled skills, 3 scanners each: 25 Pass, 0 Warn, 2 Fail.

apple-design-skills is a 9-skill family that teaches an agent (Claude Code, Codex) how to build, restyle and critique Apple-grade, apple.com-class interfaces. It covers the Human Interface Guidelines, the Liquid Glass era, layout and grid, motion, the interaction inventory that makes a flagship page feel alive, OS surfaces, delivery engineering and accessibility.

Every non-trivial claim is confidence-labeled (observed, documented, inferred or speculative), and the suite encodes a two-axis discipline: restraint (cut gratuitous decoration) crossed with surface (utility versus cinematic flagship marketing). The hub skill, apple-design, routes to the eight specialists.

## Installation

The README has no `npx skills add` line; it installs by cloning and running a per-OS installer. The skills.sh listing command is:

```bash
npx skills add s1gmamale1/apple-design-skills
```

To install from source:

```bash
git clone <your-remote-url> apple-design-skills
cd apple-design-skills
```

Windows (PowerShell):

```powershell
./install.ps1
```

macOS / Linux:

```bash
chmod +x install.sh && ./install.sh
```

The installer links each skill into both `~/.claude/skills` and `~/.agents/skills` (junctions on Windows, symlinks on Unix), so a single `git pull` updates every agent. Restart Claude Code or Codex afterwards.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| apple-design-motion | 139 | Springs, continuous damped scroll-progress, pointer-reactive motion and gestures. |
| apple-design-web | 133 | The apple.com landing-page formula, scrollytelling and the interaction inventory. |
| apple-design-materials | 114 | Liquid Glass, vibrancy, the app-icon squircle and SF Symbols. |
| apple-design-foundations | 111 | Color, SF typography, the 8pt grid and bento layouts. |
| apple-design | 110 | Hub: HIG philosophy, the restraint model and routing to the specialists. |
| apple-design-interaction | 102 | Navigation models, state and feedback, and perceived performance. |
| apple-design-tactics | 99 | Accessibility and inclusive design plus marketing and brand tactics. |
| apple-design-os | 93 | iOS, macOS, visionOS and watchOS surfaces plus UIKit/SwiftUI anatomy. |
| apple-design-backend | 87 | Observable delivery (CDN, HLS) and inferred server architecture. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

This is a strong reference family for an agent that touches front-end craft. Each skill separates a concern cleanly (color and type versus motion versus interaction logic versus OS surfaces), so an agent can load exactly the specialist it needs instead of a single vague "make it look Apple" prompt. The confidence labels are the standout discipline: the skills mark every non-trivial claim as observed, documented, inferred or speculative, which is a pattern worth copying for any knowledge-heavy agent.

The web and motion skills are the most directly reusable, encoding the landing-page formula and the interaction inventory (damped scroll-progress, sticky-stack pinning, theme morph) that turns a static marketing page into one that feels alive while staying tasteful.

## Usage

| You say | What happens |
|---|---|
| "Make this page feel like apple.com" | apple-design-web loads the landing-page formula and scrollytelling techniques. |
| "Add Liquid Glass materials" | apple-design-materials covers translucent surfaces, vibrancy and specular highlights. |
| "Fix my spring animations" | apple-design-motion loads spring physics and interruptible transition guidance. |
| "Which navigation model should I use?" | apple-design-interaction picks push, sheet, modal or tab and state feedback behavior. |
| "Hit Apple's accessibility bar" | apple-design-tactics loads VoiceOver, Dynamic Type, Reduce Motion and WCAG guidance. |

## Verification

Confirm a skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/s1gmamale1/apple-design-skills/main/skills/apple-design/SKILL.md | head -20
```

After installing, confirm the symlinks landed in `~/.claude/skills` and `~/.agents/skills`, then restart the agent and ask it a design question to confirm the skill loads.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-21) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| apple-design-motion | Pass | Pass | Pass |
| apple-design-web | Fail | Pass | Pass |
| apple-design-materials | Pass | Pass | Pass |
| apple-design-foundations | Pass | Pass | Pass |
| apple-design | Fail | Pass | Pass |
| apple-design-interaction | Pass | Pass | Pass |
| apple-design-tactics | Pass | Pass | Pass |
| apple-design-os | Pass | Pass | Pass |
| apple-design-backend | Pass | Pass | Pass |

The sample covers all 9 indexed listings. Seven skills carry a clean Pass across all three scanners; apple-design and apple-design-web carry a Fail on the Gen Agent Trust Hub. Review the security pages before production use.

## Limitations

- Snapshot data, verified 2026-12-21: 988 combined installs across 9 indexed listings; 53 GitHub stars; NOASSERTION license; last pushed 2026-05-25. Counts drift over time.
- GitHub's license classifier returns NOASSERTION, meaning it did not recognize the terms of the LICENSE file; treat the code as source-available pending your own review.
- The installer links rather than copies, so it skips any skill name that already exists in a target directory and never clobbers.
- The repo excludes Apple's copyrighted reference frames by design; the skills teach you to source or generate your own assets.
- Two skills carry a Gen Agent Trust Hub Fail, so review the hub and security pages before relying on them in a production pipeline.

## Related

- [Willem4130 Claude Code Skills - PowerPoint Designer](/hermes/skills/catalog/willem4130-claude-code-skills-setup)
- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [Genjutsu - Front-End Craft Skills for Agents](/hermes/skills/catalog/genjutsu-setup)
- [Simota Agent Skills - 90-Agent Suite Setup Guide](/hermes/skills/catalog/simota-agent-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start at the apple-design hub and let it route to the specialist skill for the task.
- Watch the confidence labels; prefer documented and observed claims over inferred ones when the design must ship.
- Read the per-skill references folder before applying; it is the source of truth for recipes and media guidance.
- Use `git pull` to update instead of reinstalling, since the installer links rather than copies.
- Never bundle a brand's copyrighted media; the web skill documents how to source or generate assets legally.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
