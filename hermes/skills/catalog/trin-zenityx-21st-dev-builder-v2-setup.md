---
title: "21st.dev Web Builder v2 - Website Building Skill Setup"
description: "trin-zenityx/21st-dev-builder-v2: 0.5K combined installs across 1 listing; Claude Code skill for building websites from 21st.dev shadcn/ui components."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/trin-zenityx-21st-dev-builder-v2-setup/"
robots: "index,follow"
last_updated: "2026-12-31"
tags: ["hermes skill", "agent skill", "skill setup", "21st.dev", "shadcn ui", "react", "tailwind"]
---

# 21st.dev Web Builder v2 - Setup Guide

**Source:** [trin-zenityx/21st-dev-builder-v2](https://www.skills.sh/trin-zenityx/21st-dev-builder-v2) via skills.sh - 0.5K combined installs across 1 indexed listing; first seen Dec 31, 2026 (evening sweep)
**GitHub:** 3 stars, no LICENSE file, `main` branch, last pushed 2026-03-12, a single root `SKILL.md` with a `references/component-catalog.md`, an `evals/` folder and a `trigger-eval.json` manifest, 5 files.
**Category:** Web frontend and UI component development (21st.dev shadcn/ui React Tailwind components)
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 1 Warn, 1 Fail.

trin-zenityx/21st-dev-builder-v2 is a single Claude Code skill that teaches an agent how to build production websites from the 21st.dev component marketplace, the largest catalog of shadcn/ui-based React Tailwind components with 1,400+ components. The skill wraps an eight-phase workflow: project setup, requirement analysis, live component discovery, analysis and selection, build-versus-install decisions, installation with post-install compatibility fixes, page composition, customization and verification.

The skill is notable for its anti-AI-design rules. It bans Sparkles, Stars and Wand icons and purple-by-default color choices, and ships an industry-specific color table that maps ten product categories to recommended primary colors. It also carries eight documented post-install compatibility fixes for common issues such as render-prop conflicts, invisible cards, broken gradients and z-index traps.

## Installation

The GitHub README installs the skill by cloning the repository and copying the folder into the Claude Code skills directory:

```bash
git clone https://github.com/trin-zenityx/21st-dev-builder-v2.git
cp -r 21st-dev-builder-v2 ~/.claude/skills/21st-dev-builder-v2
```

A `.skill` file, when present, installs directly in Claude Code. The skills.sh listing command is `npx skills add trin-zenityx/21st-dev-builder-v2`; the GitHub README carries no `npx skills add` line. After installing, start a new Claude Code session and ask for a 21st.dev page to confirm the skill activates.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| 21st-dev-builder-v2 | 484 | Build production websites from 21st.dev shadcn/ui React Tailwind components: discover components live, install them with npx shadcn@latest add, apply eight post-install compatibility fixes, compose pages, customize with industry-specific colors, and verify the build. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

21st.dev is a large component marketplace, and the failure mode for an agent is guessing: inventing components that do not exist, picking ones that clash visually, or leaving post-install bugs unfixed. This skill replaces that guessing with a live-discovery workflow, so a Hermes agent browses the current catalog instead of relying on memory, and an eight-step pipeline that ends in a build, visual inspection and responsiveness check.

The anti-AI-design rules are the standout for builders who want output that does not look machine-generated. The skill forbids Sparkles and Stars icons and a default purple palette, and maps ten product categories to industry-appropriate primary colors, so a landing page reads as human-crafted rather than templated. The eight post-install fixes address concrete integration problems such as invisible cards, gradient failures and z-index traps that otherwise waste review cycles.

## Usage

| You say | What happens |
|---|---|
| "Build a SaaS landing page using 21st.dev" | Loads the skill, plans hero, pricing and testimonials, discovers matching components and composes the page. |
| "Find hero components for a fintech landing page" | Browses 21st.dev categories live and returns the best hero candidates with a selection rationale. |
| "Add a pricing section from 21st to my Next.js app" | Installs the pricing component and applies the post-install compatibility fixes. |
| "Help me set up the 21st.dev MCP server" | Walks through the MCP setup instructions in the skill. |
| "Why does my testimonial card look invisible?" | Applies the documented fix for invisible cards from subtle gradients and edge fades. |
| "Make this site look less AI-generated" | Applies the anti-AI rules: no Sparkles or purple defaults, industry colors and a hero quality checklist. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/trin-zenityx/21st-dev-builder-v2/main/SKILL.md | head -20
```

After installing, confirm the skill appears in `~/.claude/skills/21st-dev-builder-v2/` and read the SKILL.md frontmatter for the trigger wording.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-31) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| 21st-dev-builder-v2 | Pass | Warn | Fail |

The single indexed listing reads Pass on Gen Agent Trust Hub, Warn on Socket and Fail on Snyk. Only 1 of 1 listing is sampled, so treat the Snyk Fail as a single data point and re-check the skills.sh security page before production use.

## Limitations

- Snapshot data, verified 2026-12-31: 484 combined installs across 1 indexed listing; 3 GitHub stars; no LICENSE file; last pushed 2026-03-12. Counts drift over time.
- The repository carries no LICENSE file even though the README's license section states MIT; treat licensing as unverified.
- The repository was last pushed 2026-03-12 and has 3 stars, so it is a small, lightly-maintained single-skill project.
- A single indexed listing means a single sampled security verdict; the sample is too small to generalize.
- The skill is packaged as a Claude Code skill and tested through Claude Code; other agent hosts are not documented.

## Related

- [21st.dev Skills - Registry and UI Build Setup](/hermes/skills/catalog/21st-dev-skill-setup)
- [MattBX shadcn Skills - Discovery and Review Setup](/hermes/skills/catalog/mattbx-shadcn-skills-setup)
- [Magic UI - Animated React Component Skill Setup](/hermes/skills/catalog/magicuidesign-magicui-setup)
- [Animate UI - Animated Components Setup](/hermes/skills/catalog/imskyleen-animate-ui-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install only the single skill; it activates on requests that mention 21st.dev or 21st.
- Ask for the page you want, not the skill name; mention 21st.dev so the skill triggers.
- Approve the component selection before installation; a typical page installs two to three complex components and writes the simple sections custom.
- Always verify components are visible after install; subtle gradients and edge fades cause invisible cards.
- Use rgba or hex values for custom gradients; oklch renders poorly inside CSS gradient contexts.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
