---
title: "Agent Website Design Skills - Verification-First Toolkit"
description: "divyanshu-iitian/agent-website-design-skills: 0.7K combined installs across 9 listings; verification-first skills for web design, QA, accessibility."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/divyanshu-iitian-agent-website-design-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-22"
tags: ["hermes skill", "agent skill", "skill setup", "web design", "accessibility", "responsive", "seo"]
---

# Agent Website Design Skills - Setup Guide

**Source:** [divyanshu-iitian/agent-website-design-skills](https://www.skills.sh/divyanshu-iitian/agent-website-design-skills) via skills.sh - 0.7K combined installs across 9 indexed listings; first seen Dec 22, 2026 (morning sweep)
**GitHub:** 4 stars, MIT license, `main` branch, last pushed 2026-08-22, 9 skill directories at the repo root, each with a SKILL.md, an `agents/openai.yaml` and a `references/` file (42 files).
**Category:** Web design / frontend quality and accessibility
**Quality Tier:** 🟡 Yellow. 9 of 9 sampled skills, 3 scanners each: 26 Pass, 1 Warn, 0 Fail.

Agent Website Design Skills is a verification-first design toolkit for AI coding agents, aimed at Codex, Claude Code, Cursor, Copilot, Gemini CLI and OpenCode. Its premise is that AI can generate frontend code quickly, but the hard part is making the result specific, coherent, honest and verified in a browser rather than declared done from source alone.

The nine skills form a pipeline: web-visual-direction establishes art direction, web-design-system encodes it into tokens and components, landing-page-craft implements the page, responsive-ui-qa and conversion-accessibility-polish verify it across viewports and input modes, and technical-seo-discovery handles public discovery. Agentic-site-building and production-web-architecture cover the harder cases of building an AI site-builder or hardening a startup platform.

Every skill has a clear delivery contract, one-level references and explicit verification steps, and none ships executable code, telemetry or network calls. CI validates each skill, catalog entry and reference link.

## Installation

```bash
npx skills add divyanshu-iitian/agent-website-design-skills
```

Install one skill globally for Codex:

```bash
npx skills add divyanshu-iitian/agent-website-design-skills \
  --skill landing-page-craft \
  --agent codex \
  --global \
  --yes
```

Try a skill without installing, or list everything the CLI discovers:

```bash
npx skills use divyanshu-iitian/agent-website-design-skills@responsive-ui-qa
npx skills add divyanshu-iitian/agent-website-design-skills --list
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| responsive-ui-qa | 110 | Diagnose and verify responsive frontend defects across routes, states, viewports and input modes. |
| landing-page-craft | 109 | Design and implement a distinctive, conversion-focused landing or marketing page. |
| web-visual-direction | 99 | Define a distinctive, implementable visual direction before substantial frontend work. |
| web-design-system | 96 | Extract or refine an implementation-ready design system with tokens and component contracts. |
| conversion-accessibility-polish | 86 | Polish CTAs, forms and UX copy and fix accessibility without dark patterns. |
| product-motion-design | 54 | Design and audit purposeful motion for React, including GSAP and Three.js. |
| technical-seo-discovery | 53 | Diagnose and verify crawlability, indexability, canonicals and structured data. |
| production-web-architecture | 48 | Harden a startup web platform for scale, reliability, security and observability. |
| agentic-site-building | 44 | Harden an AI website-building agent with scoped edits and deterministic verification. |

No indexed listings fall below the threshold; all 9 appear above.

## Why This Matters for Hermes Agents

Frontend code is the easiest thing for an agent to produce and the easiest to get subtly wrong. These skills make verification part of the contract, not an afterthought: responsive QA requires before and after evidence, accessibility polish requires keyboard and contrast checks, and SEO discovery requires search-console evidence rather than assertions.

The design principles are worth copying directly into agent guidance: product before decoration, decisions before sections, root causes before patches, and evidence before "done". A Hermes agent with these loaded gains a consistent standard for when a UI change is actually finished.

The skills are also deliberately small, with one-level references and no executable code, which keeps them cheap to load and safe to run in a constrained agent context.

## Usage

| You say | What happens |
|---|---|
| "Design a landing page for this product" | Uses landing-page-craft to build a conversion path with an evidence map and CTA plan. |
| "The mobile layout overflows" | Uses responsive-ui-qa to reproduce the defect and fix it with before and after evidence. |
| "Audit this signup flow for accessibility" | Uses conversion-accessibility-polish for keyboard, contrast and dark-pattern checks. |
| "Set a visual direction before we build" | Uses web-visual-direction to establish typography, color and composition. |
| "Why is this page discovered but not indexed?" | Uses technical-seo-discovery to diagnose crawl and canonical issues. |
| "Add scoped edits to this AI builder" | Uses agentic-site-building for verifier-guided repair and safe previews. |

## Verification

Confirm a sample SKILL.md exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/divyanshu-iitian/agent-website-design-skills/main/responsive-ui-qa/SKILL.md | head -12
```

The repo ships a standard-library validator and a catalog check; run both locally:

```bash
python scripts/validate_repo.py
npx skills add . --list
```

## Security

skills.sh verdicts for sampled skills (verified 2026-12-22) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| responsive-ui-qa | Pass | Pass | Pass |
| landing-page-craft | Pass | Pass | Pass |
| web-visual-direction | Pass | Pass | Pass |
| web-design-system | Pass | Pass | Pass |
| conversion-accessibility-polish | Pass | Pass | Pass |
| product-motion-design | Pass | Pass | Pass |
| technical-seo-discovery | Pass | Pass | Warn |
| production-web-architecture | Pass | Pass | Pass |
| agentic-site-building | Pass | Pass | Pass |

All 9 indexed listings were sampled. Eight pass all three scanners; technical-seo-discovery carries a single Snyk Warn. There are no Fail results.

## Limitations

- Snapshot data, verified 2026-12-22: 699 combined installs across 9 indexed listings; 4 GitHub stars; MIT license; last pushed 2026-08-22. Counts drift over time.
- technical-seo-discovery carries a Snyk Warn; review its indexing checklist before relying on its conclusions.
- The skills are instruction-only and assume a frontend stack is already present; they do not ship runtime tooling.
- Accessibility guidance targets WCAG 2.2 while noting automated checks alone cannot establish conformance.
- The repo is small and early-stage (4 stars), so treat its guidance as a strong opinionated baseline rather than an ecosystem standard.

## Related

- [Julianromli Skills - Frontend and Product Craft](/hermes/skills/catalog/julianromli-ai-skills-setup)
- [OneWave Claude Skills - Business and Agent Skills Setup](/hermes/skills/catalog/onewave-claude-skills-setup)
- [Motion Design Skills - Web Animation and Remotion Setup](/hermes/skills/catalog/awesome-motion-design-agent-skills-setup)
- [AI Design Skills - Landing Pages and Figma](/hermes/skills/catalog/elayadesign-ai-design-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run responsive-ui-qa after landing-page-craft; the workflow explicitly pairs implementation with browser evidence.
- Use web-visual-direction before any substantial implementation so art direction precedes section building.
- Chain technical-seo-discovery last when public launch is in scope; it expects crawls and canonical evidence.
- Keep motion out of scope unless it is required; product-motion-design is meant to be applied only when motion is in the plan.
- Use `npx skills use <repo>@<skill>` to try a single skill without a full install.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
