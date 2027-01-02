---
title: "Punk Posters - Visual Generation Skills Setup"
description: "adrianpunk/punk-posters: 0.3K combined installs across 3 listings; cover, avatar and IP video cover generation from a shared style library."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/adrianpunk-punk-posters-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "image generation", "covers", "avatars"]
---

# Punk Posters - Setup Guide

**Source:** [adrianpunk/punk-posters](https://www.skills.sh/adrianpunk/punk-posters) via skills.sh - 0.3K combined installs across 3 indexed listings; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 1,566 stars, NOASSERTION on GitHub (dual-track license: free personal non-commercial use under the Punk Skill Personal Use License 1.0, paid written license for commercial use), `main` branch, last pushed 2026-12-08, one skill per top-level folder (skills/<skill>/SKILL.md with references and a large style library), 238 files.
**Category:** Visual generation (cover images, avatars and IP video covers from a shared Punk style library)
**Quality Tier:** 🟠 Orange. 3 of 3 sampled skills, 3 scanners each: 8 Pass, 0 Warn, 1 Fail.

Punk Skill is a set of visual generation skills for AI agents. punk-cover turns articles, notes, posts and topic drafts into localized cover images; punk-avatar turns photos of people, pets or objects into avatar images, pet keepsake cards and surreal paper-art portraits; punk-ip-video-cover extracts four colors from an uploaded portrait, cuts out the person and composes a Xiaohongshu personal-IP video cover.

All three draw from a shared style library with dozens of named styles and their own reference files. From version 2.0.0 the source is public and free for personal non-commercial use, but any commercial use requires a written paid license from the author; earlier MIT-licensed versions stay MIT.

## Installation

The README carries no `npx skills add` command. It directs you to ask the agent to install the full set from the GitHub URL (github.com/adrianpunk/Punk-Skill), then invoke skills with `Use $punk-cover`, `Use $punk-avatar` or `Use $punk-ip-video-cover`. The skills.sh listing command is:

```bash
npx skills add adrianpunk/punk-posters
```

The skills.sh source uses lowercase adrianpunk/punk-posters, while the GitHub repository is adrianpunk/Punk-Skill.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| punk-cover | 133 | Generate localized cover images and reusable prompts from the shared style library for articles and social platforms, resolving unsupported ratios to the closest supported one. |
| punk-avatar | 109 | Generate avatar images, surreal paper-art portraits and reusable prompts for people, pets and objects. |
| punk-ip-video-cover | 24 | Extract four colors from an uploaded portrait, cut out the person and compose a Xiaohongshu personal-IP video cover with font, material and decor styles. |

No indexed listings fall below the threshold; all 3 appear above.

## Why This Matters for Hermes Agents

Social and content platforms each need their own cover format, and a model that improvises one gets the ratio, safe area and language wrong. These skills encode that knowledge: punk-cover maps each platform to a supported ratio and falls back to the closest one when the image tool cannot hit it, and it reports the fallback instead of silently cropping.

The style library is the reusable asset. Instead of rewriting a style description per request, the skill compiles a named style atom into a prompt, so the same look is reproducible across covers, avatars and video covers. For builders shipping localized content, the skills switch between Chinese and English modes based on the host language or an explicit request.

The license is the one hard constraint to carry: personal non-commercial use is free, but commercial or client work needs a written paid license, so treat it as source-available rather than a standard permissive license.

## Usage

| You say | What happens |
|---|---|
| "Make a cover for this article" | Loads punk-cover, picks a style and generates the cover or a reusable prompt. |
| "Create an avatar from this photo" | Loads punk-avatar and generates an avatar from a person, pet or object. |
| "Make a Xiaohongshu IP video cover from this portrait" | Loads punk-ip-video-cover, extracts four colors, cuts out the person and composes the cover. |
| "Generate only the prompt, not the image" | Loads punk-cover in prompt-only mode and returns the compiled prompt. |
| "Make an Instagram Reels cover in Minimal Light Tech style" | Loads punk-cover in English mode and applies the named style. |

## Verification

Confirm two skill files exist on the `main` branch of the GitHub repository before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/adrianpunk/Punk-Skill/main/skills/punk-cover/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/adrianpunk/Punk-Skill/main/skills/punk-avatar/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| punk-cover | Pass | Pass | Fail |
| punk-avatar | Pass | Pass | Pass |
| punk-ip-video-cover | Pass | Pass | Pass |

The sample covers all 3 indexed listings with 8 Pass, 0 Warn and 1 Fail across the three scanners. The single Fail cell lands in punk-cover (Snyk); the other two skills pass all three scanners.

## Limitations

- Snapshot data, verified 2027-01-01: 266 combined installs across 3 indexed listings; 1,566 GitHub stars; NOASSERTION; last pushed 2026-12-08. Counts drift over time.
- The skills.sh listing is adrianpunk/punk-posters while the GitHub repository is adrianpunk/Punk-Skill, so install and raw URLs use different names.
- punk-cover carries a Snyk Fail verdict, the only Fail in the sample; re-check its security page before production use.
- The license is dual-track: personal non-commercial use is free, but commercial, marketing or client use requires a written paid license.
- punk-ip-video-cover's description and style catalog are written in Chinese; this guide summarizes them in English.
- Each skill ships a large style library of examples and reference files, most of which are not part of the runtime logic.

## Related

- [Qiaomu Mondo Poster Design - Poster Generation Setup](/hermes/skills/catalog/joeseesun-qiaomu-mondo-poster-design-setup)
- [OpenArt AI Skills - Video and Image Generation Setup](/hermes/skills/catalog/openart-ai-skills-setup)
- [Bria AI Skill - Controllable Image Generation Setup](/hermes/skills/catalog/bria-ai-bria-skill-setup)
- [Claude Image Generation Skills Setup](/hermes/skills/catalog/hassancs91-claude-image-generation-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Specify the platform and style up front so the skill picks the right ratio and style atom instead of guessing.
- Ask for prompt-only output when you want to review the compiled prompt before generating the image.
- The image tool supports a fixed set of ratios; the skill falls back to the closest supported one and says so.
- Confirm commercial licensing before using these skills in any client or marketing work.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
