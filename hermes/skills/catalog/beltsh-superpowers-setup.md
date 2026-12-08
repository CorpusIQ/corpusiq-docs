---
title: "inference.sh Skills - AI Media and Agent Tools Setup"
description: "beltsh/superpowers: 3321.5K combined installs across 96 indexed listings; inference.sh skills for AI images, video, avatars, search, and agent tools."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/beltsh-superpowers-setup/"
robots: "index,follow"
last_updated: "2026-12-08"
tags: ["hermes skill", "agent skill", "skill setup", "ai media", "image generation", "video generation", "agent tools"]
---

# inference.sh Skills - Setup Guide

**Source:** [beltsh/superpowers](https://www.skills.sh/beltsh/superpowers) via skills.sh - 3321.5K combined installs across 96 indexed listings; first seen December 8, 2026 (Dec 8 morning sweep)

**GitHub:** [beltsh/superpowers](https://github.com/beltsh/superpowers), 8 stars, no LICENSE file (the README carries an MIT badge), branch main, last pushed 2026-11-26, not archived. Skills live under guides/<category>/<name>/SKILL.md, tools/<category>/<name>/SKILL.md, sdk/<name>/SKILL.md, and ui/<name>/SKILL.md; the repo also ships a .claude-plugin/ manifest, skills.sh.json, cli-install.md, and per-skill references/ and templates/ directories.

**Category:** AI media generation, agent tools, and workflow skills for the inference.sh CLI.

**Quality Tier:** 🟠 Orange. 26 Pass, 9 Warn, 1 Fail across 12 sampled skills; ai-image-generation carries a Snyk Fail.

The repo is named superpowers, but its content is inference.sh's skill set: image, video, and avatar generation, web search, browser automation, a Python executor, Remotion rendering, and product photography, all driven by the inference.sh CLI (belt). Install counts are heavily concentrated in the top four generation skills, at roughly 595K to 597K each, with a long tail of guide and model-specific skills in the tens of thousands and below. Despite the MIT badge in the README, the tree ships no LICENSE file, so the license state is unverified.

The suite spans four layout areas: tools/ (generation, LLM, search, browser, executor, audio, social), guides/ (design, video, writing, social, product, prompting, agent), sdk/ (JavaScript and Python SDKs with streaming and tool builders), and ui/ (agent, chat, tools, and widgets components). The README also documents a Claude Code plugin install path in addition to the skills CLI.

## Installation

The README documents installing from inference-sh/skills, the upstream repo this fork mirrors. Install all skills with the skills CLI:

```bash
npx skills add inference-sh/skills
```

Or install individual skills:

```bash
npx skills add inference-sh/skills@flux-image
npx skills add inference-sh/skills@google-veo
npx skills add inference-sh/skills@llm-models
npx skills add inference-sh/skills@web-search
```

As a Claude Code plugin:

```bash
/plugin install inference-sh
```

Or add the marketplace and install by name:

```bash
/plugin marketplace add inference-sh/skills
/plugin install inference-sh@inference-sh-skills
```

Manual copy is also documented:

```bash
cp -r tools/* ui/* sdk/* guides/* ~/.claude/skills/
```

Every generation skill calls the inference.sh CLI, so log in before use:

```bash
belt login
```

## What It Provides

Use For cells are name-level glosses drawn from each skill's own SKILL.md frontmatter and the README's Available Skills table; the model lists inside each skill drift over time.

| Skill | Installs | Use For |
|---|---|---|
| ai-video-generation | 597,301 | Generate videos with 40+ models (Veo, Seedance, Kling, HappyHorse, Wan, Grok). |
| ai-image-generation | 597,017 | Generate images with 50+ models (GPT-Image, FLUX, Gemini, Grok, Seedream, Reve). |
| ai-avatar-video | 595,517 | Talking-head avatar videos (P-Video-Avatar, OmniHuman, PixVerse) with TTS. |
| twitter-automation | 587,327 | Post, like, retweet, DM, and follow on X/Twitter via the API. |
| agent-browser | 112,512 | Browser automation: navigate, click, screenshot, and record video. |
| agent-tools | 74,903 | Run AI apps via the inference.sh CLI (images, video, LLMs, search, 3D). |
| infsh-cli | 74,058 | Run AI apps via the inference.sh CLI (images, video, LLMs, search, 3D). |
| python-executor | 73,778 | Sandboxed Python execution with NumPy, Pandas, Playwright, and 100+ libraries. |
| remotion-render | 73,774 | Render MP4 videos from React/Remotion TSX component code. |
| web-search | 73,476 | Web search and content extraction with Tavily and Exa. |
| character-design-sheet | 37,214 | Character consistency across AI images with reference sheets and LoRA. |
| app-store-screenshots | 37,211 | App Store and Google Play screenshots with exact platform specs. |
| competitor-teardown | 37,211 | Competitor analysis guide for product teardowns. |
| landing-page-design | 36,974 | Landing page design guide. |
| image-to-video | 36,972 | Convert stills to video with model selection and motion prompting. |
| product-photography | 36,917 | AI product photography with studio lighting and packshot conventions. |
| product-hunt-launch | 36,916 | Product Hunt launch guide. |
| storyboard-creation | 36,675 | Storyboard creation guide for video. |
| video-ad-specs | 36,673 | Video ad specification guide. |
| youtube-thumbnail-design | 36,671 | YouTube thumbnail design guide. |
| gpt-image | 7,456 | Generate and edit images with OpenAI GPT-Image-2.6. |
| happyhorse | 7,456 | Video generation and editing with Alibaba HappyHorse 1.0. |
| p-video | 7,441 | Video generation with Pruna P-Video 2 and WAN models. |
| p-video-avatar | 7,441 | Talking-head avatars with Pruna P-Video-Avatar and built-in TTS. |
| p-image | 7,441 | Image generation with Pruna P-Image models. |
| seedance | 7,426 | Video generation with ByteDance Seedance 2.5 (with synchronized audio). |
| academic-research | 4,314 | Research across arXiv, bioRxiv, chemRxiv, Internet Archive, and You.com. |
| ai-3d-generation | 4,311 | 3D generation with Tripo, Meshy, Hunyuan 3D, Rodin, rigging, and PBR. |
| claude | 4,286 | Single-model LLM guide for Claude. |
| image-editing | 4,260 | Erase, expand, replace backgrounds, and product shots (Bria, Reve, Phota). |
| kling | 4,245 | Kling V4 video, avatar, lip-sync, and try-on. |
| heygen | 4,245 | Avatar video, translation, and voice clone with HeyGen. |
| gemini | 4,243 | Single-model LLM guide for Gemini. |
| gpt | 4,243 | Single-model LLM guide for GPT. |
| pixverse | 4,229 | PixVerse V6 video: extend, fusion, modify, and lip-sync. |
| runway | 4,213 | Runway Gen-4.5, Aleph, and Act-Two. |
| video-enhancement | 4,194 | Topaz upscaling, denoise, frame interpolation, and background removal. |

The remaining 59 indexed listings range from 16 to 19 installs.

## Why This Matters for Hermes Agents

This is the largest single-publisher skill distribution in the catalog by install count, which makes it a reference for how a commercial AI platform packages its capabilities as agent skills. The generation trio (ai-image-generation, ai-video-generation, ai-avatar-video) shows a consistent pattern: one skill per capability, with model selection delegated to the CLI rather than hardcoded, so the skill stays current as models change. The agent-tools and infsh-cli skills expose the same backend as a general-purpose runner, which is the pattern to copy when you want one skill to cover a whole product surface. The browser, web-search, and python-executor skills round out the agent loop with the retrieval, interaction, and compute legs most agent builds need. The guides/ layer is the less-obvious asset: design, video, writing, social, and product playbooks that encode production conventions (app-store specs, ad specs, packshot photography) rather than raw generation. For builders, the repo is a worked example of layering a thin CLI client over a hosted model marketplace, with the SDKs showing how to move from skills to code.

## Usage

| You say | What happens |
|---|---|
| Generate a product video | ai-video-generation selects a model (Veo, Kling, Seedance) and calls it via belt. |
| Create a set of brand images | ai-image-generation routes to GPT-Image, FLUX, or Gemini. |
| Make an avatar talking head | ai-avatar-video uses P-Video-Avatar with built-in TTS. |
| Search the web for research | web-search queries Tavily or Exa and returns extracted content. |
| Scrape and screenshot a page | agent-browser navigates, interacts, and records video. |
| Run a data script | python-executor runs sandboxed Python with NumPy, Pandas, and Playwright. |
| Render a motion graphic from React | remotion-render turns TSX component code into an MP4. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/beltsh/superpowers/main/README.md | head -40
curl -sL https://raw.githubusercontent.com/beltsh/superpowers/main/tools/video/ai-video-generation/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/beltsh/superpowers
```

The README, the ai-video-generation SKILL.md, and the skills.sh source page all resolve (the two raw files and the source page return 200). The tree also ships per-skill references/ and templates/ directories for agent-browser and the SDKs, which the top-level README does not enumerate.

## Security

skills.sh verdicts for sampled skills (verified December 8, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| ai-video-generation | Pass | Pass | Pass |
| ai-image-generation | Pass | Pass | Fail |
| ai-avatar-video | Pass | Pass | Warn |
| twitter-automation | Pass | Pass | Warn |
| agent-browser | Pass | Warn | Warn |
| agent-tools | Pass | Pass | Warn |
| infsh-cli | Pass | Pass | Warn |
| python-executor | Pass | Pass | Warn |
| remotion-render | Pass | Pass | Warn |
| web-search | Pass | Pass | Warn |
| character-design-sheet | Pass | Pass | Pass |
| app-store-screenshots | Pass | Pass | Pass |

26 Pass, 9 Warn, and 1 Fail across the 36 verdict cells. ai-image-generation carries the only Fail (Snyk); agent-browser carries the only Socket Warn, and the remaining Warns are all Snyk. Only 12 of 96 listings were sampled.

## Limitations

- Snapshot data, verified December 8, 2026: 3,321,529 combined installs across 96 indexed listings; 8 GitHub stars; no LICENSE file; last pushed 2026-11-26. Counts drift over time.
- The repo is named superpowers but ships inference.sh's skill set, and the README's install commands point at the upstream inference-sh/skills repo, not this fork.
- No LICENSE file exists in the tree despite the MIT badge in the README; treat the licensing as unverified.
- Only 12 of 96 listings carry a skills.sh security verdict; the remaining 84 are unscanned.
- Install counts are heavily concentrated in the top four generation skills (about 595K to 597K each); most of the 59 tail listings sit at 16 to 19 installs.
- Several listings (image-to-video, product-photography, and the model-specific skills) are documented only in their own SKILL.md files, not the README's Available Skills table.

## Related

- [Superpowers - Agentic Skills Framework & Development](/hermes/skills/catalog/superpowers-setup)
- [PixVerse Skills - Image and Video Generation Setup](/hermes/skills/catalog/pixverseai-skills-setup)
- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install from inference-sh/skills with the README's own command; the fork mirrors it but the CLI and plugin marketplace resolve upstream.
- Run belt login before any generation skill; every tool skill calls the inference.sh CLI.
- Install specific skills only (npx skills add inference-sh/skills@flux-image) for a lean set instead of all 96 listings.
- Pair ai-image-generation with remotion-render when you need stills plus programmatic motion rather than one model for both.
- Confirm model availability in the raw SKILL.md before relying on a model-specific skill; the model lists drift.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
