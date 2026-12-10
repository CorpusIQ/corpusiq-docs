---
title: "uni-helper Skills - uni-app and Vue Tooling Setup"
description: "uni-helper/skills: 7.9K combined installs across 9 indexed listings; uni-app and Vue tooling skills for cross-platform development."
canonical: "https://www.corpusiq.io/docs/hermes/skills/catalog/uni-helper-skills-setup/"
robots: "index,follow"
last_updated: "2026-12-09"
tags: ["hermes skill", "agent skill", "skill setup", "uni-app", "vue", "vite"]
---

# uni-helper Skills - Setup Guide

**Source:** [uni-helper/skills](https://www.skills.sh/uni-helper/skills) via skills.sh - 7.9K combined installs across 9 indexed listings; surfaced in the December 9, 2026 sweep

**GitHub:** [uni-helper/skills](https://github.com/uni-helper/skills), 112 stars, MIT license, branch main, last pushed 2026-03-01, not archived. Nine skills live under skills/<name>/SKILL.md with per-skill reference files, plus a scripts/cli.ts and instructions/uniapp.md.

**Category:** uni-app and Vue cross-platform tooling for agents.

**Quality Tier:** 🟢 Green. 27 Pass, 0 Warn, 0 Fail across 9 sampled skills; every sampled listing passes all three auditors.

uni-helper/skills is a concept-validation collection forked from antfu's Skills that generates agent skills from source documentation and keeps them in sync. It bundles the core uni-app framework with the uni-helper ecosystem and seven external skills synced from maintained upstream repositories: VueUse composables, Vue best practices, web design guidelines, UnoCSS, Vite, Pinia, and Vue core.

The README frames it as a one-stop collection for teams whose primary framework is uni-app, with skills drawn from different sources and scopes. Some skills are generated from official docs, while the external ones are synced from their own upstream repos.

## Installation

Global install of all skills:

```bash
pnpx skills add uni-helper/skills --all -g
```

Or add the collection without the global flag:

```bash
pnpx skills add uni-helper/skills
```

Manual:

```bash
git clone https://github.com/uni-helper/skills
cp -r skills/* ~/.claude/skills/
```

## What It Provides

| Skill | Installs | Use For |
|---|---|---|
| uni-app | 2,098 | Cross-platform app development framework skills built from the official uni-app docs. |
| uni-helper | 827 | Common uni-app functions, components, and plugins from the uni-helper website. |
| vue-best-practices | 808 | Vue 3 plus TypeScript Volar best practices; mandates Composition API with script setup. |
| vite | 776 | Vite configuration, plugins, dev server, SSR, and library mode. |
| vue | 733 | Vue.js core: reactivity, components, and Composition API patterns. |
| pinia | 698 | Pinia state management: stores, state, getters, actions, and store patterns. |
| unocss | 662 | UnoCSS atomic CSS engine: rules, shortcuts, presets, and transformers. |
| web-design-guidelines | 647 | Web Interface Guidelines compliance review for accessibility and UX. |
| vueuse-functions | 626 | VueUse composables for concise, maintainable Vue and Nuxt features. |

All 9 indexed listings appear in the table above.

## Why This Matters for Hermes Agents

The collection solves a real routing problem: Vue work spans core framework, state, build, and styling, and each topic lives in its own skill with its own references. An agent pointed at uni-app gets framework-specific skills plus the surrounding Vue toolchain, so it can switch between framework configuration and component code without losing context. The vue-best-practices skill is explicit about standards, mandating Composition API with script setup and TypeScript, which gives an agent a deterministic default instead of a style debate. The external skills stay synced from their own upstreams, so the guidance tracks the libraries rather than freezing at a fork. For an agent builder, the structure of one SKILL.md per topic with reference files is a clean pattern to copy. The main caveat is the proof-of-concept status, so the skills are worth auditing before production use.

## Usage

| You say | What happens |
|---|---|
| Build a uni-app page | uni-app skills guide the framework config, pages, and form components; vue and vue-best-practices keep the code Composition API-first. |
| Set up state for my Vue app | pinia loads store patterns for state, getters, and actions. |
| Configure Vite for my project | vite loads config, plugin, dev server, SSR, and library-mode guidance. |
| Style this with atomic CSS | unocss loads rules, shortcuts, presets, and transformers. |
| Review my UI for accessibility | web-design-guidelines runs the Web Interface Guidelines checks. |
| Add a useful composable | vueuse-functions loads the matching VueUse composable pattern. |

## Verification

```bash
curl -sL https://raw.githubusercontent.com/uni-helper/skills/main/skills/vue/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/uni-helper/skills/main/skills/unocss/SKILL.md | head -20
curl -sL https://raw.githubusercontent.com/uni-helper/skills/main/skills/pinia/SKILL.md | head -20
curl -sL -o /dev/null -w "%{http_code}" https://skills.sh/uni-helper/skills
```

All three SKILL.md paths and the skills.sh source page resolve (all four return 200).

## Security

skills.sh verdicts for sampled skills (verified 2026-12-09) - re-check the security pages on skills.sh before production use:

| Skill | Gen Agent Trust Hub | Socket | Snyk |
|---|---|---|---|
| uni-app | Pass | Pass | Pass |
| uni-helper | Pass | Pass | Pass |
| vue-best-practices | Pass | Pass | Pass |
| vite | Pass | Pass | Pass |
| vue | Pass | Pass | Pass |
| pinia | Pass | Pass | Pass |
| unocss | Pass | Pass | Pass |
| web-design-guidelines | Pass | Pass | Pass |
| vueuse-functions | Pass | Pass | Pass |

All 9 sampled listings pass all three auditors. 9 of 9 listings sampled.

## Limitations

- Snapshot data, verified 2026-12-09: 7,875 combined installs across 9 indexed listings; 112 GitHub stars; MIT license; last pushed 2026-03-01. Counts drift over time.
- The uni-app listing maps to the skills/uniapp directory, so the folder name and the indexed name differ slightly.
- The README states this is a proof-of-concept project for generating skills from source docs; the author notes the skills are not fully tested in practice and welcomes feedback and contributions.
- Several skills are synced from external upstream repos (VueUse, Vue best practices, UnoCSS, Vite, Pinia, Vue), so their content may change when those sources update.
- Security verdicts are sampled on 9 of 9 listings; re-check the security pages on skills.sh before production use.

## Related

- [Lingui Skills - i18n Workflows for JavaScript Agents](/hermes/skills/catalog/lingui-skills-setup)
- [Noartem Skills - shadcn-vue and Laravel Setup](/hermes/skills/catalog/noartem-skills-setup)
- [AI Agent Skills - TypeScript and SEO Workflow Suite](/hermes/skills/catalog/enderpuentes-ai-agent-skills-setup)
- [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace)

## Pro Tips

- Install with the --all -g flags to get every skill globally in one command.
- Treat vue-best-practices as a routing gate: it says to load for any Vue, .vue, Vue Router, Pinia, or Vite-with-Vue work.
- Pair uni-app with uni-helper for the framework plus its function, component, and plugin helpers.
- The external skills are synced from upstream, so pin or re-run the sync if you depend on a specific version.
- For a UI review, load web-design-guidelines when asked to audit accessibility, UX, or best practices.

---

*← [Skills Catalog](/hermes/skills/catalog) | [Skills Marketplace](/hermes/skills/marketplace) →*
*Powered by CorpusIQ*
