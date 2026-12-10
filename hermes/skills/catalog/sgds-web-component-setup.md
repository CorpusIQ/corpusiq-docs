---
title: "SGDS Web Components - Singapore Government Design System"
description: "govtechsg/sgds-web-component: 3.5K combined installs across 75 indexed listings; Lit 3 web components and agent skills for the SGDS design system."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/sgds-web-component-setup/"
robots: "index,follow"
last_updated: "2026-12-09"
tags: ["hermes skill", "agent skill", "skill setup", "web components", "lit", "design system"]
---

# SGDS Web Components - Setup Guide

**Source:** [govtechsg/sgds-web-component](https://www.skills.sh/govtechsg/sgds-web-component) via skills.sh - 3.5K combined installs across 75 indexed listings; surfaced in the December 9, 2026 sweep

**GitHub:** [govtechsg/sgds-web-component](https://github.com/govtechsg/sgds-web-component), 19 stars, MIT license, branch master, last pushed 2026-12-09, not archived. Twelve area skills live under skills/<name>/SKILL.md with per-skill references/, while the Lit 3 component source, Storybook stories and a11y tests fill the rest of the tree.

**Category:** Lit 3 web components and agent skills for the Singapore Government Design System.

**Quality Tier:** 🟡 Yellow. 29 Pass, 1 Warn, 0 Fail across 10 sampled skills.

sgds-web-component is GovTech Singapore's web component library for the Singapore Government Design System, written in Lit 3 with TypeScript and Sass. It ships reusable components (buttons, cards, tables, forms, navigation and more), utilities with an sgds: prefix, theming via CSS variables, page layouts, block templates and data visualisation. The agent skills sit alongside the library and route an agent to the right reference for setup, components, utilities, forms, theming, layouts, blocks, data visualisation and writing.

The skills cover both ends of the workflow. sgds-workflow is the mandatory entry point that routes every SGDS request to the right skill; sgds-getting-started bootstraps a new project with font setup, foundation CSS, utilities, components and framework integration (React, Next.js, Vue, Angular). The remaining skills are reference catalogs: sgds-components for the full component set, sgds-utilities for the sgds: utility classes, sgds-forms for validation, sgds-theming for brand colour and density, sgds-blocks and sgds-layouts for page structure, sgds-data-visualisation for ECharts, and sgds-patterns and sgds-writing for typography and copy.

## Installation

Load via CDN (version pinning recommended):

```html
<script src="https://cdn.jsdelivr.net/npm/@govtechsg/sgds-web-component@<version>"></script>
```

Install locally:

```bash
npm install @govtechsg/sgds-web-component @webcomponents/scoped-custom-element-registry
```

Import the polyfill first, then the library:

```js
import "@webcomponents/scoped-custom-element-registry";
import "@govtechsg/sgds-web-component";
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| sgds-data-visualisation | 291 | ECharts setup and applying the SGDS colour palette to charts, graphs and dashboards. |
| sgds-components | 291 | Complete reference for every <sgds-*> web component, including installation and API tables. |
| sgds-theming | 287 | Customise the visual theme: brand colours, day/night mode, font, border radius and density. |
| sgds-getting-started | 287 | Bootstrap a new SGDS project: font setup, foundation CSS, utilities, components and framework integration. |
| sgds-forms | 287 | Form validation: hasFeedback, constraint validation, custom validation, noValidate, setInvalid and FormData. |
| sgds-workflow | 286 | Mandatory entry point that routes any SGDS request to the right skill. |
| sgds-utilities | 283 | Reference for sgds: utility classes, Tailwind v4 imports, theme switching and framework integration. |
| sgds-writing | 250 | Writing style guide for SGDS UI copy: tone, grammar, spelling, casing, punctuation and plain language. |
| sgds-templates | 249 | Ready-to-use page templates: dashboard, login, form, list and settings pages. |
| sgds-patterns | 249 | Typography and text patterns: headings, display, content headers, lists and paragraphs. |
| sgds-blocks | 249 | Composable block templates: application shell, cards, CTA, feature, filter, form, header, hero, page header and stats. |
| sgds-layouts | 230 | Full-width and with-sidebar page layouts for structuring an application. |

The remaining 63 indexed listings range from 1 to 94 installs.

## Why This Matters for Hermes Agents

The SGDS skill set is a routing layer over a large component library. sgds-workflow is a mandatory entry point that sends the agent to the right reference, which keeps every other skill single-purpose and cheap to load. The skills encode the full library surface as plain references: component API tables, utility classes, theming tokens and framework integration notes for React, Next.js, Vue and Angular. Because the library is Lit-based web components, the skills also carry the integration gotchas an agent will hit, such as the scoped custom elements registry polyfill and React's limited native support for web components. The writing and patterns skills pull copy and typography into the same catalogue, so a build skill can enforce consistent headings and tone rather than leave them to the model's defaults. For an agent builder, this is a working example of one entry skill fanning out to many reference skills over a single design system.

## Usage

| You say | What happens |
|---|---|
| Set up a new SGDS app | sgds-getting-started walks font setup, foundation CSS, utilities and framework integration in order. |
| Build a login page | sgds-templates supplies a ready-to-use login page template built from SGDS components. |
| Add a data table with filters | sgds-components opens the data-table and filter references with their API tables. |
| Make the buttons match our brand colour | sgds-theming overrides the CSS tokens for the primary colour and border radius. |
| How do I validate this form | sgds-forms covers hasFeedback, constraint validation and custom validation. |
| Add a chart to my dashboard | sgds-data-visualisation covers ECharts setup with the SGDS colour palette. |
| Which skill do I need | sgds-workflow routes the request to the right skill. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/govtechsg/sgds-web-component/master/skills/sgds-components/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/govtechsg/sgds-web-component/master/skills/sgds-workflow/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/govtechsg/sgds-web-component
```

Both SKILL.md paths and the skills.sh source page resolve (all three return 200).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-09) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| sgds-data-visualisation | Pass | Pass | Pass |
| sgds-components | Pass | Pass | Pass |
| sgds-theming | Pass | Pass | Pass |
| sgds-getting-started | Pass | Pass | Pass |
| sgds-forms | Pass | Pass | Pass |
| sgds-workflow | Pass | Pass | Pass |
| sgds-utilities | Pass | Pass | Pass |
| sgds-writing | Pass | Pass | Warn |
| sgds-templates | Pass | Pass | Pass |
| sgds-patterns | Pass | Pass | Pass |

10 of 75 listings sampled.

## Limitations

- Snapshot data, verified 2026-12-09: 3,488 combined installs across 75 indexed listings; 19 GitHub stars; MIT license; last pushed 2026-12-09. Counts drift over time.
- The 75 indexed listings include many single-component entries (for example sgds-components-button and sgds-utilities-typography) that each carry one install; the area skills are the meaningful surface.
- Next.js and server-side rendering support is documented as work in progress in the README; React users should prefer the library's own React components over direct web component use.
- The README documents a polyfill requirement: the @webcomponents/scoped-custom-element-registry polyfill must be imported before any custom element registration when scoping is needed.
- Security verdicts are sampled on 10 of 75 listings; sgds-writing carries a Snyk Warn, so re-check the security pages on skills.sh before production use.

## Related

- [design.how - Design Systems and UI Skills Setup](/hermes/skills/catalog/arla6ka-design-how-setup)
- [Design Project Skills - Design Systems and A11y Setup](/hermes/skills/catalog/thedesignproject-agent-skills-setup)
- [Resend Design Skills - Brand Identity Assets Setup](/hermes/skills/catalog/resend-design-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Start every SGDS task with sgds-workflow; it is the mandatory routing entry point for the whole design system.
- Install the library and the scoped custom elements registry polyfill together, and import the polyfill first.
- Pin a CDN version rather than using latest; versions are immutable and stable, while latest changes without warning.
- For React, prefer the library's Sgds* React components over the raw web components when events or rich data are involved.
- Load single components from CDN (for example the Masthead umd build) when you need only one element on a page.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
