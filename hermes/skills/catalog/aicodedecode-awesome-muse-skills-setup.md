---
title: "Awesome Muse Skills - Meta Muse Agent Skill Catalog"
description: "aicodedecode/awesome-muse-skills: 1.1K combined installs across 96 listings; a safety-reviewed community catalog of agent skills for Meta's Muse."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/aicodedecode-awesome-muse-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "catalog", "design", "muse", "productivity"]
---

# Awesome Muse Skills - Setup Guide

**Source:** [aicodedecode/awesome-muse-skills](https://www.skills.sh/aicodedecode/awesome-muse-skills) via skills.sh - 1.1K combined installs across 96 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 612 stars, MIT license, `main` branch, last pushed 2026-12-20, 901 original skills under `skills/` and 2,560 curated imports under `skills-imported/` (3,461 skill directories total).
**Category:** Agent skills catalog / design, research and productivity
**Quality Tier:** 🟠 Orange. 20 of 96 sampled skills, 3 scanners each: 57 Pass, 2 Warn, 1 Fail.

Awesome Muse Skills is a community catalog of agent skills for Meta's Muse personal assistant. It holds 901 original skills written from scratch plus 2,560 curated third-party imports, all safety-reviewed and republished with attribution. The catalog spans 31 categories, from design and creative work to scientific computing, security and workflow automation, and every skill is a portable SKILL.md in the open Agent Skills format.

There is no official Muse install flow yet, so using a skill is copy-paste: open a skill on the website catalog or on GitHub, paste its SKILL.md into a chat, and tell Muse to remember it. The same files work with any assistant that supports the Agent Skills format, including Hermes.

The top of the install list is design-heavy: graphic-designer, photo-editor, icon-designer, character-designer and packaging-designer lead, with video and motion editing, 3D, typography and Roblox avatar creation close behind. The repo also republishes imports from notable collections such as anthropics/knowledge-work-plugins and vercel-labs/agent-skills, each with per-skill attribution and license preserved.

## Installation

The README carries no installer and no `npx skills` line; the skills.sh listing command is:

```bash
npx skills add aicodedecode/awesome-muse-skills
```

The README's own quickstart is paste-based, since Meta's Muse has no native install flow yet:

1. Open the skill on the website catalog or at `skills/<name>/SKILL.md` on GitHub.
2. Paste the SKILL.md content into a chat and add: "Please use this skill whenever I ask about <topic>. Remember it for our future conversations."

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| graphic-designer | 155 | Visual designs with composition, hierarchy and typography across print and digital. |
| photo-editor | 109 | Professional photo editing: exposure, color grading and a retouching workflow. |
| icon-designer | 71 | Clear, consistent icon sets with grid systems, stroke rules and production exports. |
| character-designer | 64 | Memorable characters with silhouette, personality and expression sheets. |
| packaging-designer | 50 | Product packaging with shelf impact, structural basics and dielines. |
| reverse-engineer | 45 | Reverse-engineer binaries and protocols for defensive research and interoperability. |
| video-editor | 29 | Edit videos with narrative structure, pacing, cuts and a color workflow. |
| storyboard-artist | 28 | Visualize scripts with shot composition, pacing and camera language. |
| motion-designer | 25 | Purposeful motion and animation with timing, easing and implementation specs. |
| print-designer | 24 | Print design with color management, bleeds and prepress specs. |
| logo-designer | 19 | Distinctive logos through research, concept exploration and refinement. |
| image-retoucher | 19 | Retouch images with frequency separation, dodge and burn. |
| color-theory | 13 | Palette building, harmony, psychology, contrast and accessibility. |
| ai-video-prompts | 13 | Proven prompts for viral AI-made videos across Claude, Muse, ChatGPT and Gemini. |
| 3d-designer | 12 | 3D visuals with modeling, texturing, lighting and rendering. |
| typography-expert | 10 | Type selection, pairing, scale, spacing and readability. |
| roblox-avatar-creator | 10 | Roblox UGC and avatar pipeline, accessory rigging and Creator Marketplace submission. |
| mobile-app-designer | 10 | Native-feeling mobile apps with platform guidelines, gestures and thumb-zone UX. |
| literature-review-writing | 10 | Literature reviews with search strategy, thematic organization and gap identification. |

The remaining 77 indexed listings range from 3 to 9 installs.

## Why This Matters for Hermes Agents

The value here is volume plus curation. A builder gets a safety-reviewed corpus of thousands of skills in one repo, which is useful both as a source of ready-made SKILL.md files and as a reference for how to write one well. The originals follow a strict format with name, description and category frontmatter, validated by scripts/validate.py.

Because the format is the open Agent Skills standard, the skills are not locked to Muse. A Hermes agent can lift the same files into its own skills directory, which makes the catalog a low-friction way to fill gaps in design, research and productivity workflows.

The safety-review claim matters: the maintainers state that every import was individually scanned for exfiltration, installers and prompt-injection payloads, and that permissive licenses are preserved per skill. That is a claim to verify against the skill's own attribution line before reuse.

## Usage

| You say | What happens |
|---|---|
| "Design a landing page hero" | Loads graphic-designer for composition, hierarchy and typography guidance. |
| "Retouch this product photo" | Uses photo-editor or image-retoucher for exposure and color grading steps. |
| "Make an icon set for this app" | Uses icon-designer for grid systems and stroke rules. |
| "Plan a video edit from this footage" | Uses video-editor or storyboard-artist for narrative structure and pacing. |
| "Help me analyze this binary defensively" | Uses reverse-engineer for defensive vulnerability research and interoperability. |
| "Write the literature review for this paper" | Uses literature-review-writing for search strategy and thematic synthesis. |

## Verification

Confirm a sample SKILL.md exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/aicodedecode/awesome-muse-skills/main/skills/graphic-designer/SKILL.md | head -12
```

Original skills live at `skills/<name>/SKILL.md`; curated imports live at `skills-imported/<name>/SKILL.md` with a per-skill attribution line in `skills-imported.json`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| graphic-designer | Pass | Pass | Pass |
| photo-editor | Pass | Pass | Pass |
| icon-designer | Pass | Pass | Pass |
| character-designer | Pass | Pass | Pass |
| packaging-designer | Pass | Pass | Pass |
| reverse-engineer | Pass | Pass | Pass |
| video-editor | Pass | Pass | Pass |
| storyboard-artist | Pass | Pass | Pass |
| motion-designer | Pass | Pass | Pass |
| print-designer | Pass | Pass | Pass |
| logo-designer | Pass | Pass | Pass |
| image-retoucher | Pass | Pass | Pass |
| color-theory | Pass | Pass | Pass |
| ai-video-prompts | Fail | Pass | Warn |
| 3d-designer | Pass | Pass | Pass |
| typography-expert | Pass | Pass | Pass |
| roblox-avatar-creator | Pass | Pass | Warn |
| mobile-app-designer | Pass | Pass | Pass |
| literature-review-writing | Pass | Pass | Pass |
| ui-ux-designer | Pass | Pass | Pass |

The sample covers 20 of 96 indexed listings. Seventeen pass all three scanners; ai-video-prompts carries a Gen Agent Trust Hub Fail and a Snyk Warn, and roblox-avatar-creator carries a Snyk Warn. The other 76 listings carry no verdicts in this snapshot.

## Limitations

- Snapshot data, verified 2026-12-22: 1,052 combined installs across 96 indexed listings; 612 GitHub stars; MIT license; last pushed 2026-12-20. Counts drift over time.
- Original skills are MIT, but curated imports keep their own licenses; check each skill's attribution line before redistribution.
- Only 20 of 96 indexed listings were sampled by the scanners.
- There is no native install flow; the documented path is copy-pasting SKILL.md content into a chat.
- The repo is an unofficial community project with no affiliation with Meta, and the safety-review claim should be re-verified per skill.

## Related

- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [Ane Work Package - Research and Ops Skills Setup](/hermes/skills/catalog/gasserane-personal-skills-setup)
- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)
- [Vibe Building Skills - Design and Marketing Setup Guide](/hermes/skills/catalog/sanky369-vibe-building-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Prefer the `skills/` originals when you want a clean MIT-licensed skill; check the attribution line for anything under `skills-imported/`.
- Use scripts/validate.py locally to lint any skill you author before submitting it back.
- The website catalog is searchable across all 3,461 skills; use it to locate a skill before reading raw SKILL.md files.
- For a Hermes agent, copy the chosen SKILL.md into your skills directory rather than installing the whole 3,461-skill tree.
- Treat the safety-scan claim as a starting point, not a guarantee, and re-check imported skills you plan to run.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
