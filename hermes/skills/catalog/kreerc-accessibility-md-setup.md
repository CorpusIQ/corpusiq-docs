---
title: "ACCESSIBILITY.md Skills - Web Accessibility Setup"
description: "kreerc/accessibility.md: 0.4K combined installs across 2 listings; web accessibility QA skills from accessibility experts for accessible development."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/kreerc-accessibility-md-setup/"
robots: "index,follow"
last_updated: "2026-12-25"
tags: ["hermes skill", "agent skill", "skill setup", "accessibility", "wcag", "web development", "qa"]
---

# ACCESSIBILITY.md Skills - Setup Guide

**Source:** [kreerc/accessibility.md](https://www.skills.sh/kreerc/accessibility.md) via skills.sh - 0.4K combined installs across 2 indexed listings; first seen Dec 25, 2026 (evening sweep)
**GitHub:** 34 stars, MIT license, `main` branch, last pushed 2026-05-20, skills at `accessibility/SKILL.md` and `accessibility-testing/SKILL.md`, 6 files.
**Category:** Web accessibility (WCAG 2.2 QA and testing)
**Quality Tier:** 🟢 Green. 2 of 2 sampled skills, 3 scanners each: 6 Pass, 0 Warn, 0 Fail.

ACCESSIBILITY.md is a collection of two skills that steer AI agents toward accessible web development, curated by human accessibility experts who are themselves disabled, led by Casey Kreer. The README frames it as a distillation of the past decade of accessibility keynotes, designed to integrate immediately into any web project. It is MIT licensed.

The two skills split the job: one embeds accessibility-first development guidance, the other drives programmatic and manual accessibility testing against WCAG 2.2. The README stresses that manual review (screen readers, keyboard-only, high-contrast and zoom) remains essential, especially when AI does most of the coding.

## Installation

The skills.sh listing command is:

```bash
npx skills add kreerc/accessibility.md
```

The README carries no `npx skills add` line; it instructs you to ask your agent to install the repository globally:

```text
Install the skills from https://github.com/KreerC/ACCESSIBILITY.md globally.
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| accessibility | 237 | Embed accessibility-first guidance for any web project with WCAG 2.2 references in code comments. |
| accessibility-testing | 143 | Test web accessibility with automated, rule-based checks (pa11y, axe-core) and manual WCAG review. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

A Hermes agent's training data is mostly two decades of inaccessible web code, so without explicit guidance it will happily reproduce the same inaccessible patterns. These skills interrupt that default: the accessibility skill makes the agent adopt an accessibility-first approach and annotate accessibility decisions with WCAG 2.2 references, while the testing skill turns conformance into a checkable table per component.

The manual-check emphasis matters for builders: automated tools catch only a slice of issues, and the README is explicit that screen-reader, keyboard-only and high-contrast passes are what validate a real user experience. For teams shipping web products where accessibility is a legal and quality bar, two small, focused skills with a clean security verdict are a low-risk addition.

## Usage

| You say | What happens |
|---|---|
| "Build this page accessibly from the start" | Loads accessibility and applies accessibility-first guidance with WCAG 2.2 references. |
| "Check our site against WCAG 2.2" | Loads accessibility-testing and runs pa11y and axe-core against fresh builds. |
| "Audit this component's keyboard support" | Loads accessibility-testing and checks keyboard-only navigation manually. |
| "Add accessibility notes to the code" | Loads accessibility and adds comments tied to the relevant WCAG success criteria. |
| "Wire an accessibility check into CI" | Loads accessibility-testing and adds the checkers to the pipeline. |

## Verification

Confirm both skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/kreerc/accessibility.md/main/accessibility/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/kreerc/accessibility.md/main/accessibility-testing/SKILL.md | head -8
```

After installing, confirm both skills are present in the agent's skills directory and that pa11y and axe-core are available for the testing skill.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-25) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| accessibility | Pass | Pass | Pass |
| accessibility-testing | Pass | Pass | Pass |

The sample covers both indexed listings with 6 Pass, 0 Warn and 0 Fail across the three scanners. This is a clean verdict for both skills, though it reflects the small size of the repo as much as anything, so re-check before production use.

## Limitations

- Snapshot data, verified 2026-12-25: 380 combined installs across 2 indexed listings; 34 GitHub stars; MIT; last pushed 2026-05-20. Counts drift over time.
- The suite is two skills and covers web accessibility guidance and testing only; it does not touch non-web accessibility or broader QA.
- The README links the repo as `KreerC/ACCESSIBILITY.md` (capitalized); GitHub is case-insensitive so both spellings resolve to the same source.
- The skills are guidance and checklists, not a full audit; the README recommends periodic manual reviews by accessibility experts or disabled beta users.
- Install is by asking the agent to install globally; there is no per-skill install command in the README.

## Related

- [AccessLint Skills - WCAG 2.2 Accessibility Audit Suite Setup](/hermes/skills/catalog/accesslint-skills-setup)
- [Accessibility Agents - WCAG 2.2 AA Review Suite Setup](/hermes/skills/catalog/community-access-accessibility-setup)
- [Design Project Skills - Design Systems and A11y Setup](/hermes/skills/catalog/thedesignproject-agent-skills-setup)
- [iOS Accessibility Agent Skill - VoiceOver and Dynamic Type](/hermes/skills/catalog/dadederk-ios-accessibility-agent-skill-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install globally so the accessibility skill is available in every web project, not just one.
- Run the testing skill against fresh development builds so results reflect current code.
- Pair automated checks with manual screen-reader and keyboard-only passes; the tools catch only a slice.
- Reference the specific WCAG 2.2 success criterion in code comments so fixes stay traceable.
- Fold pa11y and axe-core into CI so regressions surface before merge.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
