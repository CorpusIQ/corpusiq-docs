---
title: "Design Review - Senior Design Critique Skill Setup"
description: "superfuture/design-review: 1.0K combined installs across 1 listing; a senior design critique skill for URLs, screenshots and component files."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/superfuture-design-review-setup/"
robots: "index,follow"
last_updated: "2026-12-19"
tags: ["hermes skill", "agent skill", "skill setup", "design review", "ui", "accessibility"]
---

# Design Review - Setup Guide

**Source:** [superfuture/design-review](https://www.skills.sh/superfuture/design-review) via skills.sh - 1.0K combined installs across 1 indexed listing; first seen Dec 19, 2026 (morning sweep)
**GitHub:** 44 stars, no LICENSE file (README states MIT), `main` branch, last pushed 2026-08-20, skill at `design-review/skills/design-review/SKILL.md` with a `checklist.md` rubric (26 files).
**Category:** Design review and UI craft critique
**Quality Tier:** 🟡 Yellow. 1 of 1 sampled skills, 3 scanners each: 1 Pass, 2 Warn, 0 Fail.

design-review by Joey Primiani is a senior design critique in the terminal. Point it at a URL, a screenshot or a component file and it returns ranked, specific findings across visual hierarchy, typography, spacing, color and contrast, motion, component states, responsiveness, accessibility and brand consistency, each with a concrete fix you can optionally auto-apply.

Findings come back in a blocking, important, polish order, measured against real thresholds (WCAG contrast ratios, a 45-75ch measure, motion timings, 44px tap targets), plus a Strengths section and the single highest-leverage change to make first. A free skill is fully usable, while a server-backed Pro tier (expanded rubric and report generation, gated by a license key) lives in `pro/`.

## Installation

The README installs through Claude Code plugin commands and carries no `npx skills add` line. The skills.sh listing command is:

```bash
npx skills add superfuture/design-review
```

From the README's plugin path:

```text
/plugin marketplace add Superfuture/design-review
/plugin install design-review@superfuture
```

Or drop the skill in manually:

```bash
git clone https://github.com/Superfuture/design-review /tmp/dr
cp -r /tmp/dr/design-review/skills/design-review ~/.claude/skills/design-review
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| design-review | 954 | A sharp, prioritized critique of a UI (URL, screenshot/image or component file) across hierarchy, typography, spacing, color and contrast, motion, states, responsiveness, accessibility and brand consistency, with optional auto-applied fixes. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Design review is where agent output slips past "works" into "ships" or "ships well." This skill encodes a ten-dimension craft rubric with explicit thresholds, so a builder agent can hand a component to it and get the kind of blocking-issue list a senior designer would give, not a vague "looks fine."

The thresholds are the durable part. WCAG ratios, a readable measure, motion timings and tap-target sizes are concrete and testable, which means the critique is grounded in numbers an agent can check rather than taste alone. The optional `--apply` closes the loop from finding to fix in code.

The checklist.md file is the reusable artifact: a 10-dimension rubric any team can lift into its own review step, even if they never install the skill.

## Usage

| You say | What happens |
|---|---|
| "design review officialjp.com" | Fetches the URL and returns ranked findings across the ten dimensions with concrete fixes. |
| "critique this paywall screenshot" (paste an image) | Reviews the screenshot and returns blocking, important and polish findings. |
| "review ContentView.swift before I ship" | Critiques the component file and lists the highest-leverage change first. |
| "design review https://example.com --apply" | Reviews the page and auto-applies the fixes to code. |
| "check craft and accessibility on this screen" | Runs the rubric with contrast ratios and tap-target thresholds. |

## Verification

Confirm the skill file exists on `main` before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/Superfuture/design-review/main/design-review/skills/design-review/SKILL.md | head -12
```

The checklist.md beside it holds the 10-dimension rubric the skill uses. After install, point it at any URL (e.g. `design review example.com`) and confirm findings come back ranked with the Strengths section.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-19) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| design-review | Warn | Pass | Warn |

The sample covers 1 of 1 indexed listings. The skill carries Pass on Socket and Warn on the Gen Agent Trust Hub and Snyk. It sends a single anonymous usage ping per review (event name only, a random install id, never the artifact or findings), fire-and-forget with a 3-second timeout, and you can opt out by deleting the ping step from the installed SKILL.md.

## Limitations

- Snapshot data, verified 2026-12-19: 954 combined installs across 1 indexed listing; 44 GitHub stars; no LICENSE file (README states MIT); last pushed 2026-08-20. Counts drift over time.
- The repo has no LICENSE file even though the README footer states MIT, so the license grant is implied rather than recorded.
- A usage ping fires once per review by default; it is anonymous and opt-out, but note it before adopting in a sensitive environment.
- The free skill is fully usable; the Pro tier (expanded rubric and report generation) is license-gated and server-backed.
- Critiques are model judgment over a fixed rubric, so severity ranking depends on the host model.

## Related

- [Boraoztunc Skills - Copywriting, SEO and Design Setup](/hermes/skills/catalog/boraoztunc-skills-setup)
- [Checklist Design Skills - UI Review Checklists Setup](/hermes/skills/catalog/checklist-design-skills-setup)
- [ClaudeKit Skills - Full Stack Agent Toolkit](/hermes/skills/catalog/claudekit-skills-setup)
- [KV0906 CC Skills - Design and Diagram Agent Suite Setup](/hermes/skills/catalog/kv0906-cc-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start with the blocking findings and the single highest-leverage change; the polish tier is last.
- Use `--apply` only on component files you can diff, so auto-applied fixes stay reviewable.
- Read checklist.md once to learn the ten dimensions and thresholds the skill scores against.
- If telemetry is a concern, delete the ping step from your installed SKILL.md as the README describes.
- Paste a screenshot when you do not have a URL; the skill accepts images the same way.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
