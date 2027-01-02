---
title: "Stop Describing UI - Interface Copy Stripping Setup"
description: "artouc/stop-describing-ui: 1.0K combined installs across 1 listing; strips explanatory copy from interfaces using verbs, controls and spacing."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/artouc-stop-describing-ui-setup/"
robots: "index,follow"
last_updated: "2027-01-01"
tags: ["hermes skill", "agent skill", "skill setup", "ui copy", "ux writing", "interface design"]
---

# Stop Describing UI - Setup Guide

**Source:** [artouc/stop-describing-ui](https://www.skills.sh/artouc/stop-describing-ui) via skills.sh - 1.0K combined installs across 1 indexed listing; first seen Jan 1, 2027 (evening sweep)
**GitHub:** 105 stars, MIT license, `main` branch, last pushed 2026-10-11, one skill at skills/stop-describing-ui/SKILL.md plus before/after SVG assets, 12 files.
**Category:** UI copy and interface writing (stripping explanatory text from headings, empty states, labels, dialogs and notices)
**Quality Tier:** 🟢 Green. 1 of 1 sampled skills, 3 scanners each: 3 Pass, 0 Warn, 0 Fail.

stop-describing-ui is a single agent skill that strips explanatory copy out of user interfaces. It applies whenever a screen leans on sentences to explain what it does, whether the text is a heading, an empty state, a button label, a toggle or setting description, helper text, a dialog, a banner, a permission notice or onboarding copy.

The skill replaces descriptions of features, side effects, backend behavior and missing capabilities with specific verbs, controls, icons and spacing. The README ships before/after SVG pairs for empty states, toggles, section headings and permission notices so the transformation is visible before an agent applies it.

## Installation

```sh
npx skills add artouc/stop-describing-ui
```

The README carries this single command; there is no plugin or per-agent variant documented.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| stop-describing-ui | 1,044 | Strip explanatory copy out of interfaces, replacing descriptions of features, side effects and missing capabilities with specific verbs, controls, icons and spacing. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Interfaces that describe themselves are interfaces that have not finished being designed. A sentence that explains a button, a side effect or a missing feature is almost always a sign the control or layout is not carrying its own meaning, and an agent that only rewrites the sentence leaves the real problem in place.

This skill matters because it gives a Hermes agent a concrete rule set instead of a vague "make it less wordy": replace the description with the specific verb the user can take, the control that performs it, the icon that communicates it, or the spacing that separates it. The result is measurable and reviewable, and the before/after SVGs give the agent a visual target to match.

It is a small, single-purpose skill, which makes it a clean drop-in for any UI copy review pass a builder runs before shipping a screen.

## Usage

| You say | What happens |
|---|---|
| "Review this settings screen's copy" | Loads the skill and rewrites explanatory sentences into verbs, controls and spacing. |
| "This empty state explains too much" | Replaces the explanatory paragraph with a specific, actionable empty state. |
| "Make my onboarding screens less wordy" | Strips helper text and converts it into clearer labels and controls. |
| "Tighten this dialog before launch" | Rewrites the dialog to state the action instead of describing what it does. |
| "Fix this permission notice" | Reduces the notice to the permission being requested and the action the user takes. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/artouc/stop-describing-ui/main/skills/stop-describing-ui/SKILL.md | head -8
```

After installing, check the skill is present in the agent's skills directory and read its SKILL.md for the rules.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-01) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| stop-describing-ui | Pass | Pass | Pass |

The single sampled listing passes all three scanners with 3 Pass, 0 Warn and 0 Fail.

## Limitations

- Snapshot data, verified 2027-01-01: 1,044 combined installs across 1 indexed listing; 105 GitHub stars; MIT; last pushed 2026-10-11. Counts drift over time.
- A single skill; it addresses interface copy only, not visual design, layout systems or information architecture beyond what the copy implies.
- The skill is opinionated about removing explanatory text, which may not fit regulated surfaces where disclosure or compliance copy is required.
- The before/after assets are SVGs; there is no automated checker, so the skill relies on an agent applying the rules consistently.

## Related

- [Tastemaker - Design Taste Skill for AI UI Setup](/hermes/skills/catalog/codeswithroh-tastemaker-setup)
- [User Interface Wiki - UI/UX Review Skills Setup](/hermes/skills/catalog/userinterface-wiki-setup)
- [SaaS UI Master - SaaS Design System Skill Setup](/hermes/skills/catalog/shovonsheikh-saas-ui-master-setup)
- [Mobile Taste Skills - Anti-Slop React Native Design](/hermes/skills/catalog/mobile-taste-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Run it on copy review, not just new writing; it catches described screens that already shipped.
- Use the SVG before/after pairs in the repo as the reference for what "described" versus "not described" looks like.
- Keep necessary disclosure and compliance copy in place; the skill targets explanatory prose, not legal text.
- Pair it with a broader UI review skill when the fix also needs layout or component changes.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
