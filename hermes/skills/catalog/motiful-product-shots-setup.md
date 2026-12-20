---
title: "Product Shots Skills - E-Commerce Visuals Setup"
description: "motiful/product-shots: 2.0K combined installs across 7 listings; turn one product photo into a full e-commerce visual stack."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/motiful-product-shots-setup/"
robots: "index,follow"
last_updated: "2026-12-20"
tags: ["hermes skill", "agent skill", "skill setup", "e-commerce", "image generation", "amazon"]
---

# Product Shots Skills - Setup Guide

**Source:** [motiful/product-shots](https://www.skills.sh/motiful/product-shots) via skills.sh - 2.0K combined installs across 7 indexed listings; first seen Dec 20, 2026 (morning sweep)
**GitHub:** 205 stars, MIT license, `main` branch, last pushed 2026-06-08, seven skills at `skills/<name>/SKILL.md` each with a `references/` directory (83 files).
**Category:** E-commerce visual generation
**Quality Tier:** 🟢 Green. 7 of 7 sampled skills, 3 scanners each: 21 Pass, 0 Warn, 0 Fail.

Product Shots turns one product photo into a full e-commerce visual stack: Amazon-compliant main images, A+ detail-page modules, a nine-angle fashion-on-model lookbook, platform-native ads and social posts. The publisher, motiful, ships the pipeline as open-source Claude Code skills with no SaaS lock-in, aimed at cross-border sellers on Amazon, Shopify and TikTok Shop.

The suite is a router plus five specialist skills plus a shared engine. `product-shots` is the front-door intent router that clarifies underspecified requests through a four-stage state machine, injects platform and industry visual DNA, then dispatches to the right specialist. `product-shots-image-gen` is the unified image-generation backend that talks to OpenAI, Gemini and Flux model families through one parameterized script.

## Installation

```bash
npx skills add motiful/product-shots
```

Then configure the image backend that `product-shots-image-gen` reads its API key from:

```bash
export OMNIMAAS_API_KEY='sk-...'
export OMNIMAAS_BASE_URL='https://api.omnimaas.com/v1'
```

A file-based option exists for environments without environment variables:

```bash
echo "sk-..." > ~/.product_shots_imagegen_api_key
chmod 600 ~/.product_shots_imagegen_api_key
```

API keys are sent only through the Authorization header and are never logged or written to stdout. The README also documents a manual clone-and-symlink route for any Agent Skills harness root.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| product-shots-detail-page | 292 | Design Amazon A+ Content modules, hero banner to endorsement, with cross-module consistency. |
| product-shots-main-image | 290 | Design Amazon-compliant main images plus the seven secondary image types. |
| product-shots-social-post | 285 | Design platform-native social visuals for Instagram, TikTok, Facebook and more. |
| product-shots-multi-angle | 281 | Generate nine consistent multi-angle fashion-editorial portraits from one reference photo. |
| product-shots-ad-creative | 280 | Design ad creatives across eight platforms with per-platform style and banned-word filtering. |
| product-shots | 279 | Front-door router that clarifies requests and dispatches to a downstream specialist skill. |
| product-shots-image-gen | 272 | Unified image-generation engine dispatching to OpenAI, Gemini or Flux backends. |

No indexed listings fall below the threshold; all 7 appear above.

## Why This Matters for Hermes Agents

Cross-border listing production is a grind of ratio rules, white-background specs, safe zones and banned words, and sellers usually pay a closed SaaS or burn weeks tuning prompts by hand. Product Shots moves those rules upstream of the model as prompt fields, so compliance is a verifiable intermediate artifact rather than a post-render fix. That is the exact kind of deterministic, spec-driven work an agent skill does well.

The router design matters for Hermes. An underspecified request such as "make an ad for me" gets clarified through a bounded four-round state machine, then injected with platform and industry DNA before a single render is spent. The shared engine also auto-resizes oversized references and retries across providers, which keeps a long multi-image job from dying on one backend timeout.

The publisher's own framing is worth noting: the skills are the open-source surface of a commercial stack, so the community skills stay sharp while the heavier multi-SKU tooling stays behind a contact form. Nothing about installing these skills requires a paid account.

## Usage

| You say | What happens |
|---|---|
| "Amazon main image for this product" | Produces a compliant main image plus the six secondary types, white background auto-applied. |
| "Build an A+ detail page for this" | Generates hero banner, feature modules and lifestyle scenes with a consistent SKU. |
| "Get a nine-angle shoot of this dress" | Renders front, back, side and lifestyle angles with 14 identity anchors locked. |
| "Make cross-platform ad creatives for this" | Produces Meta, TikTok, Google and YouTube variants with platform style applied. |
| "Instagram and TikTok posts for this" | Produces feed, story and carousel visuals with the industry DNA preset. |
| "just generate: <prompt>" | Calls the image-gen engine directly for a raw generation without routing. |

## Verification

Confirm the router skill exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/motiful/product-shots/main/skills/product-shots/SKILL.md | head -12
```

After installing, run a single main-image request and confirm the output carries a pure-white background with no overlay text, which is the README's own compliance bar.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-20) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| product-shots-detail-page | Pass | Pass | Pass |
| product-shots-main-image | Pass | Pass | Pass |
| product-shots-social-post | Pass | Pass | Pass |
| product-shots-multi-angle | Pass | Pass | Pass |
| product-shots-ad-creative | Pass | Pass | Pass |
| product-shots | Pass | Pass | Pass |
| product-shots-image-gen | Pass | Pass | Pass |

The sample covers 7 of 7 indexed listings. All 21 verdicts are Pass across the three scanners; there are no Warns or Fails. The scripts send your image API key to whichever gateway you configure and run a generation script, so keep the key scoped and review the image-gen script before production use.

## Limitations

- Snapshot data, verified 2026-12-20: 1,979 combined installs across 7 indexed listings; 205 GitHub stars; MIT license; last pushed 2026-06-08. Counts drift over time.
- The README labels the project status alpha; platform specs and model endpoints can change, so re-check the per-skill `references/` before a large production run.
- Rendering costs money: every image goes through an OpenAI, Gemini, Flux or gateway backend you pay for, and there is no free local model fallback documented.
- The skills emit visuals, not copy or landing pages; the README is explicit that this is not a generic design tool.
- Model selection is partly automated, which means output style can vary between backends; the multi-angle identity anchors are tuned for fashion-on-model lookbooks and are weaker on non-apparel products.

## Related

- [MPSTATS Skills - Marketplace Analytics and Photo Editing](/hermes/skills/catalog/mpstats-io-claude-code-skills-setup)
- [StyleSeed Skills - Design Method Engine Setup](/hermes/skills/catalog/bitjaru-styleseed-setup)
- [ClaudeKit Skills - Full Stack Agent Toolkit](/hermes/skills/catalog/claudekit-skills-setup)
- [DaVinci Resolve Skills - Video Editing Skill Suite](/hermes/skills/catalog/davinci-resolve-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let the `product-shots` router clarify the request rather than calling a specialist directly on an underspecified ask.
- Set `OMNIMAAS_API_KEY` first; it is the preferred gateway and the engine falls back to OpenAI-SDK-compatible endpoints otherwise.
- Keep user copy verbatim in ad creatives; the banned-words filter is applied but your text is not rewritten.
- For apparel, lean on `product-shots-multi-angle`; for hard goods, the two-angle rotation is the documented fallback.
- Review one render at a small size before a full multi-image job to catch spec drift early.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
