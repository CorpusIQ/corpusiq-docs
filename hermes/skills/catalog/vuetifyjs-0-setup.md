---
title: "Vuetify 0 - Composable Vue UI Engine Setup"
description: "vuetifyjs/0: 0.8K combined installs across 2 listings; Vuetify v0 Vue UI primitives and the @vuetify/v0 release workflow skill."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/vuetifyjs-0-setup/"
robots: "index,follow"
last_updated: "2026-12-16"
tags: ["hermes skill", "agent skill", "skill setup", "vue", "vuetify", "ui primitives"]
---

# Vuetify 0 - Setup Guide

**Source:** [vuetifyjs/0](https://www.skills.sh/vuetifyjs/0) via skills.sh - 0.8K combined installs across 2 indexed listings; first seen Dec 16, 2026 (morning sweep)
**GitHub:** 668 stars, NOASSERTION license (GitHub reports no recognized license; the README badges show the npm license), `master` branch, last pushed 2026-12-16, skills at `skills/vuetify0/SKILL.md` and `.claude/skills/releasing/SKILL.md` in a pnpm monorepo.
**Category:** Vue 3 composable UI engine / primitives
**Quality Tier:** 🟡 Yellow. 2 of 2 sampled skills, 3 scanners each: 5 Pass, 1 Warn, 0 Fail.

`vuetifyjs/0` is Vuetify's composable UI engine for Vue: reusable state, logic, and primitives for building complex interfaces without being locked into specific components or styles. The two indexed skills are the engine's usage skill and a maintainer release-workflow skill.

The root README is a symlink whose target is `packages/0/README.md`; that package README documents `@vuetify/v0` (an npm, pnpm monorepo, with v1.0.0 shipped July 22, 2026) but carries no skills install command.

## Installation

The README documents no skills install command. The skills.sh listing page prints a skills CLI form, shown here only as the listing command (not quoted from the README):

```bash
npx skills add vuetifyjs/0
```

The engine itself is consumed as the `@vuetify/v0` npm package; the skill layer is what skills.sh indexes.

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| vuetify0 | 758 | Use when building Vue 3 UI with @vuetify/v0, or before hand-rolling behavior it already ships, such as button, dialog, popover, timer, selection, form, registry, virtual list, focus handling, snackbar, theme, RTL, breakpoints, an SSR window check, or a WAI-ARIA compound. |
| releasing | 44 | Authoring a changeset or cutting a release for @vuetify/v0 and the @paper/* design systems, covering the changeset content contract, the two version domains, and the optional pre-channel workflow. |

No indexed listings fall below the threshold; all 2 appear above.

## Why This Matters for Hermes Agents

A composable UI engine means the agent composes behavior out of primitives instead of pulling in a fixed component kit. The vuetify0 skill tells an agent what the engine already ships, so it stops reimplementing a dialog, a focus trap, a virtual list, or an RTL toggle by hand.

For builders, the interesting part is the boundary the skill draws: reach for the engine before writing bespoke behavior, but keep the release machinery out of product code. That split is visible in the two skills, which serve very different audiences.

The releasing skill is an internal maintainer workflow, so its value is mostly a reference for how a large monorepo encodes its changeset and release process for an agent.

## Usage

| You say | What happens |
|---|---|
| "Build a dialog in Vue 3 with @vuetify/v0" | vuetify0 points at the engine's dialog primitive instead of a from-scratch implementation. |
| "Add focus handling to this component" | vuetify0 supplies the focus handling and WAI-ARIA compound the engine already ships. |
| "Implement RTL support" | vuetify0 covers the engine's RTL and breakpoint utilities. |
| "Write a changeset for a @vuetify/v0 fix" | releasing guides the changeset content contract for the release workflow. |
| "Review a Version Packages PR" | releasing covers the two version domains and the pre-channel workflow. |

## Verification

Probe the skills before installing. Both SKILL.md files return 200 on the `master` branch:

```bash
curl -fsSL https://raw.githubusercontent.com/vuetifyjs/0/master/skills/vuetify0/SKILL.md | head -12
curl -fsSL https://raw.githubusercontent.com/vuetifyjs/0/master/.claude/skills/releasing/SKILL.md | head -12
```

Note the branch is `master`, not `main`, in every raw URL and clone. The two skills live at `skills/vuetify0/SKILL.md` and `.claude/skills/releasing/SKILL.md`.

## Security

skills.sh verdicts for sampled skills (verified 2026-12-16) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| vuetify0 | Pass | Pass | Pass |
| releasing | Pass | Pass | Warn |

The sample covers 2 of 2 indexed listings. The releasing skill carries a Snyk Warn verdict; vuetify0 is all Pass.

## Limitations

- Snapshot data, verified 2026-12-16: 802 combined installs across 2 indexed listings; 668 GitHub stars; NOASSERTION license; last pushed 2026-12-16. Counts drift over time.
- GitHub reports NOASSERTION (no recognized license) while the README badges show the npm license, so confirm the license before adopting.
- The default branch is `master`, not `main`; keep `master` in every raw URL and clone.
- The README carries no skills install command; the `npx skills add vuetifyjs/0` form comes from the skills.sh listing page, not the README.
- The releasing skill (44 installs) is a maintainer changeset/release workflow for @vuetify/v0 and @paper/*, not a general-purpose UI skill.

## Related

- [Antdv Next Skills - Vue 3 Component Library Setup](/hermes/skills/catalog/antdv-next-skills-setup)
- [uni-helper Skills - uni-app and Vue Tooling Setup](/hermes/skills/catalog/uni-helper-skills-setup)
- [VueJS AI Skills - Vue Best Practices Suite Setup](/hermes/skills/catalog/vuejs-ai-skills-setup)
- [Anthony Fu Skills - Vue, Vite and TS Tooling Setup](/hermes/skills/catalog/antfu-skills-setup)

[Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Check the vuetify0 skill before reimplementing behavior the engine already ships, such as dialog, popover, or focus handling.
- Use `master` in every raw URL and clone; the repo does not use `main`.
- Keep the releasing skill out of consumer work; it is a maintainer release workflow.
- Verify the license yourself: GitHub reports NOASSERTION while the README badges point at the npm license.
- Reach for the engine primitives over a fixed component kit when the goal is custom, not out-of-the-box, UI.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
