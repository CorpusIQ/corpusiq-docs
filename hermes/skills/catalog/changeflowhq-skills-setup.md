---
title: "Changeflow Skills - Animator and Stealth Browser Setup"
description: "changeflowhq/skills: 0.4K combined installs across 4 listings; HTML-CSS video animator, QMD search, stealth browser and skill-building meta skill."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/changeflowhq-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "animation", "browser automation", "semantic search", "skill authoring"]
---

# Changeflow Skills - Setup Guide

**Source:** [changeflowhq/skills](https://www.skills.sh/changeflowhq/skills) via skills.sh - 0.4K combined installs across 4 indexed listings; first seen Dec 16, 2026 (evening sweep)
**GitHub:** 8 stars, MIT license, `master` branch (not main), last pushed 2026-02-10, skills at skills/<name>/SKILL.md.
**Category:** Animation, browser automation, semantic search and skill authoring
**Quality Tier:** 🟠 Orange. 4 of 4 sampled skills, 3 scanners each: 6 Pass, 1 Warn, 2 Fail.

changeflowhq/skills is a collection of four Claude Code skills. stealth-browser drives a real Chrome install invisibly over the Chrome DevTools Protocol when WebFetch is blocked; animator turns HTML/CSS/JS into short 30fps mp4 videos; qmd adds local semantic search over markdown knowledge bases; building-skills is the meta-skill for creating and validating Claude Code skills.

The repo ships on the master branch and installs as one unit. Two of the four skills fail at least one security scanner, and stealth-browser could not be parsed by any of the three scanners, so review the verdicts before production use.

## Installation

```bash
npx skills add changeflowhq/skills
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| stealth-browser | 332 | Drive real Chrome invisibly via CDP when WebFetch fails or is blocked (403, 429, Cloudflare); form filling, clicking, screenshots and dynamic-content scraping. |
| animator | 25 | Create short mp4 videos from HTML/CSS/JS; frame-by-frame 30fps capture with Playwright plus ffmpeg. |
| qmd | 24 | Local semantic search over markdown knowledge bases using qmd: BM25 keyword search plus vector embeddings with hybrid rerank. |
| building-skills | 18 | Create, restructure and validate Claude Code skills: frontmatter, progressive disclosure, credentials and self-learning. |

No indexed listings fall below the threshold; all 4 appear above.

## Why This Matters for Hermes Agents

Three of these skills fill gaps agents hit daily: WebFetch gets blocked by Cloudflare or bot protection, knowledge bases grow too big to grep, and demo content needs to move. stealth-browser is a fallback that drives the user's real Chrome hidden so sites see a normal browser; qmd indexes markdown with BM25 plus vector embeddings so answers come from a search rather than a context dump; animator renders CSS animations deterministically into video.

building-skills matters in a different way: it encodes the skill-authoring pattern itself, with a validator and an init script, so the other skills in the suite stay well-formed. Together the four form a small self-reinforcing toolkit for scraping, search, motion and meta-work.

## Usage

| You say | What happens |
|---|---|
| `Search my notes for the meeting about pricing.` | qmd runs a hybrid BM25 plus vector search over the indexed markdown and returns ranked matches. |
| `Make a 10-second product demo from this HTML/CSS animation.` | animator captures frames at 30fps with Playwright and stitches them into an h264 mp4 via ffmpeg. |
| `WebFetch is blocked by Cloudflare; scrape the page anyway.` | stealth-browser launches your real Chrome hidden and drives it over CDP. |
| `Create a new Claude Code skill with the right structure.` | building-skills scaffolds the directory, frontmatter and validator. |
| `Validate my skill's frontmatter and layout.` | building-skills runs the validator and flags common mistakes. |

## Verification

Probe the SKILL.md files before installing. Both entrypoints return 200 on the `master` branch (note: master, not main):

```bash
curl -fsSL https://raw.githubusercontent.com/changeflowhq/skills/master/skills/animator/SKILL.md | head -20
curl -fsSL https://raw.githubusercontent.com/changeflowhq/skills/master/skills/stealth-browser/SKILL.md | head -20
```

Each skill also ships a README or references under skills/<name>/, and stealth-browser bundles a Chrome profile with uBlock Origin Lite plus hook scripts for the WebFetch fallback.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| stealth-browser | not parsed | not parsed | not parsed |
| animator | Fail | Pass | Pass |
| qmd | Fail | Pass | Warn |
| building-skills | Pass | Pass | Pass |

The sample covers 4 of 4 indexed listings. animator and qmd both Fail the Gen Agent Trust Hub scanner, and qmd also carries Warn on Snyk; building-skills passes all three. stealth-browser returned not parsed on all three scanners, so it has no verdict to review.

## Limitations

- Snapshot data, verified 2026-12-16: 399 combined installs across 4 indexed listings; 8 GitHub stars; MIT; last pushed 2026-02-10. Counts drift over time.
- stealth-browser returned not parsed on all three security scanners, so its verdict is unknown; audit its bundled browser profile manually before use.
- animator and qmd both Fail the Gen Agent Trust Hub scanner.
- stealth-browser is macOS only and bundles a Chrome profile with third-party extensions (uBlock Origin Lite), which adds repo size and vendored code.
- The default branch is master, not main; keep that in any raw GitHub path.
- The repo was last pushed 2026-02-10 and has not seen recent activity.

## Related

- [QMD Skills - Local Markdown Search Engine Setup](/hermes/skills/catalog/tobi-qmd-setup)
- [LiarJS Skills - Browser Fingerprint & Playwright Stealth](/hermes/skills/catalog/liarjs-fingerprint-skills-setup)
- [Remotion Framework Skills - Programmatic Video Setup](/hermes/skills/catalog/remotion-framework-skills-setup)
- [skill-creator - Anthropic's Skill Creation Framework](/hermes/skills/catalog/skill-creator-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Adopt qmd's CLAUDE.md integration pattern so Claude searches before answering on large knowledge bases.
- stealth-browser learns which domains block and skips straight to stealth on future requests.
- Use animator's renderFrame() callback for JS-driven animation, not just CSS easing.
- Keep building-skills' LEARNED.md consolidation under 50 lines so the meta-skill stays light.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
