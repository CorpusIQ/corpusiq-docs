---
title: "Symfony UX Skills - Setup Guide"
description: "smnandre/symfony-ux-skills: 1.3K combined installs across 20 listings; Symfony UX skills for LiveComponent, Twig, Turbo and Stimulus frontends."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/smnandre-symfony-ux-skills-setup/"
robots: "index,follow"
last_updated: "2027-01-02"
tags: ["hermes skill", "agent skill", "skill setup", "symfony", "twig", "php"]
---

# Symfony UX Skills - Setup Guide

**Source:** [smnandre/symfony-ux-skills](https://www.skills.sh/smnandre/symfony-ux-skills) via skills.sh - 1.3K combined installs across 20 indexed listings; first seen Jan 2, 2027 (morning sweep)
**GitHub:** 196 stars, MIT license, `main` branch, last pushed 2026-12-18, one skill per package under `skills/<name>/SKILL.md` with per-skill `references/`, 60 files.
**Category:** Symfony UX frontend (LiveComponent, Twig Component, Turbo, Stimulus and the Symfony UX package family)
**Quality Tier:** 🟠 Orange. 20 of 20 sampled skills, 3 scanners each: 52 Pass, 6 Warn, 2 Fail.

smnandre/symfony-ux-skills gives a coding agent package-specific guidance for building Symfony frontends with Symfony UX. Each skill carries examples, API references and gotchas loaded only when a request needs them, following the Agent Skills specification. Versions track Symfony UX releases, and the suite targets Symfony UX 3.9.

Start with the symfony-ux skill when choosing or combining packages; the dedicated package skills then cover Stimulus, Turbo, Twig Component and LiveComponent, plus the wider UX package catalogue from icons and maps to pagination, notifications and image CDNs.

## Installation

As a Claude Code plugin:

```bash
claude plugin marketplace add smnandre/symfony-ux-skills
claude plugin install symfony-ux-skills@symfony-ux-skills
```

Other agents:

```bash
npx skills add smnandre/symfony-ux-skills
gemini extensions install https://github.com/smnandre/symfony-ux-skills
```

Codex uses `codex plugin marketplace add smnandre/symfony-ux-skills` then `codex plugin add symfony-ux-skills@symfony-ux-skills`. From a local checkout, copy the skills into `.claude/skills/`, `.agents/skills/` or `~/.gemini/skills/`.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| symfony-ux | 383 | Choose and combine Symfony UX packages for a frontend; route to the dedicated skill when one package fits. |
| twig-component | 148 | Build reusable Twig buttons, cards, alerts and design-system components with props and blocks. |
| stimulus | 127 | Add JavaScript behavior for dropdowns, tabs, modals and third-party widgets via Stimulus controllers. |
| live-component | 123 | Build reactive PHP and Twig components: live search, live filters, dependent selects and validation. |
| turbo | 114 | Use Turbo Frames, Streams and Drive for partial navigation, form submissions and Mercure broadcasts. |
| ux-icons | 94 | Render inline SVG icons from Lucide, Heroicons and Iconify sets in Twig. |
| ux-map | 79 | Build Google Maps and Leaflet maps in PHP with markers, popups and polygons. |
| ux-autocomplete | 16 | Add searchable selects and Ajax suggestions to Symfony form lists with Tom Select. |
| ux-translator | 15 | Use Symfony translations in JavaScript with trans(), ICU and plural support. |
| ux-toolkit | 15 | Install editable Twig buttons, dialogs and forms from Shadcn UI, Flowbite, daisyUI or Bootstrap kits. |
| ux-pagination | 15 | Paginate Doctrine queries, arrays and API results with numbered links or cursors. |
| ux-notify | 15 | Deliver desktop notifications over Mercure and the browser Notification API. |
| ux-native | 15 | Build Hotwire Native iOS and Android apps with modal navigation and native bridges. |
| ux-css | 15 | Generate design tokens, atomic CSS and responsive styles in Twig. |
| ux-chartjs | 15 | Build bar, line and pie charts from PHP data with Chart.js. |
| ux-calendar-link | 15 | Build add-to-calendar links for Google, Outlook, Office 365 and .ics files. |

The remaining 4 indexed listings range from 14 to 14 installs.

## Why This Matters for Hermes Agents

Symfony UX has a real API surface per package, and an agent that improvises (wrong Turbo Stream syntax, a misused Stimulus target, an incorrect LiveComponent attribute) produces code that fails at runtime, not at review. These skills pin the exact signatures, helpers and gotchas for each package, so a Hermes agent writes idiomatic Symfony frontend code on the first pass.

The package-per-skill structure also keeps context small: an agent loads only the Stimulus or LiveComponent skill a request needs, with references files for the API details. The symfony-ux entry skill handles the harder decision of which packages to combine for a feature.

## Usage

| You say | What happens |
|---|---|
| "Add a live search to this form" | Loads live-component and applies LiveProp and data-model with loading states. |
| "Make this dropdown and modal work in JavaScript" | Loads stimulus and wires data-controller, targets and actions. |
| "Add icons to my Twig templates" | Loads ux-icons and renders Lucide or Heroicons via ux_icon(). |
| "Paginate this Doctrine query" | Loads ux-pagination and applies numbered or cursor pagination. |
| "Add a chart to my dashboard" | Loads ux-chartjs and builds a Chart.js chart from PHP data. |
| "Add a map with markers" | Loads ux-map and builds a Google Maps or Leaflet map in Twig. |

## Verification

Confirm two skill files exist on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/smnandre/symfony-ux-skills/main/skills/symfony-ux/SKILL.md | head -8
curl -fsSL https://raw.githubusercontent.com/smnandre/symfony-ux-skills/main/skills/twig-component/SKILL.md | head -8
```

After installing, confirm the skill is present in the agent's skills directory and that its references files resolve in the repo tree.

## Security

skills.sh verdicts for sampled skills (verified 2027-01-02) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| symfony-ux | Pass | Pass | Pass |
| twig-component | Pass | Pass | Pass |
| stimulus | Pass | Pass | Pass |
| live-component | Pass | Pass | Pass |
| turbo | Pass | Pass | Pass |
| ux-icons | Pass | Pass | Warn |
| ux-map | Pass | Pass | Fail |
| ux-autocomplete | Pass | Pass | Pass |
| ux-translator | Pass | Pass | Warn |
| ux-toolkit | Pass | Pass | Warn |
| ux-pagination | Pass | Pass | Pass |
| ux-notify | Pass | Pass | Pass |
| ux-native | Pass | Pass | Pass |
| ux-css | Pass | Pass | Pass |
| ux-chartjs | Pass | Pass | Pass |
| ux-calendar-link | Pass | Pass | Pass |
| ux-upload | Pass | Pass | Warn |
| ux-router | Pass | Pass | Warn |
| ux-inspector | Pass | Pass | Warn |
| ux-image | Pass | Pass | Fail |

All 20 indexed listings were sampled, with 52 Pass, 6 Warn and 2 Fail across the three scanners. The two Fail cells land in ux-map and ux-image (Snyk); the Warn cells are spread across six skills, all on Snyk.

## Limitations

- Snapshot data, verified 2027-01-02: 1,260 combined installs across 20 indexed listings; 196 GitHub stars; MIT; last pushed 2026-12-18. Counts drift over time.
- Versions track Symfony UX releases and target Symfony UX 3.9, so older projects may need an earlier skill set.
- The foundation skills (symfony-ux, twig-component, stimulus, live-component, turbo) dominate install counts; most UX package skills sit at 15 installs or below.
- The two Snyk Fail verdicts (ux-map, ux-image) are worth a look before relying on those packages in production.

## Related

- [Superpowers Symfony - 44 Symfony Skills for Coding Agents](/hermes/skills/catalog/superpowers-symfony-setup)
- [Laravel Agent Skills - Official Laravel Collection](/hermes/skills/catalog/laravel-agent-skills-setup)
- [Spatie Guidelines - Laravel and PHP Standards](/hermes/skills/catalog/spatie-guidelines-skills-setup)
- [Laravel Boost - Laravel AI Development Setup](/hermes/skills/catalog/laravel-boost-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Load symfony-ux first when a request spans several packages; use the dedicated skill for a single-package task.
- Read the per-skill gotchas reference before writing non-obvious code like Turbo Streams or LiveComponent emit/listen.
- Install only the packages a project uses; the full plugin adds every skill and lengthens the skill list.
- Match the skill version to the Symfony UX version in the project's composer.lock.
- Use ux-inspector in development to trace Stimulus controllers, LiveComponents and Turbo frames in the browser.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
