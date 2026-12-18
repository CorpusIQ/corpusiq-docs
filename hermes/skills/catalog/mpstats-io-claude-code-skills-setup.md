---
title: "MPSTATS Skills - Marketplace Analytics and Photo Editing"
description: "mpstats-io/claude-code-skills: 1.5K combined installs across 2 listings; MPSTATS marketplace analytics and AI product imagery for sellers."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mpstats-io-claude-code-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "e-commerce", "marketplace analytics", "product imagery"]
---

# MPSTATS Skills - Setup Guide

**Source:** [mpstats-io/claude-code-skills](https://www.skills.sh/mpstats-io/claude-code-skills) via skills.sh - 1.5K combined installs across 2 indexed listings; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 14 stars, MIT license, `main` branch, last pushed 2026-05-27, two skills at `mpstats/SKILL.md` and `photo-editor/SKILL.md`, each with `scripts/`, `references/` and `config/` directories (68 files).
**Category:** E-commerce marketplace analytics and AI product imagery
**Quality Tier:** 🟠 Orange. 2 of 2 sampled skills, 3 scanners each: 3 Pass, 1 Warn, 2 Fail.

MPSTATS publishes two skills over its marketplace analytics API, aimed at Wildberries, Ozon and Yandex Market sellers. The mpstats skill is a full reference for the MPSTATS API: category, niche, brand and seller analytics, SKU-level sales history and stock positions, period comparisons and seasonality, with 122 endpoints and 30+ ready shell scripts. The photo-editor skill generates marketplace card visuals through the MPSTATS Photo Editor API: photoshoots, infographics, background removal and replacement, recoloring, upscaling and in-action scenes, plus prompt-based edits with reference images.

Both skills share the same structure: a SKILL.md as the entry-point index, a scripts/ directory of bash calls the agent runs directly, a references/ directory loaded on demand, and a config/ directory for the token. The README is written in Russian but the skill names, commands and API structure are language-neutral. The two-step pipelines (test then generate) in photo-editor are wrapped into a single auto command.

## Installation

The repo README gives the install command directly:

```bash
npx skills add https://github.com/mpstats-io/claude-code-skills -y -g
```

Both skills need an MPSTATS API token, obtained from the user panel at mpstats.io/userpanel (API token block). The mpstats skill reads the token from the `MPSTATS_TOKEN` environment variable; the photo-editor skill sends it as the `X-Mpstats-TOKEN` header and stores it in `photo-editor/config/.env`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| mpstats | 780 | MPSTATS marketplace analytics: Wildberries, Ozon and Yandex Market category, niche, brand and seller data, SKU sales history, stock positions, period comparison and seasonality, plus branded analytical reports. |
| photo-editor | 673 | AI product imagery for marketplace cards: photoshoots, infographics, background removal and replacement, recoloring, upscaling, in-action scenes and prompt-based edits. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

Marketplace analytics work is mostly repetitive API calls: pull a category, compare sellers, dump SKU history, format a report. The mpstats skill encodes those as 30+ ready shell scripts the agent invokes instead of writing code each time, with a references/ directory that keeps the full endpoint contracts available without loading them all into context.

The photo-editor skill shows the other half of the loop: turning that product data into card-ready visuals. Its two-step pipelines (test then generate) are collapsed into an auto command, so an agent gets a final image in one call rather than orchestrating a preview round trip.

For a Hermes builder the useful pattern is the layered layout: a small SKILL.md index, scripts for the hot path, and references loaded only when a specific endpoint or design stage is needed. That keeps context small while the full API surface stays reachable.

## Usage

| You say | What happens |
|---|---|
| "Analyze the Ozon category for coffee grinders" | Runs the Ozon category script and returns sales, revenue and trend data. |
| "Compare these two Wildberries sellers" | Uses the wb-compare script to diff seller performance. |
| "Show SKU history and stock by warehouse for this product" | Pulls SKU-level history and warehouse stock via the wb-sku and wb-warehouses scripts. |
| "Generate a photoshoot for this product in a studio style" | Runs the photo-editor photoshoot script (1 to 8 frames) with the chosen style and sizes. |
| "Remove the background and put this product on a white studio backdrop" | Calls background removal then background replacement. |
| "Make an infographic card for this WB listing" | Runs the infographics script against the listing's product images. |

## Verification

Confirm both skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mpstats-io/claude-code-skills/main/mpstats/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/mpstats-io/claude-code-skills/main/photo-editor/SKILL.md | head -12
```

After installing, set `MPSTATS_TOKEN` for the mpstats skill and place the token in `photo-editor/config/.env` for the photo-editor skill, then run a low-cost request (a category list) to confirm the token works before any billable call.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| mpstats | Pass | Pass | Fail |
| photo-editor | Pass | Warn | Fail |

The sample covers 2 of 2 indexed listings. Both listings carry a Snyk Fail, and photo-editor also carries a Socket Warn; both Pass on the Gen Agent Trust Hub. The scripts make network calls to the MPSTATS API with your token, so review the shell scripts before running them and keep the token out of chat and commit history.

## Limitations

- Snapshot data, verified 2026-12-17: 1,453 combined installs across 2 indexed listings; 14 GitHub stars; MIT license; last pushed 2026-05-27. Counts drift over time.
- The README is written in Russian; the skill index and scripts are the more reliable reference for non-Russian speakers.
- Every request needs an MPSTATS API token and spends account quota; the photo-editor token travels in the `X-Mpstats-TOKEN` header.
- Both listings carry a Snyk Fail; review the scripts and the security pages before production use.
- The repo is framed as Claude Code skills, but the SKILL.md and shell-script layer is readable by any SKILL.md-capable agent.

## Related

- [Nexscope E-Commerce Skills - Shopify, Etsy, TikTok](/hermes/skills/catalog/nexscope-ecommerce-skills-setup)
- [Shopify Admin Skills - Store Operations and Routines Setup](/hermes/skills/catalog/40rty-ai-shopify-admin-skills-setup)
- [Selofy Shopify Skill Hub - Store SEO Setup](/hermes/skills/catalog/lvsao-shopify-skill-hub-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Use the category-list and account-limits scripts first; they are cheap and confirm the token and quota before heavier calls.
- Keep the token in `config/.env` and pass it via the documented header or environment variable; never echo the value.
- The references/ files are the detailed API contracts; load a specific one only when the script output needs explaining.
- For photo-editor, prefer the auto command over the manual test then generate pair when you want a final result in one step.
- Pin the script you call (for example wb-sku vs ozon-sku) so marketplace-specific field differences do not leak between platforms.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
