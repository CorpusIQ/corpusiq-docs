---
title: "Accessibility Skills - WCAG 2.2 Agent Skill Suite Setup"
description: "mgifford/accessibility-skills: 5.8K combined installs across 32 listings; WCAG 2.2 skills for keyboard, forms, contrast, alt text and plain language."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/mgifford-accessibility-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "accessibility", "wcag", "a11y"]
---

# Accessibility Skills - Setup Guide

**Source:** [mgifford/accessibility-skills](https://www.skills.sh/mgifford/accessibility-skills) via skills.sh - 5.8K combined installs across 32 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 70 stars, AGPL-3.0 license, `main` branch, last pushed 2026-12-25, one skill per top-level folder (`skills/<topic>/SKILL.md` with a `SYNC.md`), 749 files.
**Category:** Web accessibility (WCAG 2.2 AA conformance, testing, topic-specific patterns)
**Quality Tier:** 🟡 Yellow. 20 of 32 sampled skills, 3 scanners each: 46 Pass, 14 Warn, 0 Fail.

The mgifford/accessibility-skills repository is a collection of Claude Skills that mirror the ACCESSIBILITY.md best-practice guides. Each skill distills a full accessibility example into agent-actionable rules for a specific WCAG topic: keyboard operability, forms, color contrast, plain language, alt text, SVG, tables and more. The canonical `examples/` file stays the source of truth; the skills keep an agent pointed at the distilled rules.

The suite spans 32 indexed listings, from project-wide governance (`accessibility-general`) down to narrow topics such as tooltips, charts and ARIA live regions. Several skills carry negative guardrails against unsupported conformance claims, disability inference and automatic AAA downgrades, backed by a repo-local evaluation harness under `evals/`.

## Installation

The skills CLI installs one skill, several, or the full set; skills land in the project's local `skills/` directory so any agent can find them:

```bash
npx skills add mgifford/accessibility-skills --skill forms
npx skills add mgifford/accessibility-skills --skill forms --skill keyboard
npx skills add mgifford/accessibility-skills
```

No prebuilt `.skill` archive is published on the default branch. For Claude Code, build one from the checkout you audited (`cd skills && zip -r light-dark-mode.skill light-dark-mode/`, then copy it into `~/.claude/skills/`). For claude.ai, copy the `SKILL.md` text into Project instructions. For other agents, reference `skills/forms/SKILL.md` in `AGENTS.md` or `.cursorrules`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| keyboard | 268 | Keyboard operability for every interactive element: focus indicators, tab order, no traps. |
| forms | 261 | Visible labels, error identification and keyboard access for every input and validation flow. |
| color-contrast | 257 | Measured text and non-text contrast ratios across light, dark and forced-colours states. |
| plain-language | 255 | Plain copy for UI text, help, errors and docs at a broad reading level. |
| accessibility-general | 210 | Project-wide WCAG 2.2 AA baseline that governs when and how topic skills load. |
| image-alt-text | 207 | Alt text rules for meaningful images and icons. |
| light-dark-mode | 205 | Light/dark theme support, forced colours and OS colour-scheme preferences. |
| axe-rules | 205 | axe 4.x rule IDs, WCAG mapping and severity for automated scan configuration. |
| aria-live-regions | 202 | ARIA live region rules for dynamic content announcements. |
| touch-pointer | 200 | Touch and pointer target guidance for mobile and touch input. |
| svg | 193 | Accessible SVG titles, descriptions and ARIA roles, plus untrusted-SVG sanitization. |
| manual-testing | 191 | Manual accessibility testing checklist beyond automated scans. |
| navigation | 191 | Accessible navigation and in-page structure patterns. |
| tooltips | 186 | Accessible tooltip patterns. |
| tables | 186 | Semantic data tables: headers, scope, captions and cell association. |
| charts-graphs | 185 | Accessible charts and graphs. |

The remaining 16 indexed listings range from 14 to 184 installs.

## Why This Matters for Hermes Agents

Accessibility is easy to ask for and hard to get right, and the failure modes are measurable: missing labels, broken focus order, contrast that fails at 4.5:1, alt text nobody wrote. This catalog packages each WCAG topic as a small, task-scoped skill, so a Hermes agent gets concrete rules and checklists instead of inventing conformance guidance per project.

The project-wide skill matters for agents that touch many files: `accessibility-general` sets the WCAG 2.2 AA baseline and decides when topic skills load, so accessibility handling is consistent rather than ad hoc. The narrower skills then apply only when their topic is actually present, keeping context small.

For builders who ship UI, the contrast, keyboard and forms skills close the loop with measurable checks an agent can run against real output. The repo-local eval harness in `evals/` is a useful model: it regression-tests the guidance itself, which is why the skills carry negative guardrails against overclaiming conformance.

## Usage

| You say | What happens |
|---|---|
| "Make this form accessible" | Loads forms and enforces labels, error identification and keyboard access on every input. |
| "Check my contrast ratios" | Loads color-contrast and verifies measured 4.5:1 text and 3:1 non-text ratios across themes. |
| "Add alt text to these images" | Loads image-alt-text and applies alt-text rules to meaningful images and icons. |
| "Review this component for keyboard support" | Loads keyboard and checks focus indicators, tab order and keyboard traps on every widget. |
| "Configure an axe scan for this page" | Loads axe-rules and maps rule IDs to WCAG criteria and severity levels. |
| "Make this SVG accessible" | Loads svg and adds title, desc and role="img" with aria-labelledby, sanitizing untrusted SVG. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/mgifford/accessibility-skills/main/skills/keyboard/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/mgifford/accessibility-skills/main/skills/forms/SKILL.md | head -8
```

After installing, confirm the skill lands in the project's `skills/` directory and read its `SYNC.md` for the canonical source revision.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| keyboard | Pass | Pass | Warn |
| forms | Pass | Pass | Warn |
| color-contrast | Pass | Pass | Warn |
| plain-language | Pass | Pass | Pass |
| accessibility-general | Pass | Pass | Warn |
| image-alt-text | Pass | Pass | Warn |
| light-dark-mode | Pass | Pass | Warn |
| axe-rules | Pass | Pass | Warn |
| aria-live-regions | Pass | Pass | Warn |
| touch-pointer | Pass | Pass | Warn |
| svg | Pass | Pass | Warn |
| manual-testing | Pass | Pass | Warn |
| navigation | Pass | Pass | Warn |
| tooltips | Pass | Pass | Pass |
| tables | Pass | Pass | Pass |
| charts-graphs | Pass | Pass | Pass |
| content-design | Pass | Pass | Warn |
| anchor-links | Pass | Pass | Pass |
| audio-video | Pass | Pass | Pass |
| bug-reporting | Pass | Pass | Warn |

The sample covers 20 of 32 indexed listings, with 46 Pass, 14 Warn and 0 Fail across the three scanners. All 14 Warn cells sit in the Snyk column; there are no Fail cells. The other 12 listings were not sampled, so check their skills.sh security pages before relying on them.

## Limitations

- Snapshot data, verified 2026-12-25: 5,815 combined installs across 32 indexed listings; 70 GitHub stars; AGPL-3.0; last pushed 2026-12-25. Counts drift over time.
- Only 20 of the 32 indexed listings carry a sampled security verdict above; the other 12 are unreviewed here.
- Skills are distillations, not mirrors: they carry required patterns, ARIA usage, checklists and gotchas, not extended rationale, so deeper context lives in the `examples/` sources.
- No prebuilt `.skill` archives are published; Claude Code users must zip a skill from an audited checkout.
- The AGPL-3.0 license applies to the code; linked canonical and trusted sources carry their own separate licenses.

## Related

- [Inclusive Design Skills - Accessibility Design Setup](/hermes/skills/catalog/inclusive-design-skills-setup)
- [Design Auditor - 19-Rule Design Audit Skill Setup](/hermes/skills/catalog/ashutos1997-claude-design-auditor-skill-setup)
- [AccessLint Skills - WCAG 2.2 Accessibility Audit Suite Setup](/hermes/skills/catalog/accesslint-skills-setup)
- [Accessibility Agents - WCAG 2.2 AA Review Suite Setup](/hermes/skills/catalog/community-access-accessibility-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install one topic skill at a time with `--skill <name>`; the `accessibility-general` skill governs when topic skills load.
- Keep `SYNC.md` inside any hand-built `.skill` archive so the canonical source revision travels with it.
- Treat WCAG 2.2 AA as the baseline and AAA as a stretch goal; the skills check for both without being asked.
- Describe the barrier and its task impact before citing a WCAG criterion in bug reports.
- Run `scripts/sync-check.sh` to confirm a skill still matches its canonical `examples/` source before trusting it.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
