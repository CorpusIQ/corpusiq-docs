---
title: "Inclusive Design Skills - Accessibility Design Setup"
description: "owl-listener/inclusive-design-skills - 5.6K combined installs: 40 inclusive design skills for AI agents, from accessibility to adaptive interfaces."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/inclusive-design-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-07"
tags: ["hermes skill", "agent skill", "skill setup", "accessibility", "inclusive design", "design systems"]
---

# Inclusive Design Skills - Setup Guide

**Source:** [owl-listener/inclusive-design-skills](https://www.skills.sh/owl-listener/inclusive-design-skills) via skills.sh - 5.6K combined installs across 55 indexed listings; first seen December 7, 2026 (Dec 7 evening sweep)

**GitHub:** [Owl-Listener/inclusive-design-skills](https://github.com/Owl-Listener/inclusive-design-skills), 116 stars, MIT license, branch main, last pushed 2026-06-09, not archived. Skills and commands live under six plugin directories (cognitive-accessibility, inclusive-interaction, accessible-content, inclusive-personas, adaptive-interfaces, accessibility-decisions), each with a .claude-plugin/plugin.json manifest and skills/<name>/SKILL.md files, plus a top-level .claude-plugin/marketplace.json.

**Category:** Inclusive Design and Accessibility

**Quality Tier:** 🟢 Green - 9 Pass, 0 Warn, 0 Fail across 3 sampled skills.

owl-listener/inclusive-design-skills packages 40 skills and 18 commands across six Claude Code plugins that move accessibility upstream of code: cognitive load, plain language, keyboard and focus, adaptive interfaces, inclusive personas, and accessibility decision-making. It targets the design layer (information architecture, language, interaction patterns, and cognitive demands) rather than the post-hoc WCAG auditing that most accessibility tooling performs. Skills follow the universal SKILL.md format and work with Claude Code, OpenAI Codex, Gemini CLI, Cursor, and other agents.

The collection is part of the Designer Skills suite, installable with one command alongside four sibling collections. Each skill is grounded in established standards and frameworks such as WCAG 2.2, the W3C COGA guidance, WAI-ARIA authoring practices, the Microsoft Inclusive Design Toolkit, and Cognitive Load Theory, and the README explicitly welcomes contributions from people with lived experience of disability.

## Installation

Claude Code, via the plugin marketplace:

```
/plugin marketplace add Owl-Listener/inclusive-design-skills
```

Then run /plugin, open the Discover tab, and install the plugins you want. For the full Designer Skills suite (this collection plus four more), use the suite front door:

```
/plugin marketplace add Owl-Listener/designer-skills
```

Other tools: skills use the universal SKILL.md format, so copy the skill folders into your agent's skills directory or reference them directly from the repo. For manual use without a coding agent, open any SKILL.md, copy its contents, and paste it as context at the start of a conversation.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| plain-language-design | 135 | writing and reviewing interface copy, error messages, and instructions for plain language readability |
| cognitive-load-assessment | 130 | assessing and reducing cognitive load in multi-step flows, forms, dashboards, and decision screens |
| keyboard-navigation | 126 | designing keyboard navigation and focus management for users who cannot use a mouse |
| error-prevention-recovery | 111 | designing forgiving error prevention, error messages, and recovery flows |
| responsive-review | 110 | reviewing responsive and flexible layout for accessibility across devices, zoom, and orientation |
| touch-target-design | 109 | sizing touch targets and pointer interactions for motor difficulties and limited dexterity |
| responsive-accessibility | 108 | designing responsive layouts that hold accessibility across screen sizes and zoom levels |
| readable-content | 108 | writing and structuring long-form content for diverse reading abilities |
| user-preference-respect | 107 | honouring system preferences such as dark mode, reduced motion, and high contrast |
| focus-attention-design | 107 | designing interfaces that support sustained focus and reduce distractions |
| wayfinding-navigation | 106 | designing navigation and information architecture for cognitive accessibility |
| memory-load-reduction | 105 | minimising working-memory demands across multi-step flows and dashboards |
| information-density | 105 | letting users adjust information density for different cognitive needs |
| motion-sensitivity | 104 | designing animations and motion for vestibular and seizure sensitivity |
| table-accessibility | 102 | designing data tables that work for screen readers and cognitive accessibility |
| multi-modal-input | 102 | offering multiple input methods so users can choose what works for them |
| simplified-views | 101 | adding reduced-complexity views for users who need less visual noise |
| link-text-design | 101 | writing link text that makes sense out of context for screen reader users |
| heading-structure | 101 | structuring heading hierarchies for screen readers and cognitive accessibility |
| form-labelling | 101 | designing form labels, instructions, and grouping for accessibility |
| flexible-typography | 101 | building type systems that adapt to scaling, spacing, and font needs |
| feedback-and-status | 101 | designing feedback and status across visual, auditory, and haptic senses |
| assess-load | 101 | assessing cognitive load across a full multi-step process to produce a load map |
| voice-interaction | 100 | designing voice and speech interfaces for diverse speech patterns and accents |
| edge-case-identification | 100 | identifying edge cases that disproportionately affect users with disabilities |
| contextual-help-design | 100 | designing help systems and support patterns for cognitive disabilities |
| alt-text-design | 100 | writing meaningful alternative text for images, charts, and diagrams |

The remaining 28 indexed listings range from 93 to 99 installs.

## Why This Matters for Hermes Agents

Most accessibility tooling is engineer-facing: it audits code, checks WCAG conformance, and flags contrast ratios after the fact. This collection operates before code is written, shaping the information architecture, language, interaction patterns, and cognitive demands that determine whether a product is genuinely usable rather than merely compliant. Each skill carries explicit trigger vocabulary ("simplify this flow", "too many steps", "can't use mouse"), so an agent can route a vague request to the right skill instead of guessing. The command workflows chain several skills into one pass, which is the operational pattern that turns a pile of guidance into a repeatable review process. For a builder, the repository is also a clean template for structuring a domain-skill collection: six plugins, each with a plugin manifest, skills as SKILL.md files, and commands as chained workflows. The grounding section in the README is worth copying too: every skill cites the standard or framework it encodes, which makes the guidance auditable rather than asserted.

## Usage

| You say | What happens |
|---|---|
| "Simplify this onboarding flow" | Uses plain-language-design and cognitive-load-assessment to reduce reading and thinking load |
| "This form is confusing" | Uses error-prevention-recovery and form-labelling to add clear labels and forgiving recovery |
| "Make this app usable without a mouse" | Uses keyboard-navigation and multi-modal-input for focus order and alternative input |
| "Write alt text for these charts" | Uses alt-text-design for meaningful image and chart descriptions |
| "Respect reduced-motion preferences" | Uses motion-sensitivity and user-preference-respect for media-query handling |
| "The dashboard is overwhelming" | Uses information-density, simplified-views, and memory-load-reduction to cut visual and cognitive load |

## Verification

Confirm the README and representative skill bodies resolve on the main branch before installing:

```bash
curl -sL https://raw.githubusercontent.com/Owl-Listener/inclusive-design-skills/main/README.md | head -40
curl -sL https://raw.githubusercontent.com/Owl-Listener/inclusive-design-skills/main/cognitive-accessibility/skills/plain-language-design/SKILL.md | head -30
curl -sL https://raw.githubusercontent.com/Owl-Listener/inclusive-design-skills/main/inclusive-interaction/skills/keyboard-navigation/SKILL.md | head -30
```

The skills.sh listing resolves too:

```bash
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/owl-listener/inclusive-design-skills
```

All URLs return 200.

## Security

skills.sh verdicts for sampled skills (verified December 7, 2026) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| plain-language-design | Pass | Pass | Pass |
| cognitive-load-assessment | Pass | Pass | Pass |
| keyboard-navigation | Pass | Pass | Pass |

All 3 sampled skills pass all three scanners. 3 of the 55 indexed listings were sampled; the rest were not.

## Limitations

- Snapshot data, verified December 7, 2026: 5,573 combined installs across 55 indexed listings; 116 GitHub stars; MIT license; last pushed 2026-06-09. Counts drift over time.
- The install index (55 listings) does not map one-to-one onto the tree (58 SKILL.md files): the review command lives under three plugins but is indexed once, and cognitive-accessibility/adaptive-personalisation appears in the tree with no indexed listing.
- Only 3 of 55 listings carry a skills.sh security verdict; the other 52 are unscanned.
- The repository is not archived, but the last push was June 9, 2026, roughly six months before this snapshot.
- Skills and commands are separate concepts: 40 skills (domain knowledge) plus 18 commands (workflows that chain skills); the command entries reuse SKILL.md files and are not all separately indexed.

## Related

[Design Project Skills - Design Systems and A11y Setup](/hermes/skills/catalog/thedesignproject-agent-skills-setup) | [Super UX Skills - Product Behavior and UX Setup](/hermes/skills/catalog/super-ux-setup) | [Frontend Design - Dark-First UI Aesthetic Skill](/hermes/skills/catalog/frontend-design-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install through the plugin marketplace so the six plugins arrive as one collection and update together.
- Use the command workflows (the plugin:review style commands) to chain several skills in one pass instead of invoking them one at a time.
- Start a review with assess-load when the target is a multi-step flow; it maps the load before any rewrite.
- For non-Claude agents, copy the skill folders verbatim; each SKILL.md is self-contained.
- Treat the collection as design guidance, not a WCAG conformance scanner; pair it with a code-level a11y linter for full coverage.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
