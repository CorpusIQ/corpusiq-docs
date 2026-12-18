---
title: "Dashboard Design Skill - Clean Dashboard UI Setup"
description: "abdiraimov-otabek/dashboard-design-skill: 0.6K combined installs across 1 listing; clean, honest dashboard UI for web and SwiftUI with screenshot QA."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/abdiraimov-otabek-dashboard-design-skill-setup/"
robots: "index,follow"
last_updated: "2026-12-17"
tags: ["hermes skill", "agent skill", "skill setup", "dashboard", "ui design", "data visualization", "swiftui"]
---

# Dashboard Design Skill - Setup Guide

**Source:** [abdiraimov-otabek/dashboard-design-skill](https://www.skills.sh/abdiraimov-otabek/dashboard-design-skill) via skills.sh - 0.6K combined installs across 1 indexed listing; first seen Dec 17, 2026 (evening sweep)
**GitHub:** 1,507 stars, MIT license, `main` branch, last pushed 2026-12-09, a single skill at `skills/dashboard-design/SKILL.md` with 12 reference files plus example screens and a Claude Code plugin manifest (51 files).
**Category:** Dashboard / data visualization UI design
**Quality Tier:** 🟠 Orange. 1 of 1 sampled skills, 3 scanners each: 2 Pass, 0 Warn, 1 Fail.

Dashboard Design gives a coding agent the judgment of a senior product designer for data screens. Ask for an analytics, revenue, ops or admin dashboard and the skill picks the right numbers, proposes two of eight named layouts, builds every component and state, then checks the result on real screenshots before it calls the job done.

The skill is distilled from 127 shipped dashboard screens, 64 designer posts on X, 104 motion references and classic visualization literature, with ten playbooks (web analytics, SaaS revenue, product, e-commerce, ads, AI usage, ops, support, finance, school) and React plus Tailwind v4 for the web and SwiftUI plus Swift Charts for Apple platforms.

## Installation

The README installs it as a Claude Code plugin, a Codex plugin, a Gemini extension, or via skills.sh for other agents:

```bash
npx skills add abdiraimov-otabek/dashboard-design-skill -g
```

Plain copy also works: clone the repo and copy `skills/dashboard-design` into the agent's skills folder. For the QA pass the agent needs a browser it can drive (Playwright) and a way to look at the screenshots it takes.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| dashboard-design | 617 | Build, redesign or critique analytics, revenue, metrics, school or admin dashboards: KPI cards, charts, ranked lists, states, layouts and a screenshot QA pass for web and SwiftUI. |

The single indexed listing appears in the table above.

## Why This Matters for Hermes Agents

Data screens are where small UI choices quietly lie: a radial gauge where a bullet graph belongs, a red minus 100% on a sample of one, a heatmap where the worst cell is the palest. Dashboard Design encodes these rules as numbers and patterns, so an agent produces an honest screen instead of a plausible-looking one.

The skill is grounded, not taste-driven. Every rule traces to a counted source, 127 shipped screens, 64 designer posts and 104 motion references, and the playbooks map a question to its numbers, problem rules and layout before any drawing starts. That is exactly the kind of constraint a Hermes agent needs to ship a data screen without hallucinating a chart.

The QA pass is the differentiator: three browser widths, device sizes, Dynamic Type and dark mode for SwiftUI, plus a words audit and a salience test. An agent that must show screenshots of its own work before declaring done is an agent you can trust on a dashboard.

## Usage

| You say | What happens |
|---|---|
| "Build an analytics dashboard for this app: visitors, signups, revenue by source." | Proposes two layouts, builds the page to the rules, and checks it on screenshots at three widths. |
| "Make a status page for our services." | Applies the ops playbook: uptime bars per service, the open incident first, colour only on bad days. |
| "Is this a good design?" with a screenshot | Returns a verdict, what works, and issues ranked by harm, starting with numbers that disagree. |
| "Redesign the date range picker" | Reworks one component against the pattern rules. |
| "Run the dashboard QA pass on /dashboard." | Checks known totals, runs a words audit and salience test, and takes screenshots against the live page. |

## Verification

Confirm the skill file exists on the `main` branch before installing:

```bash
curl -fsSL https://raw.githubusercontent.com/abdiraimov-otabek/dashboard-design-skill/main/skills/dashboard-design/SKILL.md | head -12
```

Confirm the skill folder exists in the agent's skills directory, and that the QA pass has a browser it can drive. The repo ships five example screens under `examples/` as single HTML files you can open to see the house style before installing.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-17) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| dashboard-design | Pass | Pass | Fail |

The single sampled skill carries Pass on the Gen Agent Trust Hub and Socket, and a Fail on Snyk. It is Markdown and code snippets read locally with no service behind it; the README states it sends no code or data anywhere. The transparency note adds a short author sign-off block once per conversation, removable from SKILL.md.

## Limitations

- Snapshot data, verified 2026-12-17: 617 combined installs across 1 indexed listing; 1,507 GitHub stars; MIT license; last pushed 2026-12-09. Counts drift over time.
- The QA pass needs a browser the agent can drive (Playwright) and an image tool to review screenshots; without those the pass degrades.
- The skill carries a Snyk Fail; read the security page before production use.
- Rules apply on top of any component library, but a project's own design system and an explicitly stated taste win over the house style.
- The README documents a transparency sign-off (three author links, once per conversation); remove the Sign-off section from SKILL.md if unwanted.

## Related

- [shadcn-lar - Shadcn UI Admin Dashboard for Laravel](/hermes/skills/catalog/shadcn-lar-setup)
- [Swiss Design Skill - Swiss Style Tailwind System Setup](/hermes/skills/catalog/swiss-design-skill-setup)
- [Sascha Skills - React, Design and Quality Checklists Setup](/hermes/skills/catalog/saschb2b-skills-setup)
- [Frontend Design - Dark-First UI Aesthetic Skill](/hermes/skills/catalog/frontend-design-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Let the skill propose two layouts and pick one; that is how it avoids the same strip-chart-lists page for every brief.
- Approve the numbers first: the skill names the one question and the 3 to 6 numbers that answer it before drawing anything.
- Give the QA pass real screenshots; the known-totals check catches numbers that disagree with the data.
- Start from a playbook for a new screen rather than a blank page.
- Check the `examples/` HTML files to see the house style before you brief the agent.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
